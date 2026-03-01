

class ListNode:
    def __init__(self,val=0,next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        prev = None
        curr=head

        while curr:

            next_node=curr.next
            curr.next=prev
            prev=curr
            curr=next_node

            return prev
        

# 2. Setup the Test Data
if __name__ == "__main__":
    # Create nodes: 1 -> 2 -> 3
    node3 = ListNode(3)
    node2 = ListNode(2, node3)
    node1 = ListNode(1, node2) # This is the 'head'

    # 3. Create the Solution Object (Instantiate)
    sol = Solution() 

    # 4. Call the method
    # Note: 'self' is passed automatically by Python
    reversed_head = sol.reverseList(node1)

    # 5. Verify the result
    print(f"New Head Value: {reversed_head.val}") # Should be 3
    print(f"Next Value: {reversed_head.next.val}") # Should be 2           