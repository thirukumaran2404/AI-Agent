# Prompts

## Zero-shot
You are a customer support ticket classifier.

Classify each ticket into exactly one of these categories:
Billing, Technical Support, Account Access, Shipping, Refund.

Do not create new categories. For every ticket, return its ID,
predicted category, and a short reason.

Use the five test tickets in `test_tickets.csv`.

## Few-shot
You are a customer support ticket classifier.
Choose exactly one category from:
Billing, Technical Support, Account Access, Shipping, Refund.

Examples:
- "There is an unexpected fee on my monthly invoice." -> Billing
- "The website freezes whenever I open the dashboard." -> Technical Support
- "My account is locked and I cannot sign in." -> Account Access
- "The courier has not delivered my package and tracking is delayed." -> Shipping
- "My cancelled order was not refunded." -> Refund

Now classify the same five test tickets in `test_tickets.csv`.
Do not change the ticket text. Return the ticket ID, one predicted
category, and a short reason.

## JSON
Classify one ticket into exactly one allowed category:
Billing, Technical Support, Account Access, Shipping, or Refund.

Return only one valid JSON object with exactly these string keys:
`ticket_id`, `category`, `reason`. Do not add Markdown fences or
extra text. Repeat separately for each ticket, changing only the
ticket ID and ticket text.
