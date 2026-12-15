class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        result = []
        total_word = len(words)
        total_char =0
        cur_line = []

        for ch in range(total_word):
            word = words[ch]

            if total_char + len(word) + len(cur_line) > maxWidth:
                spaces = maxWidth-total_char
                gaps = len(cur_line) -1

                if gaps == 0: 
                    result.append(cur_line[0]+ " "*spaces)
                else:
                    base_space = spaces //gaps
                    extra_space = spaces % gaps 

                    line_str= ""
                    for i in range(gaps):
                        spaces_to_add = base_space + (1 if i <extra_space else 0)
                        line_str += cur_line[i]+" " * spaces_to_add
                    line_str += cur_line[-1]
                    result.append(line_str)

                cur_line =[word]
                total_char = len(word)
            else:
                cur_line.append(word)
                total_char += len(word)
        last_line =" ".join(cur_line)
        last_line += " " * (maxWidth - len(last_line))
        result.append(last_line)
        return result
            
        
        