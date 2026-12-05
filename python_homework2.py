### 문제 2. 영화관 요금 계산기
#사용자에게 **나이·쿠폰 사용 여부·보유 금액**을 입력받아 실제 결제 가능한지 판정하는 프로그램을 만드세요

age = int(input("나이 : "))
use_ticket = input("쿠폰을 사용했나요? (Y:1 , N:0) : ")
money = int(input("돈 : "))
required_money = 0

if age <= 12:
    required_money = 6000
elif age <= 18:
    required_money = 8000
else:
    required_money = 10000

if use_ticket:
    required_money -= 1000

if money >= required_money :
    print(f"결제 성공, 남은 금액 : {money - required_money}")
else:
    print(f"결제 실패, 부족한 금액 : {required_money - money}")
