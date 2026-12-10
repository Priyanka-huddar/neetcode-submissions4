class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k=len(s1)
        if k>len(s2):
            return False
        window={}
        need={}
        for i in range(k):
            letter=s1[i]
            need[letter]=need.get(letter,0)+1

            letter=s2[i]
            window[letter]=window.get(letter,0)+1
        if window==need:
            return True
        for right in range(k,len(s2)):
            outgoing=s2[right-k]
            incoming=s2[right]

            window[outgoing]-=1
            if window[outgoing]==0:
                del window[outgoing]
            window[incoming]=window.get(incoming,0)+1

            if window==need:
                return True
        return False



        