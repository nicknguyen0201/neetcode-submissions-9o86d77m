# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        insert new node between each 2 nodes
        use math gcd()

        [12 ->node->3 ,4, 6 ->none]
                    L  r
        for loop (idea 1)
        
        recursion (idea 2)
     
        head -> 12 -> 3-> 3 ->1-> 4 ->2->6 -> none
                          head   head   head
            #base case
            if head is none:
                return head
            next_node = head.next
            if next_node is none:
                return head
            gcd = math.gcd(head.val,next_node.val) #3

            #insert node
            new_node = ListNode(gcd, next_node)
            head.next = new_node

            #keep recurse
            insergcd(next_node)
            return head

        """
        if head is None:
            return head
        next_node = head.next
        if next_node is None:
            return head
        gcd = math.gcd(head.val,next_node.val) #3

        #insert node
        new_node = ListNode(gcd, next_node)
        head.next = new_node

        #keep recurse
        self.insertGreatestCommonDivisors(next_node)
        return head
     
        