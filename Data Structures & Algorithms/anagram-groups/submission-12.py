class Solution:
    def make_key(self, a: str) -> frozenset[tuple[str, int]]:
        result: dict = {}
        for c in a:
            result[c] = result.get(c, 0)+1
        return frozenset(result.items())

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        data: dict = {}
        for elem in strs:
            key = self.make_key(elem)
            if key not in data:
                data[key] = [elem]
            else:
                data[key].append(elem)
        return list(data.values())

# alternative
# check through each element, convert element into skeleton table and use it as your key