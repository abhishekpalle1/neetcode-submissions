class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:

        # Out of four possible scenarios, two asteroids can only collide when first is moving right and second is moving left
        stack = []

        for asteroid in asteroids:
            alive = True

            while stack and stack[-1] > 0 and asteroid < 0:

                if stack[-1] > -asteroid:
                    alive = False
                    break
                elif stack[-1] < -asteroid:
                    stack.pop()
                else:
                    alive = False
                    stack.pop()
                    break

            if alive:
                stack.append(asteroid)

        return stack