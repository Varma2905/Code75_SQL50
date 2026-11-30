class Solution(object):
    def asteroidCollision(self, asteroids):
        """
        :type asteroids: List[int]
        :rtype: List[int]
        """

        stack=[]

        for a in asteroids:
            alive = True

            while stack and a<0 and stack[-1]>0:

                if stack[-1]<-a:
                    stack.pop()
                elif stack[-1]==-a:
                    stack.pop()
                    alive=False
                    break
                else:
                    alive=False
                    break

            if alive:
                stack.append(a)

        return stack        