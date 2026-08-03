import os
import json
from google import genai
from google.genai import types
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from menu.models import MenuItem

FALLBACK_ANSWER = "Sorry, I couldn't come up with a suggestion. Please try rephrasing."
FALLBACK_IDS = []


def build_prompt(message: str, menu_items) -> str:
    menu_lines = []
    for item in menu_items:
        veg_tag = "veg" if item.is_veg else "non-veg"
        spicy_tag = "spicy" if item.is_spicy else "mild"
        menu_lines.append(
            f"[{item.id}] {item.name} - Rs.{item.price} - {item.category} - {veg_tag} - {spicy_tag}"
        )
    menu_text = "\n".join(menu_lines)

    return f"""You are a helpful restaurant menu assistant. Given the user's message and the menu below, respond with a JSON object with exactly two keys:
"answer": one short helpful sentence (max 25 words)
"suggested_item_ids": array of 1 to 3 integer IDs from the menu that best match the request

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
            return Response({
                'answer': FALLBACK_ANSWER,
                'suggested_item_ids': FALLBACK_IDS,
            })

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
            raw = response.text.strip()

            # Strip markdown fences if model adds them
            if raw.startswith("```"):
                raw = raw.split("```")[1]
                if raw.startswith("json"):
                    raw = raw[4:]
                raw = raw.strip()

            data = json.loads(raw)
            answer = str(data.get('answer', FALLBACK_ANSWER))[:300]
            raw_ids = data.get('suggested_item_ids', [])

            valid_ids = set(menu_items.values_list('id', flat=True))
            suggested_ids = [
                int(i) for i in raw_ids
                if str(i).lstrip('-').isdigit() and int(i) in valid_ids
            ][:3]

            return Response({
                'answer': answer,
                'suggested_item_ids': suggested_ids,
            })

        except json.JSONDecodeError:
            return Response({
                'answer': FALLBACK_ANSWER,
                'suggested_item_ids': FALLBACK_IDS,
            })
        except Exception as e:
            return Response({
                'answer': f"Error: {str(e)[:150]}",
                'suggested_item_ids': FALLBACK_IDS,
            })
