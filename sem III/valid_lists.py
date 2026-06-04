import random
import csv

SIZE = 40
MAX_NUM = 7
TARGET_LISTS = 100

# Node classes
class SubNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class Node:
    def __init__(self, count):
        self.count = count
        self.sublist = None
        self.next = None

# Function to check if a number exists in sublist
def exists(head, num):
    temp = head
    while temp:
        if temp.data == num:
            return True
        temp = temp.next
    return False

# Create a sublist with 'count' random unique numbers
def create_sublist(count):
    head = None
    i = 0
    while i < count:
        num = random.randint(1, MAX_NUM)
        if not exists(head, num):
            newnode = SubNode(num)
            newnode.next = head
            head = newnode
            i += 1
    return head

# Create full structure
def create_structure(arr):
    head = None
    current = None
    for i in range(SIZE):
        newnode = Node(arr[i])
        newnode.sublist = create_sublist(arr[i])
        if head is None:
            head = newnode
            current = newnode
        else:
            current.next = newnode
            current = newnode
    return head

# Convert structure to row for CSV (list of sublists as strings)
def serialize_structure(head):
    row = []
    temp = head
    while temp:
        sublist_items = []
        sub = temp.sublist
        while sub:
            sublist_items.append(str(sub.data))
            sub = sub.next
        row.append(" ".join(sublist_items))
        temp = temp.next
    return row


# Validate structure
def validate_structure(head):
    counts = [0] * (MAX_NUM + 1)

    temp = head
    while temp:
        sub = temp.sublist
        while sub:
            if 1 <= sub.data <= MAX_NUM:
                counts[sub.data] += 1
            sub = sub.next
        temp = temp.next

    # Rules: 4 & 7 >= 2, 1–6 >= 1
    if counts[4] < 2 or counts[7] < 2:
        return False
    for i in range(1, 7):
        if counts[i] < 1:
            return False
    return True

# Main
def main():
    random.seed()
    unique_structures = set()
    valid_lists = []

    while len(valid_lists) < TARGET_LISTS:
        arr = [random.randint(1, 7) for _ in range(SIZE)]
        structure = create_structure(arr)

        if validate_structure(structure):
            row = serialize_structure(structure)
            row_tuple = tuple(row)  # hashable for uniqueness
            if row_tuple not in unique_structures:
                unique_structures.add(row_tuple)
                valid_lists.append(row)
                print(f"✅ Stored valid list {len(valid_lists)}")

    # Write to CSV
    with open("valid_lists.csv", "w", newline="") as f:
        writer = csv.writer(f)
        header = ["SET"] + [f"Slot {i+1}" for i in range(SIZE)]
        writer.writerow(header)
        for idx, row in enumerate(valid_lists, start=1):
            writer.writerow([idx] + row)

    print("\n🎉 100 distinct valid lists stored in valid_lists.csv")

if __name__ == "__main__":
    main()
