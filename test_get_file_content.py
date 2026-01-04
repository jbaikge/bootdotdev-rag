from functions.get_file_contents import get_file_contents

paths = [
    "lorem.txt",
    "main.py",
    "pkg/calculator.py",
    "/bin/cat",
    "pkg/does_not_exist.py",
]

for path in paths:
    print(get_file_contents("calculator", path))
