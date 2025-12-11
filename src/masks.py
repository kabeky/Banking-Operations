def get_mask_card_number(card_number: str) -> str:
    """Masks all digits of a card number except the first 6 and the last 4"""

    card_number = str(card_number)
    first_6 = card_number[0:6]
    last_4 = card_number[-4:]
    masked_card = first_6[0:4] + " " + first_6[4:6] + "** ****" + " " + last_4
    return masked_card


# card_number = input("Enter a card number: ")
# print("Masked number:", get_mask_card_number(card_number))


def get_mask_account(account_number: str) -> str:
    """Masks all digits of an account number with two *, except the last 4"""
    account_number = str(account_number)
    return "** " + account_number[-4:]


# account_number = input("Enter an account number: ")
# print("Masked number:", get_mask_account(account_number))
