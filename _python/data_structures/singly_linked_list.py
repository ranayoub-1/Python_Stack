class SLNode:
    def __init__(self, val):
        self.value = val
        self.next = None


class SList:
    def __init__(self):
        self.head = None

    # Add a node to the front
    def add_to_front(self, val):
        new_node = SLNode(val)
        new_node.next = self.head
        self.head = new_node
        return self

    # Print all values
    def print_values(self):
        runner = self.head

        while runner is not None:
            print(runner.value)
            runner = runner.next

        return self

    # Add a node to the back
    def add_to_back(self, val):
        if self.head is None:
            return self.add_to_front(val)

        new_node = SLNode(val)
        runner = self.head

        while runner.next is not None:
            runner = runner.next

        runner.next = new_node
        return self

    # NINJA BONUS
    def remove_from_front(self):
        if self.head is None:
            return None

        removed_value = self.head.value
        self.head = self.head.next
        return removed_value

    # NINJA BONUS
    def remove_from_back(self):
        if self.head is None:
            return None

        if self.head.next is None:
            return self.remove_from_front()

        runner = self.head

        while runner.next.next is not None:
            runner = runner.next

        removed_value = runner.next.value
        runner.next = None
        return removed_value

    # NINJA BONUS
    def remove_val(self, val):
        if self.head is None:
            return self

        if self.head.value == val:
            self.remove_from_front()
            return self

        runner = self.head

        while runner.next is not None:
            if runner.next.value == val:
                runner.next = runner.next.next
                return self

            runner = runner.next

        return self

    # SENSEI BONUS
    def insert_at(self, val, n):
        if type(n) is not int or n < 0:
            print("Invalid index")
            return self

        if n == 0:
            return self.add_to_front(val)

        runner = self.head
        index = 0

        while runner is not None and index < n - 1:
            runner = runner.next
            index += 1

        if runner is None:
            print("Invalid index")
            return self

        new_node = SLNode(val)
        new_node.next = runner.next
        runner.next = new_node
        return self


# Test basic methods
my_list = SList()

my_list.add_to_front("are").add_to_front("Linked lists").add_to_back("fun!").print_values()


# Test bonus methods
numbers = SList()

numbers.add_to_back(10).add_to_back(20).add_to_back(30)

print("\nOriginal list:")
numbers.print_values()

print("\nRemoved from front:", numbers.remove_from_front())
print("Removed from back:", numbers.remove_from_back())

numbers.add_to_back(30).add_to_back(40)

print("\nAfter removing 30:")
numbers.remove_val(30).print_values()

print("\nAfter inserting values:")
numbers.insert_at(10, 0)
numbers.insert_at(30, 2)
numbers.insert_at(50, 4)
numbers.print_values()


# Test edge cases
empty_list = SList()

print("\nEdge cases:")
print(empty_list.remove_from_front())
print(empty_list.remove_from_back())

empty_list.remove_val(100)
empty_list.insert_at(100, -1)
empty_list.insert_at(100, 5)

empty_list.add_to_back(100)
print(empty_list.remove_from_back())
print(empty_list.head is None)