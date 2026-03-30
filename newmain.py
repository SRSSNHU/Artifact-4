from abc import ABC, abstractmethod


# --- Abstractions ---

class Database(ABC):
    @abstractmethod
    def save(self, data: str) -> None:
        pass


class Mailer(ABC):
    @abstractmethod
    def send(self, email: str, message: str) -> None:
        pass


# --- Low-level modules depend on the abstractions ---

class MySQLDatabase(Database):
    def save(self, data: str) -> None:
        print("Post successfully saved to database.")


class SMTPMailer(Mailer):
    def send(self, email: str, message: str) -> None:
        print(f"Notification email sent to {email}.")


# --- High-level module depends on abstractions, not concretions ---

class BlogService:
    def __init__(self, db: Database, mailer: Mailer):
        self.db = db
        self.mailer = mailer

    def publish_post(self) -> None:
        author_email = input("Enter author email: ")
        content = input("Enter blog content: ")

        self.db.save(content)
        self.mailer.send(author_email, "Your post has been published!")
        print("Post published successfully.\n")


# --- Composition root: wiring happens here, not inside BlogService ---

def main():
    blog = BlogService(
        db=MySQLDatabase(),
        mailer=SMTPMailer(),
    )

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