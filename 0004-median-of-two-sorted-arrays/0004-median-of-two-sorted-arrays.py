class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        n1,n2=len(nums1),len(nums2)
        if n1>n2:
            return self.findMedianSortedArrays(nums2,nums1)

        left=(n1+n2+1)//2
        N=n1+n2

        l=0
        h=n1
        while l<=h:
            mid1=(l+h)//2
            mid2=left-mid1

            l1=-1e9 if mid1==0 else nums1[mid1-1]
            l2=-1e9 if mid2==0 else nums2[mid2-1]
            r1=1e9 if mid1==n1 else nums1[mid1]
            r2=1e9 if mid2==n2 else nums2[mid2]

            if l1<=r2 and r1>=l2:
                return max(l1,l2) if N%2==1 else (max(l1,l2)+min(r1,r2))/2

            elif l1>r2:
                h=mid1-1
            else:
                l=mid1+1

        return 0
            