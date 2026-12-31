price_list = {"영유아" : 0, "어린이" : 7000, "청소년" : 9000, "일반": 12000, "경로" : 6000}
price = 0
time = 0
age = 0
discount = 0
customer = ""
price_dis = 0

while True: #반복
    try:
        age = int(input("나이를 입력하세요 :").strip())
    except ValueError: # 숫자가 아닐 경우 경고 후 되묻기
        print("정수만 입력하세요.")
        continue
    if age < 0 :
        print("-를 빼고 다시 입력하세요.")
        continue
    elif 0 <= age <= 6:
        price = price_list["영유아"]
        customer = "영유아"
    elif age <= 12:
        price = price_list["어린이"]
        customer = "어린이"
    elif age <= 18:
        price = price_list["청소년"]
        customer = "청소년"
    elif age <= 64:
        price = price_list["일반"]
        customer = "일반"
    else:
        price = price_list["경로"]
        customer = "경로"
    break

while True:
    try:
        time = int(input("상영 시각을 입력하세요 :").strip())
    except ValueError: # 숫자가 아닐 경우 경고 후 되묻기
        print("숫자만 입력하세요.")
        continue
    if time < 0 :     # 음수를 입력했을 경우 되묻기
        print("-를 빼고 다시 입력하세요.")
        continue
    elif time > 24 :
        print("24시간 내 시간을 입력하세요.")
        continue
    elif time < 10 :
        price_dis = int(price * 0.8)
        discount = int(price * 0.2)
    else :
        price_dis = price
    break

print("=" * 30)
print("      한빛시네마  입장권")
print("-" * 30)
print(f"관람객    : {customer} ({age}세)")
print(f"상영 시각 : {time:02d}시")
print(f"기본 요금 : {price:,}원")
if discount == 0:
    print(f"조조 할인 : 해당없음")
else:
    print(f"조조 할인 : {discount:,}원")
print("-" * 30)
print(f"결제 금액 : {price_dis:,}원")
print("=" * 30)