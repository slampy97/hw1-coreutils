import sys

def nl(*args):
    counter = 1
    def process(stream):
        nonlocal counter
        for line in stream:
            sys.stdout.buffer.write(f"{counter}\t".encode("ascii"))
            sys.stdout.buffer.write(line)
            counter += 1

    if not len(args):
        process(sys.stdin.buffer)
    else:
        for file_name in args:
            with open(file_name, "rb") as file_stream:
                process(file_stream)
                sys.stdout.buffer.write("\n".encode("ascii"))

if __name__ == "__main__":
    nl(*sys.argv[1:])