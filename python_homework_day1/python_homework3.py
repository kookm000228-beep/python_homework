### 문제 3. 특정 숫자들의 개수와 합계 구하기
#1부터 사용자가 입력한 `N`까지의 정수 중에서 **3의 배수이면서 5의 배수는 아닌 숫자**만 찾아봅시다.

number = int(input("정수 입력 : "))
count = 0
sum = 0

for i in range(1,number+1):
    if i % 3 == 0 and i % 5 != 0:
        count += 1
        sum += i
        print(i)
print(f"개수 : {count}")
print(f"합계 : {sum}")
