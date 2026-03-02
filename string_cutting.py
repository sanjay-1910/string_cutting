class Node:
    
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    
    def __init__(self):
        self.head = None

    def create(self, s):
        for ch in s:
            new_node = Node(ch)

            if not self.head:
                self.head = new_node
                new_node.next = self.head
            else:
                temp = self.head
                while temp.next != self.head:
                    temp = temp.next
                temp.next = new_node
                new_node.next = self.head

    def traverse_and_delete(self, k):
        if not self.head:
            return ""

        node = self.head
        prev = None
        result = ""

        while node.next != node:
            for _ in range(k - 1):
                prev = node
                node = node.next

            result += node.data
            prev.next = node.next
            node = prev.next

        result += node.data
        return result


def string_cutting(s, k):
    circular_linked_list = CircularLinkedList()
    circular_linked_list.create(s)          
    return circular_linked_list.traverse_and_delete(k)


if __name__ == "__main__":
    s = input()
    k = int(input())

    print(string_cutting(s, k))
