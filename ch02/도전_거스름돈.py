price = 85000
bill = {50000:0, 10000 : 0, 5000 : 0, 1000 : 0, 500 : 0, 100 : 0}

while True:
    try:
        money = int(input("금액을 입력하세요 :").strip())
    except ValueError: # 숫자가 아닐 경우 경고 후 되묻기
        print("숫자만 입력하세요.")
        continue
    if money < 0 :
        print("-를 빼고 다시 입력하세요.")
        continue
    else:
        change = money - price # 거스름돈
        break
    
if change < 0 :
    change = change * -1 # 음수일 경우 양수로 변경
    print(f"{change}원이 부족합니다.")
elif change == 0:
    print("계산이 완료되었습니다.")
else:
    for i in bill:
        bill[i] += change // i
        change = change % i
    if change == 0:
        print(f"거스름돈 : 오만원 {bill[50000]}장, 만원 {bill[10000]}장, 오천원 {bill[5000]}장, 천원{bill[1000]}장, 오백원{bill[500]}개, 백원{bill[100]}개 입니다.")
    else:
        print(f"거스름돈 : 오만원 {bill[50000]}장, 만원 {bill[10000]}장, 오천원 {bill[5000]}장, 천원{bill[1000]}장, 오백원{bill[500]}개, 백원{bill[100]}개, {change}원입니다.")