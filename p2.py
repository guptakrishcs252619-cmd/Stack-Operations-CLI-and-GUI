class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def insert(self, item, position):
        if position < 0 or position > len(self.items):
            print("Invalid Position!")
        else:
            self.items.insert(position, item)
            print(item, "inserted at position", position)

    def delete(self, position):
        if self.is_empty():
            print("Stack is Empty!")
        elif position < 0 or position >= len(self.items):
            print("Invalid Position!")
        else:
            item = self.items.pop(position)
            print(item, "deleted from position", position)

    def peek(self):
        if self.is_empty():
            print("Stack is Empty!")
        else:
            print("Top Item:", self.items[-1])

    def size(self):
        print("Size of Stack:", len(self.items))

    def traverse(self):
        if self.is_empty():
            print("Stack is Empty!")
        else:
            print("Stack:", " <- ".join(self.items))

    def display(self):
        if self.is_empty():
            print("Stack is Empty!")
        else:
            print("\nCurrent Stack:")
            for item in reversed(self.items):
                print("|", item, "|")
            print("-----")


stack = Stack()

while True:
    print("\n===== STACK OPERATIONS =====")
    print("1. Insert")
    print("2. Delete")
    print("3. Peek")
    print("4. Check Empty")
    print("5. Size")
    print("6. Traverse")
    print("7. Display Stack")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item: ")
        pos = int(input("Enter position: "))
        stack.insert(item, pos)

    elif choice == "2":
        pos = int(input("Enter position to delete: "))
        stack.delete(pos)

    elif choice == "3":
        stack.peek()

    elif choice == "4":
        if stack.is_empty():
            print("Stack is Empty")
        else:
            print("Stack is Not Empty")

    elif choice == "5":
        stack.size()

    elif choice == "6":
        stack.traverse()

    elif choice == "7":
        stack.display()

    elif choice == "8":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
