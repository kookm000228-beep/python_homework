## 문제 5. 숫자 계단 만들기
#사용자가 입력한 높이에 따라 다음과 같은 숫자 계단을 출력하세요.

floor = int(input("층을 입력하세요 : "))

for i in range(1,floor+1):
    print(str(i)*i)
