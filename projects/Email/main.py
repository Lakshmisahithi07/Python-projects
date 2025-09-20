import singleEmailSender
import bulkEmailSender

if __name__ == "__main__":
    print("Welcome to email sender")
    choice = int(input("Select your choice:\n 1. Single Email\n 2. Bulk Email"))
    subject = input("Enter subject:")
    body = input("Enter body:")
    if choice == 1:
        email = input("Enter email:")
        singleEmailSender.single_email_send(
            to_email = email,
            subject= subject,
            body = body
        )
    elif choice == 2:
        emails = input("Enter emails (separated by comma):").split(",")
        bulkEmailSender.bulk_email_send(
            to_emails = emails,
            subject = subject,
            body = body
        )
    else:
        print("Invalid choice select either 1 or 2")
