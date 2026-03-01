# Input: head = [1,2,3,4,5]
# Output: [5,4,3,2,1]

# Input: head = [1,2]
# Output: [2,1]

# Input: head = []
# Output: []

# Definition for singly-linked list node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        prev = None
        curr = head
        
        while curr:
            # 1. Bookmark the future
            next_node = curr.next           
            # 2. Flip the pointer backward
            curr.next = prev           
            # 3. Move 'prev' and 'curr' one step forward
            prev = curr
            curr = next_node          
        # At the end, 'prev' is the new head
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