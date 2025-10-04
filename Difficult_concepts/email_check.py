def main():
    check_email()


def check_email():
    email = input("Enter your email address:").strip()
    username , domain = email.split("@g")
    if len(username) < 3:
        print("Invalid")
    elif username and domain.endswith(".com"):
        print("Valid")
    else:
        print("Invalid")


main()
