conversation_history = []


def save_message(role, content):

    conversation_history.append({
        "role": role,
        "content": content
    })


def get_conversation_history():

    history = ""

    for message in conversation_history:

        history += (
            f"{message['role']}: "
            f"{message['content']}\n"
        )

    return history