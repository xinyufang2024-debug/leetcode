# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    # use two pointers! since if there is a cycle, it has finite length, if we consider two pointers with increasing distance from each other,
    # they will eventually meet
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        # fast reaches the end
        return False


    # this is not a good solution because it destroys the structure of the node and modifies the list!
    def hasCycle_bad(self, head: Optional[ListNode]) -> bool:
        # can I just create an auxiliary "node" which is just an integer, and for each visited node,
        # point it to that integer, in order to remember that it has been passed?
        cur = head
        while cur is not None:
            if cur == 1:
                return True
            temp = cur.next
            cur.next = 1
            cur = temp
        return False



# test case: list = [1,2], pos = -1
test = ListNode(1)
test.next = ListNode(2)

print(Solution().hasCycle(test))