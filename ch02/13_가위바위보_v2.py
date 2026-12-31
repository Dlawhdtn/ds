""" 챕터 02 — 가위바위보 v2: 입력 검사 (교재 12.2)
    실행: python 13_가위바위보_v2.py
"""
import random

#random.seed(3)                                  # 결과를 고정한다. 실제 게임에서는 이 줄을 삭제한다

hand = ["가위", "바위", "보"]
win = {"가위": "보", "바위": "가위", "보": "바위"}

# TODO 1. 입력받은 값의 앞뒤 공백을 제거한다 — .strip()
# TODO 2. 입력값이 손 리스트에 없으면 형식 오류를 출력하고 판정하지 않는다 — not in
#         판정보다 먼저 검사한다
#         출력 예: 형식 오류 — 가위 · 바위 · 보가 아닌 입력: '주먹'
# TODO 3. 리스트에 있으면 v1 의 판정을 실행한다

user = input("가위 바위 보 중 하나 :").strip() # 입력받은 문자의 공백 제거

if user not in hand:  # 입력된 값이 가위, 바위, 보 중에 없을 경우
   print(f"형식오류 - 가위 바위 보가 아닌 입력 : {user!r}") 
else:
    com = random.choice(hand)
    if user == com:
        result = "무승부"
    elif win[user] == com:
        # 이김 변수에는 가위, 바위, 보가 이기는 상황이 들어가있다.
        # 그 중 내가 입력한 것이 컴퓨터와 같은 경우 
        result = "승리"
    else:
        result = "패배"
    print(f"사용자 {user} · 컴퓨터 {com} -> {result}")