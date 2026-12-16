class Solution(object):
    def countBits(self, n):
        """
        :type n: int
        :rtype: List[int]
        """
        dp=[0]*(n+1)
        dp[0]=0

        for i in range(1,n+1):
            dp[i]=dp[i//2]+(i%2)
        
        for i in range(n):
            print(dp[i])
        
        return dp

        
        