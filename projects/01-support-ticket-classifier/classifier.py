def classify_ticket(message: str) -> str:
    message = message.strip().lower()

    keywords_by_category = {
        "billing": ["charged", "payment", "invoice"],
        "order": ["order", "delivery", "tracking"],
        "technical": ["error", "crash", "login"],
    }

    for category, keywords in keywords_by_category.items():
        for keyword in keywords:
            if keyword in message:
                return category

    return "unknown"


if __name__ == "__main__":
    ticket = input("Enter a support message: ")
    print(f"Category: {classify_ticket(ticket)}")