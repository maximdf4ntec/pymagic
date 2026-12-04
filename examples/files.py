import sys
from pyrec import node


@node(name="files.read")
def read(path):
    with open(path, encoding="utf-8") as stream:
        return {"first": stream.readline(), "second": stream.readline()}


print(read(sys.argv[1]))
