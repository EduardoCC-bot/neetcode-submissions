class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
            window of size s1
            ()

            [
            [1]
            [1]
            [1]        
            []
            ]

            lecabee

            [
            [1]
            [0]
            [1]
            ]
        """

        s1_image = [0] * 26
        window = [0] * 26

        for i in range(len(s1)):
            s1_image[ord(s1[i]) - ord('a')] += 1
            if i < len(s2):
                window[ord(s2[i]) - ord('a')] += 1
        
        for i in range(len(s1), len(s2)):
            print(s1_image, window)
            if s1_image == window:
                return True
            window[ord(s2[i]) - ord('a')] += 1
            if i - 1 >= 0:
                window[ord(s2[i-len(s1)]) - ord('a')] -= 1

        return s1_image == window


