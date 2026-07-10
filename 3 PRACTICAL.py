import tkinter as tk
from tkinter import messagebox


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node

    def delete(self, value):
        if self.head is None:
            return

        if self.head.value == value:
            self.head = self.head.next
            return

        prev = self.head
        curr = self.head.next

        while curr:
            if curr.value == value:
                prev.next = curr.next
                return

            prev = curr
            curr = curr.next

    def display(self):
        result = ""

        temp = self.head

        while temp:
            result += str(temp.value) + " -> "
            temp = temp.next

        return result + "None"


ll = LinkedList()


def insert_node():
    try:
        value = int(entry.get())
        ll.insert(value)
        output.config(text=ll.display())
        entry.delete(0, tk.END)
    except:
        messagebox.showerror("Error", "Enter Integer Only")


def delete_node():
    try:
        value = int(entry.get())
        ll.delete(value)
        output.config(text=ll.display())
        entry.delete(0, tk.END)
    except:
        messagebox.showerror("Error", "Enter Integer Only")


def show_list():
    output.config(text=ll.display())


root = tk.Tk()
root.title("Singly Linked List")
root.geometry("400x300")

tk.Label(root, text="Enter Value").pack(pady=5)

entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Insert", command=insert_node).pack(pady=5)

tk.Button(root, text="Delete", command=delete_node).pack(pady=5)

tk.Button(root, text="Display", command=show_list).pack(pady=5)

output = tk.Label(root, text="", font=("Arial", 12))
output.pack(pady=20)

root.mainloop()
