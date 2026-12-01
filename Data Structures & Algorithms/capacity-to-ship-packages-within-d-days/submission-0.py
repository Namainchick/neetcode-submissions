class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:

        def check_possible(k):
            counter = 0
            cur = 0
            for weight in weights:
                if cur + weight > k:
                    counter += 1
                    cur = weight
                else:
                    cur += weight 
            
            return counter if counter == 0 else counter + 1

        
        l = max(weights)
        r = sum(weights)

        while l <= r:
            mid = (l+r) // 2
            print(check_possible(mid), mid)
            if check_possible(mid) <= days:
                r = mid - 1
            else:
                l = mid + 1

        return l