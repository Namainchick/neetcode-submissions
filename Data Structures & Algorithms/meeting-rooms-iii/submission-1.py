class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        """ rooms 0, 1, 2, n-1
        ends 
        starts """
        count = [0] * n
        rooms = list(range(n))
        ends = []
        

        for start, end in sorted(meetings):

            while ends and ends[0][0] <= start:
                next_ending, room = heapq.heappop(ends)
                heapq.heappush(rooms, room)

            if rooms:
                room = heapq.heappop(rooms)
                heapq.heappush(ends, (end,room))
                
            else:
                next_ending, room = heapq.heappop(ends)
                heapq.heappush(ends, (next_ending + end - start, room))

            count[room] += 1

        return count.index(max(count))

     #wow that took way too long 
            






