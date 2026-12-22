# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    # try iterative
    def reverseList_iter(self, head: ListNode | None) -> ListNode | None:
        if head == None or head.next == None:
            return head
        prev = head
        cur = head.next
        while cur.next != None:
            next = cur.next
            cur.next = prev
            prev = cur
            cur = next
        # handle the last node separately
        cur.next = prev
        head.next = None
        return cur


    # try recursive
    def reverseList_recur(self, head: ListNode | None) -> ListNode | None:
        # base case: only 1 node
        if head == None or head.next == None:
            return head
        new_head = Solution().reverseList_recur(head.next)
        head.next.next = head
        head.next = None
        return new_head

values = [1,2,3,4,5]

dummy = ListNode()
current = dummy
# create singly-linked list
for x in values:
    current.next = ListNode(x)
    current = current.next
head = dummy.next

reversed_head = Solution().reverseList_iter(head)
current = reversed_head
while current != None:
    print(current.val)
    current = current.next

        

            