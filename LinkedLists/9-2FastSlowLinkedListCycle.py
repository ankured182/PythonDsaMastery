
class ListNode:
    def __init__(self,val=0,next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: ListNode) -> bool:
        if not head:
            return False
        
        slow = head
        fast = head
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            
            if slow == fast:
                return True
            
        return False
    
# 2. Setup the Test Data
if __name__ == "__main__":
    # Create nodes: 1 -> 2 -> 3 -> 4 -> 5
    node5 = ListNode(5)
    node4 = ListNode(4, node5)
    node3 = ListNode(3, node4)
    node2 = ListNode(2, node3)
    node1 = ListNode(1, node2) # This is the 'head'

    # Create a cycle: 5 -> 3
    node5.next = node3

    # 3. Create the Solution Object (Instantiate)
    sol = Solution() 

    # 4. Call the method
    has_cycle = sol.hasCycle(node1)

    # 5. Verify the result
    print(f"Does the linked list have a cycle? {has_cycle}") # Should be True