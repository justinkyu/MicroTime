import subprocess
import sys
import time

def main():
    print()
    print("MicroTime")
    print("="*40)

    host = sys.argv[1] if len(sys.argv) > 1 else "google.com"

    start = time.perf_counter()

    try:
        subprocess.run(
            ["ping", "-c", "1", host],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )

        elapsed = (time.perf_counter() - start) * 1000

        print(f"Host      : {host}")
        print(f"Elapsed   : {elapsed:.2f} ms")

    except Exception as e:
        print(e)
