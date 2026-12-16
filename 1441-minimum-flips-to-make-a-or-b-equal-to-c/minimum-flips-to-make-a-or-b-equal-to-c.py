class Solution(object):
    def minFlips(self, a, b, c):
        """
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """
        count=0

        while(a>0 or b>0 or c>0):
            x=a&1
            y=b&1
            z=c&1
            if z==1:
                if x==0 and y==0:
                    count+=1
            else:
                count+=x+y

            a>>=1
            b>>=1
            c>>=1

        return count
                

        