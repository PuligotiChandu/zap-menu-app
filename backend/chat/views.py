import os
import json
import logging
import re
from google import genai
from google.genai import errors, types
from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from menu.models import MenuItem

logger = logging.getLogger(__name__)


def time_based_greeting() -> str:
    hour = timezone.localtime().hour
    if 5 <= hour < 12:
        return 'Good morning'
    if 12 <= hour < 17:
        return 'Good afternoon'
    if 17 <= hour < 21:
        return 'Good evening'
    return 'Good night'


def build_fallback_response(message: str, menu_items) -> dict:
    items = list(menu_items)
    normalized = re.sub(r'\s+', ' ', message.casefold()).strip()

    if re.fullmatch(r'(?:hi|hello|hey|hiya|good morning|good afternoon|good evening|good night|goodnight)[!.?,\s]*', normalized):
        greeting = time_based_greeting()
        return {
            'answer': f"{greeting}! I can help you choose from the menu. Are you looking for something vegetarian, spicy, or within a budget?",
            'suggested_item_ids': [],
        }

    for item in items:
        if item.name.casefold() in normalized:
            dietary = 'vegetarian' if item.is_veg else 'non-vegetarian'
            spice = 'spicy' if item.is_spicy else 'mild'
            return {
                'answer': f"{item.name} is a {spice} {dietary} {item.category} priced at ₹{item.price:.0f}. {item.description}",
                'suggested_item_ids': [item.id],
            }

    budget_match = re.search(
        r'\b(?:under|below|less than|up to|upto|max(?:imum)?|budget(?:\s+of)?)\s*(?:₹|rs\.?\s*|rupees?\s*)?(\d+(?:\.\d+)?)',
        normalized,
    )
    max_price = float(budget_match.group(1)) if budget_match else None
    wants_non_veg = bool(re.search(r'\b(?:non[- ]?veg(?:etarian)?|chicken|mutton|fish|egg|meat)\b', normalized))
    wants_veg = not wants_non_veg and bool(re.search(r'\b(?:veg(?:etarian)?|plant[- ]based)\b', normalized))
    wants_mild = bool(re.search(r'\b(?:mild|not spicy|less spicy)\b', normalized))
    wants_spicy = not wants_mild and bool(re.search(r'\b(?:spicy|hot)\b', normalized))

    category = None
    if re.search(r'\b(?:starter|appetizer|snack)s?\b', normalized):
        category = 'starter'
    elif re.search(r'\b(?:main|mains|meal|lunch|dinner|entree)s?\b', normalized):
        category = 'main'
    elif re.search(r'\b(?:dessert|sweet)s?\b', normalized):
        category = 'dessert'
    elif re.search(r'\b(?:drink|beverage|coffee|tea|soda|juice)s?\b', normalized):
        category = 'drink'

    if any((max_price is not None, wants_veg, wants_non_veg, wants_spicy, wants_mild, category)):
        matches = [
            item for item in items
            if (max_price is None or float(item.price) <= max_price)
            and (not wants_veg or item.is_veg)
            and (not wants_non_veg or not item.is_veg)
            and (not wants_spicy or item.is_spicy)
            and (not wants_mild or not item.is_spicy)
            and (category is None or item.category == category)
        ]
        matches.sort(key=lambda item: (float(item.price), item.name.casefold()))
        if not matches:
            return {
                'answer': "I couldn't find a menu item matching all of those preferences. Would you like to adjust the budget or choose another category?",
                'suggested_item_ids': [],
            }

        suggestions = matches[:3]
        names = ', '.join(f"{item.name} (₹{item.price:.0f})" for item in suggestions)
        return {
            'answer': f"Good matches for your preferences: {names}. Would you like details about any of them?",
            'suggested_item_ids': [item.id for item in suggestions],
        }

    if re.search(r'\b(?:menu|options|what do you have)\b', normalized):
        return {
            'answer': f"We have {len(items)} dishes across starters, mains, desserts, and drinks. What kind of food or price range are you in the mood for?",
            'suggested_item_ids': [],
        }

    return {
        'answer': "I can help you choose a dish, but I only have menu information. Tell me a food preference, category, or budget and I’ll suggest something.",
        'suggested_item_ids': [],
    }


def build_prompt(message: str, menu_items) -> str:
    menu_lines = []
    for item in menu_items:
        veg_tag = "veg" if item.is_veg else "non-veg"
        spicy_tag = "spicy" if item.is_spicy else "mild"
        menu_lines.append(
            f"[{item.id}] {item.name} - Rs.{item.price} - {item.category} - {veg_tag} - {spicy_tag}"
        )
    menu_text = "\n".join(menu_lines)

    current_time = timezone.localtime().strftime('%I:%M %p')
    greeting = time_based_greeting()
    return f"""You are a friendly restaurant menu assistant. Reply naturally and conversationally to the user's message, including greetings and questions about dishes.
Use only facts present in the menu. Do not invent ingredients, prices, availability, delivery, or restaurant policies.
For recommendations, match the user's dietary, spice, category, and budget preferences. If preferences are unclear, ask one brief follow-up question.
The restaurant's local time is {current_time}; if the user greets you, begin with "{greeting}!".
Respond with a JSON object containing exactly two keys:
"answer": a helpful conversational reply of up to 3 short sentences
"suggested_item_ids": zero to 3 integer IDs from the menu; include relevant IDs only when recommending or describing menu items

Menu:
{menu_text}

User: {message}

Return ONLY the JSON object. No markdown, no code fences, no extra text."""


class ChatView(APIView):
    """POST /api/chat/ — AI menu assistant powered by Google Gemini."""

    def post(self, request):
        message = request.data.get('message', '').strip()
        if not message:
            return Response(
                {'error': 'message field is required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        menu_items = MenuItem.objects.all()
        if not menu_items.exists():
            return Response({
                'answer': 'The menu is currently empty. Please check back later.',
                'suggested_item_ids': [],
            })

        api_key = os.getenv('GEMINI_API_KEY', '')
        if not api_key:
            return Response(build_fallback_response(message, menu_items))

        prompt = build_prompt(message, menu_items)

        try:
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model='gemini-2.0-flash',
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.4,
                    max_output_tokens=200,
                ),
            )
            raw = (response.text or '').strip()
            if not raw:
                return Response(build_fallback_response(message, menu_items))

            # Strip markdown fences if model adds them
            if raw.startswith("```"):
                raw = raw.split("```")[1]
                if raw.startswith("json"):
                    raw = raw[4:]
                raw = raw.strip()

            data = json.loads(raw)
            answer_value = data.get('answer', '')
            answer = answer_value.strip()[:500] if isinstance(answer_value, str) else ''
            if not answer:
                answer = build_fallback_response(message, menu_items)['answer']
            raw_ids = data.get('suggested_item_ids', [])
            if not isinstance(raw_ids, list):
                raw_ids = []

            valid_ids = set(menu_items.values_list('id', flat=True))
            suggested_ids = [
                int(i) for i in raw_ids
                if str(i).lstrip('-').isdigit()
                and int(i) in valid_ids
            ][:3]

            return Response({
                'answer': answer,
                'suggested_item_ids': suggested_ids,
            })

        except json.JSONDecodeError:
            logger.warning("Gemini returned an invalid chat response")
            return Response(build_fallback_response(message, menu_items))
        except errors.APIError:
            logger.exception("Gemini API request failed")
            return Response(build_fallback_response(message, menu_items))
