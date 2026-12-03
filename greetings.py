def get_user_name():
    return input("Hello. Please enter your name: ")
    
def build_greeting(username, task=None):
    match task:
        case None:return f"Thank you. Hope you enjoy using the application {username}."
        case _:return False