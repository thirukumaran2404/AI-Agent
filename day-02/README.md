## Question 1 — Five fictional test tickets and labels

| Ticket ID | Ticket text | Ground-truth label |
|---|---|---|
| T1 | I was charged ₹999 twice for my monthly subscription. Please check my payment history. | Billing |
| T2 | The mobile application crashes every time I try to upload a photo. | Technical Support |
| T3 | I forgot my password and I am not receiving the password reset email. | Account Access |
| T4 | My order was supposed to arrive yesterday, but the tracking page still says it is in transit. | Shipping |
| T5 | I returned my headphones last week, but I haven't received my money back. | Refund |

The labels above are the ground truth. They were fixed before evaluating the model.

## Question 2 — Zero-shot and Few-shot comparison

### Zero-shot prompt

```text
You are a customer support ticket classifier.

Classify each ticket into exactly one of these categories:
Billing, Technical Support, Account Access, Shipping, Refund.

Do not create new categories. For every ticket, return its ID,
predicted category, and a short reason.

Tickets:
T1: I was charged ₹999 twice for my monthly subscription. Please check my payment history.
T2: The mobile application crashes every time I try to upload a photo.
T3: I forgot my password and I am not receiving the password reset email.
T4: My order was supposed to arrive yesterday, but the tracking page still says it is in transit.
T5: I returned my headphones last week, but I haven't received my money back.
```

### Zero-shot results

| ID | Prediction | Reason | Correct? |
|---|---|---|---|
| T1 | Billing | The customer reports being charged twice. | Yes |
| T2 | Technical Support | The application crashes during photo upload. | Yes |
| T3 | Account Access | The customer cannot reset or access the account. | Yes |
| T4 | Shipping | The issue concerns a delayed/in-transit order. | Yes |
| T5 | Refund | The customer has returned an item and is waiting for money back. | Yes |

**Zero-shot routing score: 5/5 = 100%.**

### Few-shot prompt

```text
You are a customer support ticket classifier.
Choose exactly one category from:
Billing, Technical Support, Account Access, Shipping, Refund.

Use these examples to understand the categories:
Example 1: "There is an unexpected fee on my monthly invoice." -> Billing
Example 2: "The website freezes whenever I open the dashboard." -> Technical Support
Example 3: "My account is locked and I cannot sign in." -> Account Access
Example 4: "The courier has not delivered my package and tracking is delayed." -> Shipping
Example 5: "My cancelled order was not refunded." -> Refund

Now classify the following test tickets. Do not change the ticket text.
Return the ticket ID, one predicted category, and a short reason.

T1: I was charged ₹999 twice for my monthly subscription. Please check my payment history.
T2: The mobile application crashes every time I try to upload a photo.
T3: I forgot my password and I am not receiving the password reset email.
T4: My order was supposed to arrive yesterday, but the tracking page still says it is in transit.
T5: I returned my headphones last week, but I haven't received my money back.
```

### Few-shot results

| ID | Prediction | Reason | Correct? |
|---|---|---|---|
| T1 | Billing | Duplicate subscription charge is a payment issue. | Yes |
| T2 | Technical Support | An app crash is a technical problem. | Yes |
| T3 | Account Access | Password reset failure prevents account access. | Yes |
| T4 | Shipping | The ticket is about order transit/delivery status. | Yes |
| T5 | Refund | The customer is waiting for a refund after a return. | Yes |

**Few-shot routing score: 5/5 = 100%.**

### Comparison

| Method | Correct | Total | Routing accuracy |
|---|---:|---:|---:|
| Zero-shot | 5 | 5 | 100% |
| Few-shot | 5 | 5 | 100% |

Both prompts classified all five tickets correctly in this small test. Few-shot provides examples that clarify the intended category meanings, but it did not improve the measured score on this particular dataset.

## Question 3 — JSON prompt and validation

### JSON prompt

```text
Classify the customer support ticket into exactly one category:
Billing, Technical Support, Account Access, Shipping, or Refund.

Return only one valid JSON object. Do not use Markdown fences or
extra text. Use exactly these keys:
ticket_id, category, reason.

The values must be strings. The category must be one of the five
allowed category names.

Ticket:
T1: I was charged ₹999 twice for my monthly subscription. Please check my payment history.
```

The same prompt structure was run separately for each of the five tickets, changing only the ticket ID and ticket text.

### JSON responses

```json
{"ticket_id":"T1","category":"Billing","reason":"The customer reports a duplicate subscription charge."}
{"ticket_id":"T2","category":"Technical Support","reason":"The application crashes during photo upload."}
{"ticket_id":"T3","category":"Account Access","reason":"The customer cannot receive the password reset email."}
{"ticket_id":"T4","category":"Shipping","reason":"The order is delayed and still shown as in transit."}
{"ticket_id":"T5","category":"Refund","reason":"The customer returned the item and is waiting for the refund."}
```

Each line is a separate JSON object. All five objects have the required keys, string values, and an allowed category.

**JSON validity score: 5/5 = 100%.**

## Question 4 — Final submission

### Scores
- Zero-shot routing: **5/5 (100%)**
- Few-shot routing: **5/5 (100%)**
- Valid JSON responses: **5/5 (100%)**

### One limitation
The test set contains only five fictional tickets with clear wording. It does not represent all real customer-support situations. Ambiguous tickets that involve multiple issues may be classified incorrectly. A larger, more varied, human-labelled test set is needed for a stronger evaluation.


