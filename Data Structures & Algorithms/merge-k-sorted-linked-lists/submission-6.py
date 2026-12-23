# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        node = ListNode()
        output = node

        heap = []

        for i, root in enumerate(lists):
            if root:
                heapq.heappush(heap,(root.val, i, root))
                lists[i] = lists[i].next
        
        while heap:
            node_val, list_index, cur_node = heapq.heappop(heap)
            
            node.next = cur_node
            node = node.next

            if lists[list_index]:
                heapq.heappush(heap,(lists[list_index].val,list_index,lists[list_index]))
                lists[list_index] = lists[list_index].next
                
        return output.next



        
