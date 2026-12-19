class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """

            {
            ()*26 : []
            }
        """
        hashMap = {}

        for s in strs:
            image = [0] * 26
            for c in s:
                image[ord(c) - ord('a')] += 1
            if tuple(image) not in hashMap:
                hashMap[tuple(image)] = []
            hashMap[tuple(image)].append(s)

        return list(hashMap.values())

