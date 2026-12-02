
class Solution:
    def firstRepChar(self, s):
        
        freq = [0] * 26
        
        for ch in s:
            index = ord(ch) - ord('a')
            
            if freq[index] > 0:
                return ch
            
            freq[index] += 1
        
        return '-1'
