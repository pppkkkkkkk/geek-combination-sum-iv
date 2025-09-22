#User function Template for python3

class Solution:
    def combinationSum4(self,arr,key):
        # Complete this function
        
        # cnt = 0 
        # def dfs(arr, key):
        #     nonlocal cnt
        #     if key == 0:
        #         cnt+=1
        #     if key < 0:
        #         return
        #     for num in arr:
        #         dfs(arr, key-num)
            
        # dfs(arr, key)
        
        # return cnt
        
        result = {0 : 1}
        
        for i in range(1,key+1):
            result[i] = 0
            for num in arr:
                result[i] += result.get(i-num,0)
                
        return result[key]
            
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # dp ={}
        # dp[0] = 0
        
        # for i in range(1,key+1):
        #     dp[i] = 0
        #     for item in arr:
        #         diff = i - item
        #         if diff < 0:
        #             continue
        #         if diff == 0 :
        #             dp[i] +=1
        #         else:
        #             dp[i] = dp[diff]+dp[i]
        
        # return dp[key]