class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class BrowserHistory:


    def __init__(self, homepage: str):
        self.head = ListNode(0)
        self.tail = ListNode(0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.cur = None

        node = ListNode(homepage)
        self.head.next = node
        self.tail.prev = node
        node.next = self.tail
        node.prev = self.head
        self.cur = node

    def visit(self, url: str) -> None:
        node = ListNode(url)
        node.prev = self.cur
        node.next = self.tail
        self.cur.next = node
        self.tail.prev = node
        self.cur = node

    def back(self, steps: int) -> str:
        while steps > 0 and self.cur.prev != self.head:
            self.cur = self.cur.prev
            steps -=1
        return self.cur.val

    def forward(self, steps: int) -> str:
        while steps > 0 and self.cur.next != self.tail:
            self.cur = self.cur.next
            steps -=1
        return self.cur.val

# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)