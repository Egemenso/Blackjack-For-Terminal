import time


def boldprint(text):
    print(f"\033[1m{text}\033[0m")



def boldredprint(text):
    print(f"\033[1;31m{text}\033[0m")


def flash(text, cycles=9999, delay=1):
    
    for _ in range(cycles):
        print(f"\033[1;31m{text}\033[0m", end="\r", flush = True)
        time.sleep(delay)
        print(f"\r\033[30m{text}\033[0m", end="", flush=True)
        time.sleep(delay)

