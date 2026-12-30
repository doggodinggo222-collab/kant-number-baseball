# ADD 1 : 게임 시작

print("\n=== ⚾️ 숫자 야구 게임 ⚾️ ===\n")
print("정답 생성 중 ...\n")

# TODO 1 : 랜덤 정답 생성 & 변수 설정
import random
def get_random(maximum=9):
    return random.randint(0, maximum)

def make_answer():
    Answer = []
    for i in range(0,5):
        Answer += str(get_random(9))
    return Answer

Answer = make_answer()
print("정답 생성 완료\n")

Turns = []

# TODO 2 : 턴 계산
def add_turn(Turns, t):
    Turns += {t}
    return Turns

# TODO 3 : 입력 받기
def get_choices(t):
    while True:
        print(f"👽 : {t}번째 턴입니다.")
        Choices = []
        choice = str(input(f"😀 : "))
        Choices = list(choice)

        if len(Choices) == 5:
            break
        else:
            continue
    return Choices

# TODO 4 : 정답과 비교
def get_results(Answer, Choices):
    Results = []
    for i in range(0,5):
        if Choices[i] == Answer[i]:
            Results += "S"
        elif Choices[i] not in Answer:
            Results += "x"
        else:
            Results += "B"
    return Results

def print_results(Results):
    print("\n👽 : 이번 턴 결과는", *Results, "입니다.")

for t in range(1,6):
    Turns = add_turn(Turns, t)
    Choices = get_choices(t)

    if Answer == Choices:
        break

    Results = get_results(Answer, Choices)

# TODO 5 : 이번 턴 결과 출력
    print_results(Results)
# TODO 6 : 전체 결과 출력
if len(Turns) == 5 and Choices != Answer:
    print("\n👽 : 턴이 모두 소모되었습니다. YOU LOSE... 정답: ", *Answer)
else:
    print(f"\n👽: 🎉정답입니다!🎉 {t}번 째 턴 만에 맞췄어요. 정답: ", *Answer)