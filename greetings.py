def get_user_name():
    # Get the user name from the user.
    return input("Hello. Please enter your name: ")
    
def build_greeting(username, task=None):
    # Return print statement based on task
    match task:
        case None:return f"Thank you. Hope you enjoy using the application {username}."
        case 'hello':return f"Hello {username}."
        case _:return False