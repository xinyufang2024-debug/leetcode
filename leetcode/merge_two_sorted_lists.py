# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# to avoid having to treat the head separately, use a dummy node:
# dummy = ListNode()
# cur = dummy
# while list1 is not None and list 2 is not None:
# ...
# return dummy.next

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        if list1 is None:
            return list2
        elif list2 is None:
            return list1

        # Now assume both lists nonempty
        cur1 = list1
        cur2 = list2

        # First determine the head of the final list
        if cur1.val <= cur2.val:
            head = cur1
            cur1 = cur1.next
        else:
            head = cur2
            cur2 = cur2.next

        # Next start splicing
        cur = head
        while cur1 is not None and cur2 is not None:
            if cur1.val <= cur2.val:
                cur.next = cur1
                cur = cur1
                cur1 = cur1.next
            else:
                cur.next = cur2
                cur = cur2
                cur2 = cur2.next

        # now at least one of the lists is exhausted, so follow the remaining list
        if cur1 is None:
            cur.next = cur2
        else:
            cur.next = cur1

        return head

list1_vals = [1,2,4]
list2_vals = [1,3,4]

# create singly-linked lists
dummy = ListNode()
current = dummy
for x in list1_vals:
    current.next = ListNode(x)
    current = current.next
list1 = dummy.next

dummy = ListNode()
current = dummy
for x in list2_vals:
    current.next = ListNode(x)
    current = current.next
list2 = dummy.next

merged_head = Solution().mergeTwoLists(list1, list2)
current = merged_head
while current != None:
    print(current.val)
    current = current.next