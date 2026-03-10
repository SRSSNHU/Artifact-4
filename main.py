class MySQLDatabase:
    def save(self, data):
        print("Post successfully saved to database.")


class SMTPMailer:
    def send(self, email, message):
        print(f"Notification email sent to {email}.")


class BlogService:
    def __init__(self):
        self.db = MySQLDatabase()
        self.mailer = SMTPMailer()

    def publish_post(self):
        author_email = input("Enter author email: ")
        content = input("Enter blog content: ")

        self.db.save(content)
        self.mailer.send(author_email, "Your post has been published!")
        print("Post published successfully.\n")


def main():
    blog = BlogService()

    while True:
        print("1. Publish Post")
        print("2. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            blog.publish_post()
        elif choice == "2":
            break
        else:
            print("Invalid option.\n")


if __name__ == "__main__":
    main()