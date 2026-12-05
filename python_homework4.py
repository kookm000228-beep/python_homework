### 문제 4. 목표 금액까지 저축하기
#매일 같은 금액을 저축해서 목표 금액에 도달하려면 며칠이 걸릴까요?

goal_money = int(input("목표 금액 : "))
oneday_money = int(input("하루 저축 금액 : "))
total = 0
day = 0

while total < goal_money :
    day += 1
    total += oneday_money
    print(f"{day}일차 : {total}원")

print("목표 달성!")
print(f"걸린 날짜 : {day}")
print(f"최종 저축액 : {total}")