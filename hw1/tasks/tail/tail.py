import sys
from collections import deque

def tail(*args):
    if not len(args):
        q = deque(maxlen=10)
        for line in sys.stdin.buffer:
            q.append(line)
        while q:
            cur_line = q.popleft()
            sys.stdout.buffer.write(cur_line)
    else:
        if len(args) == 1:
            q = deque(maxlen=10)
            with open(args[0], "rb") as file_stream:
                for line in file_stream:
                    q.append(line)
                while q:
                    cur_line = q.popleft()
                    sys.stdout.buffer.write(cur_line)
        else:
            counter = 1
            limit = len(args) - 1
            for file_name in args:
                q = deque(maxlen=10)
                with open(file_name, "rb") as file_stream:
                    sys.stdout.buffer.write("==> ".encode())
                    sys.stdout.buffer.write(file_name.encode())
                    sys.stdout.buffer.write(" <==".encode())
                    sys.stdout.buffer.write("\n".encode())
                    for line in file_stream:
                        q.append(line)
                    while q:
                        cur_line = q.popleft()
                        sys.stdout.buffer.write(cur_line)
                if 1 <= counter <= limit:
                    sys.stdout.buffer.write("\n".encode())
                counter += 1


if __name__ == "__main__":
    tail(*sys.argv[1:])

