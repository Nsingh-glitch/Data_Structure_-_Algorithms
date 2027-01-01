class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        st=[intervals[0]]
        n=len(intervals)
        ans=[]
        for i in range(1,n):
            if st:
                u1,v1=st.pop()
                u2,v2=intervals[i][0],intervals[i][1]
                if v1>=u2:
                    st.append([u1,max(v1,v2)])
                else:
                    ans.append([u1,v1])
                    st.append(intervals[i])
            else:
                st.append(intervals[i])

        while st:
            ans.append(st.pop())

        return ans
