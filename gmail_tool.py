def move_to_promotions(message_id):

    print(f"Moving email {message_id} to Promotions mailbox")

    return {
        "action": "move_to_promotions",
        "status": "Email moved to Promotions"
    }