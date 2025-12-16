import sys
def wc(*args):
    def count_stats(stream):
        lines_counter = 0
        words_counter = 0
        byte_counter = 0
        previous_byte = 9
        is_space_tuple = (9, 10, 11, 12, 13, 32)
        for line in stream:
            lines_counter += 1
            byte_counter += len(line)
            for byte_char in line:
                if byte_char not in is_space_tuple and previous_byte in is_space_tuple:
                    words_counter += 1
                previous_byte = byte_char
        return lines_counter, words_counter, byte_counter

    if not len(args):
        lines_counter, words_counter, byte_counter = count_stats(sys.stdin.buffer)
        sys.stdout.write(str(lines_counter) + " " + str(words_counter) + " " + str(byte_counter) + "\n")
    else:
        if len(args) == 1:
            with open(args[0], "rb") as file_stream:
                lines_counter, words_counter, byte_counter = count_stats(file_stream)
                sys.stdout.write(str(lines_counter) + " " + str(words_counter) + " " + str(byte_counter) + " " + args[0] + "\n")
        else:
            total_lines_counter = 0
            total_words_counter = 0
            total_bytes_counter = 0
            lines_counter_ans = []
            words_counter_ans = []
            bytes_counter_ans = []
            file_names = []
            for file_name in args:
                with open(file_name, "rb") as file_stream:
                    lines_counter, words_counter, byte_counter = count_stats(file_stream)
                    lines_counter_ans.append(lines_counter)
                    words_counter_ans.append(words_counter)
                    bytes_counter_ans.append(byte_counter)
                    file_names.append(file_name)
                total_lines_counter += lines_counter
                total_bytes_counter += byte_counter
                total_words_counter += words_counter

            width_total_lines = len(str(total_lines_counter))
            width_total_words = len(str(total_words_counter))
            width_total_bytes = len(str(total_bytes_counter))
            for i in range(len(lines_counter_ans)):
                space_lines_len = width_total_lines - len(str(lines_counter_ans[i]))
                lines_space_str = " " * space_lines_len
                space_words_len = width_total_words - len(str(words_counter_ans[i]))
                words_space_str = " " * space_words_len
                space_bytes_len = width_total_bytes - len(str(bytes_counter_ans[i]))
                bytes_space_str = " " * space_bytes_len
                sys.stdout.write(lines_space_str + str(lines_counter_ans[i]) + " ")
                sys.stdout.write(words_space_str + str(words_counter_ans[i]) + " ")
                sys.stdout.write(bytes_space_str + str(bytes_counter_ans[i]) + " ")
                sys.stdout.write(file_names[i] + "\n")

            sys.stdout.write(
                str(total_lines_counter) + " " + str(total_words_counter) + " " + str(total_bytes_counter) + " " + "total" + "\n")

if __name__ == "__main__":
    wc(*sys.argv[1:])