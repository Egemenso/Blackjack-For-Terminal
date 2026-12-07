import time

def threedots(n=1):
    for _ in range(n):
        for i in range(3):
            print(".", end="", flush=True)
            time.sleep(0.5)
    print()



def boldprint(text):
    print(f"\033[1m{text}\033[0m")


def boldredprint(text):
    print(f"\033[1;31m{text}\033[0m")


def boldgreenprint(text):
    print(f"\033[1;32m{text}\033[0m")

