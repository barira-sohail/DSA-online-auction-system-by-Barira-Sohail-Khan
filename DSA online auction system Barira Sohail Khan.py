# =========================================
# ONLINE AUCTION SYSTEM
# Data Structures Practical Project
# =========================================

# ---------- USER HASH TABLE (with chaining) ----------
class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.next = None


class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [None] * size

    def hash_function(self, key):
        return key % self.size

    def insert_user(self, user_id, name):
        index = self.hash_function(user_id)
        new_user = User(user_id, name)

        if self.table[index] is None:
            self.table[index] = new_user
        else:
            temp = self.table[index]
            while temp.next:
                temp = temp.next
            temp.next = new_user
        print("User added successfully.")

    def search_user(self, user_id):
        index = self.hash_function(user_id)
        temp = self.table[index]
        while temp:
            if temp.user_id == user_id:
                print("User Found:", temp.name)
                return
            temp = temp.next
        print("User not found.")

    def delete_user(self, user_id):
        index = self.hash_function(user_id)
        temp = self.table[index]
        prev = None

        while temp:
            if temp.user_id == user_id:
                if prev:
                    prev.next = temp.next
                else:
                    self.table[index] = temp.next
                print("User deleted.")
                return
            prev = temp
            temp = temp.next
        print("User not found.")

    def display_users(self):
        print("\n--- USERS ---")
        for i in range(self.size):
            temp = self.table[i]
            while temp:
                print(f"ID: {temp.user_id}, Name: {temp.name}")
                temp = temp.next

    # ---------- FILE HANDLING ----------
    def save_to_file(self):
        file = open("users.txt", "w")
        for i in range(self.size):
            temp = self.table[i]
            while temp:
                file.write(f"{temp.user_id},{temp.name}\n")
                temp = temp.next
        file.close()
        print("Users saved to file.")

    def load_from_file(self):
        try:
            file = open("users.txt", "r")
            for line in file:
                user_id, name = line.strip().split(",")
                self.insert_user(int(user_id), name)
            file.close()
            print("Users loaded from file.")
        except FileNotFoundError:
            print("No existing user file found.")


# ---------- AUCTION ITEMS (BST) ----------
class ItemNode:
    def __init__(self, item_id, name, price):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.left = None
        self.right = None


class BST:
    def insert(self, root, item_id, name, price):
        if root is None:
            return ItemNode(item_id, name, price)
        if item_id < root.item_id:
            root.left = self.insert(root.left, item_id, name, price)
        elif item_id > root.item_id:
            root.right = self.insert(root.right, item_id, name, price)
        return root

    def search(self, root, item_id):
        if root is None:
            print("Item not found.")
            return
        if root.item_id == item_id:
            print(f"Item Found: {root.name}, Price: {root.price}")
            return
        if item_id < root.item_id:
            self.search(root.left, item_id)
        else:
            self.search(root.right, item_id)

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(f"ID: {root.item_id}, Name: {root.name}, Price: {root.price}")
            self.inorder(root.right)


# ---------- PRIORITY QUEUE (MAX HEAP) ----------
class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, bid):
        self.heap.append(bid)
        self.heapify_up(len(self.heap) - 1)
        print("Bid placed.")

    def heapify_up(self, index):
        parent = (index - 1) // 2
        if index > 0 and self.heap[index] > self.heap[parent]:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            self.heapify_up(parent)

    def remove_max(self):
        if not self.heap:
            print("No bids available.")
            return
        print("Highest bid removed:", self.heap[0])
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        self.heapify_down(0)

    def heapify_down(self, index):
        largest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < len(self.heap) and self.heap[left] > self.heap[largest]:
            largest = left
        if right < len(self.heap) and self.heap[right] > self.heap[largest]:
            largest = right

        if largest != index:
            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            self.heapify_down(largest)

    def display(self):
        print("All Bids:", self.heap)


# ---------- MAIN PROGRAM ----------
users = HashTable()
users.load_from_file()   # load users at start

bst = BST()
items_root = None
bids = MaxHeap()

while True:
    print("\n==== ONLINE AUCTION SYSTEM ====")
    print("1. Add User")
    print("2. Search User")
    print("3. Display Users")
    print("4. Add Auction Item")
    print("5. Search Item")
    print("6. Display Items")
    print("7. Place Bid")
    print("8. Display Bids")
    print("9. Save Data")
    print("10. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        uid = int(input("User ID: "))
        name = input("User Name: ")
        users.insert_user(uid, name)

    elif choice == 2:
        uid = int(input("User ID: "))
        users.search_user(uid)

    elif choice == 3:
        users.display_users()

    elif choice == 4:
        iid = int(input("Item ID: "))
        name = input("Item Name: ")
        price = int(input("Base Price: "))
        items_root = bst.insert(items_root, iid, name, price)

    elif choice == 5:
        iid = int(input("Item ID: "))
        bst.search(items_root, iid)

    elif choice == 6:
        print("\n--- AUCTION ITEMS ---")
        bst.inorder(items_root)

    elif choice == 7:
        bid = int(input("Enter Bid Amount: "))
        bids.insert(bid)

    elif choice == 8:
        bids.display()

    elif choice == 9:
        users.save_to_file()

    elif choice == 10:
        users.save_to_file()
        print("Exiting system.")
        break

    else:
        print("Invalid choice.")
