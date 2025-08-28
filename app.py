from db_config import User


# 初回Message関数
def init_message():
    message = """===== Welcome to CRM Application =====
[S]how: Show all users info
[A]dd: Add new user
[Q]uit: Quit The Application
======================================"""
    print(message)


# ユーザー情報表示
def display_user_info():
    for user in User.select():
        user_info_text = f"Name: {user.name} Age: {user.age}"
        print(user_info_text)


#  ユーザー追加関数
def add_user_info():
    user_name = input("New user name > ")
    user_age = input("New user age > ")

    user = User(name=user_name, age=user_age)
    user.save()

    message = f"Add new user: {user.name}"
    print(message)


def main():
    init_message()

    while True:
        print()
        input_text = input("Your command > ")

        if input_text == "S":
            display_user_info()

        elif input_text == "A":
            add_user_info()

        elif input_text == "Q":
            print("Bye!")
            break

        else:
            message = f"{input_text}: command not found"
            print(message)


if __name__ == "__main__":
    main()
