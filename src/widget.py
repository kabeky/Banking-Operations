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
