from masks import get_mask_account, get_mask_card_number


def mask_account_card(account_card: str) -> str:
    """Masks either card number or account number."""

    parts = account_card.split()
    name = " ".join(parts[:-1])
    number = parts[-1]

    if name.startswith(("Счет", "счет")):
        masked = get_mask_account(number)
    else:
        masked = get_mask_card_number(number)

    return f"{name} {masked}"


user_input = input("Enter a card number or an account number: ")
print(mask_account_card(user_input))


def get_date(date: str) -> str:
    """Converts a date string provided by the user."""

    date = str(date)
    year = date[0:4]
    month = date[5:7]
    day = date[8:10]
    filtered_date = day + "." + month + "." + year

    return filtered_date


filtered_date = input("Enter a date: ")
print(get_date(filtered_date))
