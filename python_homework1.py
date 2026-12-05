#추가 오류 수정 문제
"""

number = 0

while number < 6:
    if number == 3:
        continue

    print(number)
    number += 1

"""
#number 가 3일때 continue가 number += 1 보다 앞에 있어서 3에서 더이상 커지지 않고 무한반복된다

#수정
number = 0

while number < 6:
    if number == 3:
        number += 1
        continue

    print(number)
    number += 1



