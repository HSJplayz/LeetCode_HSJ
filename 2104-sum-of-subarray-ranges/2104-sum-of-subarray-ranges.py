class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        def sumSubarrayMins(A):
            n = len(A)
            left = [-1] * n
            right = [n] * n
            stack = []
            
            for i in range(n):
                while stack and A[stack[-1]] >= A[i]:
                    stack.pop()
                if stack:
                    left[i] = stack[-1]
                stack.append(i)
                
            stack = []
            for i in range(n - 1, -1, -1):
                while stack and A[stack[-1]] > A[i]:
                    stack.pop()
                if stack:
                    right[i] = stack[-1]
                stack.append(i)
                
            res = 0
            for i in range(n):
                res += (i - left[i]) * (right[i] - i) * A[i]
            return res
        def sumSubarrayMaxs(A):
            n = len(A)
            left = [-1] * n
            right = [n] * n
            stack = []
            
            for i in range(n):
                while stack and A[stack[-1]] <= A[i]:
                    stack.pop()
                if stack:
                    left[i] = stack[-1]
                stack.append(i)
                
            stack = []
            for i in range(n - 1, -1, -1):
                while stack and A[stack[-1]] < A[i]:
                    stack.pop()
                if stack:
                    right[i] = stack[-1]
                stack.append(i)
                
            res = 0
            for i in range(n):
                res += (i - left[i]) * (right[i] - i) * A[i]
            return res

        return sumSubarrayMaxs(nums) - sumSubarrayMins(nums)