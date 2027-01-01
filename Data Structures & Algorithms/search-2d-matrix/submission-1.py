class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        b, t = 0, len(matrix)-1

        while b <= t:
            m = (t + b)//2 
            print(matrix[m],'\n')
            if (target == max(matrix[m])) or (target == min(matrix[m])):
                return True
            elif target >= max(matrix[m]):
                b=m+1
            elif target < matrix[m][0]:
                t = m - 1
            else:
                break # then we have found the row to search
            
        l, r = 0, len(matrix[0])-1
        while l<= r:
            mi = (l+r)//2
            print(matrix[m][mi],'\n')
            if target == matrix[m][mi]:
                return True
            if target >= matrix[m][mi]:
                l = mi+ 1
            else:
                r = mi-1
            
        return False
