""" 챕터 02 — 가위바위보 v3: 3판 2선승 (교재 12.3)
    while · continue 는 챕터 03 에서 다룬다.
    실행: python 14_가위바위보_v3.py
"""
import random

#random.seed(3)                                  # 결과를 고정한다. 실제 게임에서는 이 줄을 삭제한다

hand = ["가위", "바위", "보"]
win = {"가위": "보", "바위": "가위", "보": "바위"}

user_score = 0
com_score = 0
round_num = 0

while user_score < 2 and com_score < 2:                  # 어느 한쪽이 2점이 될 때까지 반복한다
    user = input("가위 바위 보 중 하나 :").strip()          # 입력받은 문자의 공백 제거
    if user not in hand:                                 # 입력된 값이 가위, 바위, 보 중에 없을 경우
        print(f"형식오류 - 가위 바위 보가 아닌 입력 : {user!r}") 
        continue
    
    round_num += 1
    com = random.choice(hand)
    if user == com:
        result = "무승부"
    elif win[user] == com:
        # win 변수에는 user가 이기는 상황이 들어가있다.
        # 그 상황의 값이 컴퓨터의 값 같은 경우 승리 
        result = "승리"
        user_score += 1
    else:
        result = "패배"
        com_score += 1
    print(f"{round_num}판 : 사용자 {user} · 컴퓨터{com} -> {result} (점수 {user_score}:{com_score})")
if user_score == 2:
    winner = "사용자"
elif com_score == 2:
    winner = "컴퓨터"
    # TODO 1. v2 의 입력 · 검사 · 판정을 이 위치에 작성한다
    # TODO 2. 형식 오류이면 continue 로 이번 판을 건너뛴다 — 판 수를 늘리지 않는다
    # TODO 3. 올바른 입력이면 판을 1 늘리고, 승리하면 내점수를, 패배하면 컴점수를 1 늘린다
    # TODO 4. 판마다 다음 형식으로 출력한다
    #         1판: 사용자 바위 · 컴퓨터 가위 → 승 (점수 1:0)                                       

print(f"최종결과 : {winner} 승리 {user_score}:{com_score}") 
    # TODO 5. 최종 결과를 출력한다 — 최종 결과: 사용자 승리 (2:0)