class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        tuple_maps = {} # tuple : string list
        for str in strs:
            listed_str = list(str)
            char_list = [0] * 26
            for char in listed_str:
                index = ord(char) - ord('a')
                char_list[index] += 1
            char_tuple = tuple(char_list)
            if char_tuple not in tuple_maps:
                tuple_maps[char_tuple] = []
            tuple_maps[char_tuple] += [str]
        solution = list(tuple_maps.values())
        return solution
        