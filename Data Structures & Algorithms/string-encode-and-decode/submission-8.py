class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_chars = []
        for word in strs:
            chars = list(word)
            encoded_chars.append(str(len(chars)))
            encoded_chars.append("#")
            for char in chars:
                encoded_chars.append(char)
        encoded = "".join(encoded_chars)
        return encoded
    def decode(self, s: str) -> List[str]:
        encoded_chars: list[str] = list(s)
        counter = 0
        decoded = []
        current_word = []
        i = 0
        while (i < len(encoded_chars)):
            # print("iteration: ", i, " char: ", encoded_chars[i], " current_word: ", current_word)
            if (counter == 0 and encoded_chars[i].isdigit()):
                if (len(current_word) > 0):
                    combined_word = ''.join(current_word)
                    decoded.append(combined_word)
                    current_word = []

                if (int(encoded_chars[i]) == 0 and (encoded_chars[i + 1] == "#")):
                    decoded.append("")
                    i += 2
                    continue

                if (encoded_chars[i + 1] == "#"):
                    counter = int(encoded_chars[i])
                    i += 1
                elif (encoded_chars[i + 2] == "#"):
                    counter = int(''.join([encoded_chars[i], encoded_chars[i + 1]]))
                    i += 2
                else:
                    counter = int(''.join([encoded_chars[i],encoded_chars[i +1], encoded_chars[i +2]]))
                    i += 3
                continue
            if (encoded_chars[i] == "#"):
                if (encoded_chars[i - 1].isdigit() and len(current_word) == 0):
                    i += 1
                    continue
            current_word.append(encoded_chars[i])
            counter -= 1

            if (i == len(encoded_chars) - 1):
                combined_word = ''.join(current_word)
                decoded.append(combined_word)

            i += 1
        return decoded