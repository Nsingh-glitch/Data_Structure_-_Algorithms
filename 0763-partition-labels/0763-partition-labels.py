class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        n=len(s)
        last_occ=[0]*26
        for i in range(n):
            last_occ[ord(s[i])-ord('a')]=i

        max_l=0
        l=0
        ans=[]
        for r in range(n):
            max_l=max(max_l,last_occ[ord(s[r])-ord('a')])
            if r==max_l:
                ans.append(r-l+1)
                l=r+1
            
        return ans

            