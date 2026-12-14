class Solution:
    def is_anagram(self, a, b: str) -> bool:
        table_a: dict = {}
        table_b: dict = {}
        for c in a:
            table_a[c] = table_a.get(c, 0)+1
        for c in b:
            table_b[c] = table_b.get(c, 0)+1
        return a==b

    def make_key(self, a: str) -> bool:
        result: dict = {}
        for c in a:
            result[c] = result.get(c, 0)+1
        return frozenset(result.items())

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        data: dict = {}
        for elem in strs:
            key = "".join(sorted(elem))
            if key not in data:
                data[key] = [elem]
            else:
                data[key].append(elem)
        return list(data.values())
    
# alternative
# check through each element, convert element into skeleton table and use it as your key