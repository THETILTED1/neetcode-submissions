class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(zip(position, speed))
        cars.sort(reverse=True)

        t = target

        s = []
        for c, v in cars:
            if s and v*(t-s[-1][0]) >= s[-1][1]*(t-c):
                continue
            s.append((c, v))

        return len(s)




        
        