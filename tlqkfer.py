import time
import sys
import os

COLORS = ['\033[91m', '\033[93m', '\033[92m', '\033[96m', '\033[94m', '\033[95m']
RESET = '\033[0m'

user_text = input("출력할 글자를 입력하세요 (기본값: 시발): ").strip()
a = (user_text if user_text else "시발") + " "

try:
    user_limit = input("최대 몇 칸까지 출력할까요? (숫자 입력): ")
    limit = int(user_limit)
except ValueError:
    limit = 10

color_index = 0

def rep(max_val):
    global color_index
    for i in range(1, max_val + 1):
        color = COLORS[color_index % len(COLORS)]
        sys.stdout.write(color + (a * i) + RESET + '\n')
        sys.stdout.flush()
        color_index += 1
        time.sleep(0.04)
    for i in range(max_val - 1, 1, -1):
        color = COLORS[color_index % len(COLORS)]
        sys.stdout.write(color + (a * i) + RESET + '\n')
        sys.stdout.flush()
        color_index += 1
        time.sleep(0.04)

while True:
    try:
        rep(limit)
    except KeyboardInterrupt:
        sys.stdout.write(RESET)
        print("\n" + "-"*30)
        print("재시작")
        print("-"*30 + "\n")
        time.sleep(0.5) 
        continue 