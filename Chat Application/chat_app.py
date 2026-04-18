# ---------- chat applications ----------
class User:
    def __init__(self, name):
        self.name = name

    def send_message(self, chatroom, text):
        message = Message(self, text)
        chatroom.broadcast(message)


# ---------- MESSAGE ----------
class Message:
    def __init__(self, sender, text):
        self.sender = sender
        self.text = text

    def display(self):
        print(f"{self.sender.name}: {self.text}")


# ---------- CHAT ROOM ----------
class ChatRoom:
    def __init__(self):
        self.users = []
        self.messages = []

    def join(self, user):
        self.users.append(user)
        print(f"{user.name} joined the chat")

    def leave(self, user):
        self.users.remove(user)
        print(f"{user.name} left the chat")

    def broadcast(self, message):
        self.messages.append(message)
        for user in self.users:
            self.deliver(user, message)

    def deliver(self, user, message):
        print(f"[To {user.name}] ", end="")
        message.display()

    def show_history(self):
        print("\n--- CHAT HISTORY ---")
        for msg in self.messages:
            msg.display()


# ---------- MAIN ----------
def main():
    chatroom = ChatRoom()

    # Create users
    n = int(input("Enter number of users: "))
    users = []

    for i in range(n):
        name = input(f"Enter name of user {i+1}: ")
        user = User(name)
        users.append(user)
        chatroom.join(user)

    while True:
        print("\n1.Send Message  2.Show History  3.Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            sender_name = input("Enter sender name: ")
            sender = None

            # find user
            for u in users:
                if u.name == sender_name:
                    sender = u
                    break

            if not sender:
                print("User not found!")
                continue

            text = input("Enter message: ")
            sender.send_message(chatroom, text)

        elif choice == "2":
            chatroom.show_history()

        elif choice == "3":
            print("Exiting chat...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
