class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        stack = []

        cars = zip(position, speed)
        cars = sorted(cars, reverse = True)

        for position, speed in cars:
            time = (target - position) / speed

            if stack and stack[-1] >= time:
                continue

            else:
                stack.append(time)

        return len(stack)        