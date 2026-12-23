import time

def countdown(minutes):
    for remaining in range(minutes * 60, 0, -1):
        m, s = divmod(remaining, 60)
        print(f"\r剩余 {m:02d}:{s:02d}", end="", flush=True)
        time.sleep(1)
    print("\n时间到！休息一下。")

if __name__ == "__main__":
    text = input("学习多少分钟？(默认25) ").strip()
    countdown(int(text) if text else 25)
