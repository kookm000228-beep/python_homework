### 문제 6. 몬스터 자동 전투 시뮬레이터
#용사와 몬스터가 번갈아 공격하는 자동 전투 프로그램을 작성하세요. **사용자는 전투 도중 공격 버튼을 누르지 않습니다.** 반복문이 전투를 자동으로 진행합니다.

#초기값
hero_hp = 30
hero_power = 7

monster_hp = 26
monster_power = 5

turn = 0
#

print("=== 자동 전투 시작 ====")
while True :
    turn += 1
    print(f"{turn}턴")

    monster_hp -= hero_power
    if monster_hp < 0:
        monster_hp = 0
    print(f"용사 공격! | 몬스터 HP : {monster_hp}")

    if monster_hp > 0 :
        hero_hp -= monster_power
        print(f"몬스터 반격! | 용사 HP : {hero_hp}")

        if hero_hp < 0:
            hero_hp = 0
    else:
        print()
        print("용사 승리!")
        print(f"총 턴수 : {turn}")
        print(f"영사 남은 HP : {hero_hp}")
        break
    print()

    if hero_hp <= 0 :
        print("용사 패배!")
        print(f"총 턴수 : {turn}")
        print(f"몬스터 남은 HP : {monster_hp}")
        break

