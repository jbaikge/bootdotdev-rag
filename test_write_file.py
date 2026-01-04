from functions.write_file import write_file

ops = [
    {
        "path": "lorem.txt",
        "content": "wait, this isn't lorem ipsum",
    },
    {
        "path": "pkg/morelorem.txt",
        "content": "lorem ipsum dolor sit amet",
    },
    {
        "path": "/tmp/temp.txt",
        "content": "this should not be allowed",
    },
]

for op in ops:
    print(write_file("calculator", op["path"], op["content"]))
