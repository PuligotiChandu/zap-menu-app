# DECISIONS.md

## What I Built

ZapMenu is a single-page restaurant menu browser with an AI chat panel. The left side shows a grid of 23 dishes; the right side is a conversational assistant. Users ask natural-language questions and the AI highlights matching dishes on the grid and adds a short text answer. A sticky cart bar tracks what they've added.

## How I Built It

**Backend:** Django + DRF was chosen for its batteries-included ORM and the DRF serializer making the menu response dead simple. A single `MenuItem` model maps to the MySQL `menu_items` table. The `/api/chat/` view loads all items, builds a compact prompt (id, name, price, veg/spicy — no images or long descriptions to save tokens), calls Groq's `llama-3.1-8b-instant` model, and returns structured JSON.

**Frontend:** React state handles both the cart (persisted to `localStorage`) and the set of highlighted item IDs. `suggestedIds` flows as a prop from `App` into `MenuGrid → MenuCard` so each card knows whether to apply the yellow-glow class. Cart total is computed on every render from the array — no separate `total` state to go out of sync.

**Prompt design:** The prompt asks for exactly two JSON keys (`answer`, `suggested_item_ids`), sets a 25-word cap on the answer, and explicitly says "no markdown fences." The backend still strips fences defensively and wraps `json.loads` in a try/except so a bad LLM response never crashes the API.

**Highlighting logic:** After each chat response, `onSuggest(suggested_item_ids)` is called at the App level. Every `MenuCard` checks `suggestedIds.includes(item.id)` and applies `.suggested` CSS class (yellow border + box-shadow). Highlights clear when the next message is sent.

## What I Skipped

- User authentication (not required)
- Chat history persistence across refresh (not required)
- Order/payment flow (not required)
- Streaming LLM responses (would add complexity for minimal UX gain here)

## What I'd Improve

- Add debounced search / server-side filtering for larger menus
- Swap `localStorage` cart for a proper backend cart to support multi-device
- Add a retry with exponential backoff for Groq API rate limits
- Evaluate `llama-3.3-70b-versatile` for better suggestion quality when latency budget allows

## Architecture Notes

```
React (Vite :5173)
  └── /api/* proxied → Django (:8000)
        ├── GET /api/menu/  → MySQL query → JSON
        └── POST /api/chat/ → MySQL + Groq API → JSON
```
