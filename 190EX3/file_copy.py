import os

source = "sample.txt"
destination = "copy.txt"

try:
    fd1 = os.open(source, os.O_RDONLY)

    fd2 = os.open(destination, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)

    while True:
        data = os.read(fd1, 1024)

        if not data:
            break

        os.write(fd2, data)

    os.close(fd1)
    os.close(fd2)

    print("File copied successfully!")
    print("Source file:", source)
    print("Destination file:", destination)

except OSError as e:
    print("File operation failed:", e)
