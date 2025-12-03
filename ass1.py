# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None

    # 1. Insert at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # 2. Insert at end
    def insert_at_end(self, data):
        new_node = Node(data)
        # If list is empty
        if self.head is None:
            self.head = new_node
            return

        # Otherwise traverse to last node
        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    # 3. Delete a node by key
    def delete_node(self, key):
        current = self.head

        # Case 1: The head node is the key
        if current and current.data == key:
            self.head = current.next
            return

        # Case 2: The key is in the middle/end
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next

        # Key not found
        if current is None:
            print(f"{key} not found in list")
            return

        # Remove the node
        prev.next = current.next

    # 4. Display the list
    def display_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# -----------------------------
# TESTING THE LINKED LIST
# -----------------------------

ll = LinkedList()

# Insert at least 5 values
ll.insert_at_end(10)
ll.insert_at_end(20)
ll.insert_at_end(30)
ll.insert_at_end(40)
ll.insert_at_end(50)

# Display before deletion
print("Before deletion:")
ll.display_list()

# Delete one value
ll.delete_node(30)

# Display after deletion
print("After deletion:")
ll.display_list()
