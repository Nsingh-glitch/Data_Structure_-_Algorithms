class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        st=[intervals[0]]
        n=len(intervals)
        for i in range(1,n):
            if st:
                u1,v1=st[-1]
                u2,v2=intervals[i][0],intervals[i][1]

                if v1>=u2:
                    st.pop()
                    st.append([u1,max(v1,v2)])
                else:
             
                    st.append(intervals[i])
            else:
                st.append(intervals[i])



        return st
