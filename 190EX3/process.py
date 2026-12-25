import os

print("Parent process started")
print("Parent PID:", os.getpid())

pid = os.fork()

if pid == 0:
    print("\nChild process created")
    print("Child PID:", os.getpid())
    print("Parent PID:", os.getppid())

    print("\nChild executing another program:")
    os.execlp("ls", "ls", "-l")

else:
    print("\nParent is waiting for child...")
    os.wait()
    print("\nChild process completed")
    print("Parent PID:", os.getpid())

