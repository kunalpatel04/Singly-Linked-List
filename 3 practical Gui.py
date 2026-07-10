class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node
    def delete(self, value):
        if self.head is None:
            print("List is empty.")
            return

        if self.head.value == value:
            self.head = self.head.next
            print("Node deleted.")
            return
        previous = self.head
        current = self.head.next
        while current:
            if current.value == value:
                previous.next = current.next
                print("Node deleted.")
                return

            previous = current
            current = current.next
        print("Value not found.")

    def display(self):
        if self.head is None:
            print("Linked List is Empty")
            return

        current = self.head

        while current:
            print(current.value, end=" -> ")
            current = current.next

        print("None")

def menu():
    linked_list = SinglyLinkedList()

    while True:
        print("\n===== Singly Linked List =====")
        print("1. Insert")
        print("2. Delete")
        print("3. Display")
        print("4. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            value = int(input("Enter Value: "))
            linked_list.insert(value)

        elif choice == "2":
            value = int(input("Enter Value to Delete: "))
            linked_list.delete(value)

        elif choice == "3":
            linked_list.display()

        elif choice == "4":
            print("Program Closed.")
            break

        else:
            print("Invalid Choice")

if __name__ == "__main__":
    menu()
