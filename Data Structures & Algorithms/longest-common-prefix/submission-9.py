class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        smallest = strs[0]
        for word in strs:
            if len(word) < len(smallest):
                smallest = word

        prefix = ""
  
        for i in range(len(smallest)):
            for word in strs:
                if word[i] != smallest[i]:
                    return prefix 
        
            prefix += smallest[i]


                
        return prefix


            
