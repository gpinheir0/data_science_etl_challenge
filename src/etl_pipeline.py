# ETL pipeline
# Exploring AI Generative as Transform Data Agent

# Step 1 - Extract
# Resume:
# - Read CSV file
# - Extract users ids from CSV to a list object
import csv

user_ids = []

with open('src/SDW2023.csv', mode='r', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    
    for row in reader:
        user_ids.append(row['UserID'])

print("Users IDs: ", user_ids)
print()

import json

MOCK_USERS_GET = [
    {"id": 1, "inoice_status": "Paid", "invoice_amount": 4 , "news": {}},
    {"id": 2, "inoice_status": "Outstanding", "invoice_amount": 2 , "news": {}},
    {"id": 3, "inoice_status": "Overdue", "invoice_amount": 3 , "news": {}},
    {"id": 4, "inoice_status": "Past due", "invoice_amount": 1 , "news": {}}
]
# Simulating API behavior
def get_user(id):
    return next((user for user in MOCK_USERS_GET if user['id'] == int(id)), None)

users = [user for id in user_ids if (user := get_user(id)) is not None ]
print("Users:", json.dumps(users, indent=2))

# Step 2 - Transform
# Resume:
# - Generate custom messages for each user
# - Use payment history to make a Risk Assessement news message

import openai

openai.api_key = openai_api_key

def generate_risk_message(user):
  completion = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[
      {
          "role": "system",
          "content": (
            "You are a banking Risk Assessment specialist."
            "Generate short, polite, and clear messages based on a client's payment history."
            "The tone should be educational and proportional to the risk level."
            "Always encourge good payment behavior."
          )

      },
      {
          "role": "user",
          "content": (
             f"Client data: Invoice status: {user['invoice_status']}, Invoice amount: {user['invoice_amount']}"
             f"Rules:\n"
                "if status is Paid, reinforce good behavior;"
                "if status is Outstanding, remind gently;"
                "if status is Overdue, alert with moderate urgency;"
                "if status is Past due, alert with high importance but remain polite."
                "Generate the message with 100 characters max."
             )

      }
    ]
  )
  return completion.choices[0].message.content.strip('\"')

for user in users:
    news = generate_risk_message(user)
    print(news)
    user['news'].append({
        "icon": "https://server_url/icons/credit.svg",
        "description": news
  })

# Step 3 - Load
# Resume:
# - Simulate API user update
# - Save updated data onto a CSV

MOCK_USERS_UPDATE = [
    {"id": 1, "inoice_status": "Paid", "invoice_amount": 4 , "news": {
            "id": 1,
            "icon": "https://server_url/icons/credit.svg",
            "description": "Great job! Keeping all payments up to date strengthens your financial reliability."
        }},
    {"id": 2, "inoice_status": "Outstanding", "invoice_amount": 2 , "news": {
            "id": 2,
            "icon": "https://server_url/icons/credit.svg",
            "description": "You have pending invoices. Paying them soon helps keep your finances on track."
        }},
    {"id": 3, "inoice_status": "Overdue", "invoice_amount": 3 , "news": {
            "id": 3,
            "icon": "https://server_url/icons/credit.svg",
            "description": "Some invoices are overdue. Please review them to avoid potential financial impacts."
        }
    },
    {"id": 4, "inoice_status": "Past due", "invoice_amount": 1 , "news": {
            "id": 4,
            "icon": "https://server_url/icons/credit.svg",
            "description": "Urgent attention needed: a past due invoice was identified. Acting now helps protect your credit."
        }}
]

def update_user(user):
    for stored_user in MOCK_USERS_GET:
        if stored_user["id"] == user["id"]:
            stored_user.update(user)

            return True
    return False


for user in MOCK_USERS_UPDATE:
    success = update_user(user)
    print(f"User {user["id"]} updated? {success}!")

# Output 2: Load CSV file
flattened_users = []

for user in MOCK_USERS_GET:
    flattened_users.append({
        "id": user["id"],
        "inoice_status": user["inoice_status"],
        "invoice_amount": user["invoice_amount"],
        "news_id": user["news"]["id"],
        "news_icon": user["news"]["icon"],
        "news_description": user["news"]["description"]
    })

# csv lib is already imported
with open("src/etl_pipeline_output.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=flattened_users[0].keys()
    )

    writer.writeheader()
    writer.writerows(flattened_users)