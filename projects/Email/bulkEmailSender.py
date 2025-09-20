import singleEmailSender

def bulk_email_send(to_emails:list[str], subject:str, body:str):
    for email in to_emails:
        singleEmailSender.single_email_send(
            to_email=email,
            subject=subject,
            body=body
        )