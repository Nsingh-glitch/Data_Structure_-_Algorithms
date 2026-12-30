class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        n=len(nums)
        def x(ind,st):
            if ind==n:
                ans.append(st[:])
                return 

            x(ind+1,st)
            st.append(nums[ind])
            x(ind+1,st)
            st.pop()
        x(0,[])
        return ans