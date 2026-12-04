"""
문제: 코드 처리하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181932
유형: 조건문
소요 시간: 10분
결과: 성공
접근 방법: 문제의 조건 분기를 코드로 구현한다.
시간복잡도: O(N)
"""


# 1. mode, idx를 0으로 초기화한다.
# 2. ret을 빈 배열로 초기화한다.
# 3. code의 각 문자를 순회한다.
# 4. mode가 0이면 code[idx]가 "1"인지 확인한다.
# 5. "1"이면 mode를 1로 바꾸고 "1"이 아니면 idx가 짝수인지 확인한다.
# 6. 짝수이면 ret에 code[idx]를 추가한다.
# 7. mode가 1이면 code[idx]가 "1"인지 확인한다.
# 8. "1"이면 mode를 0으로 바꾸고 "1"이 아니면 idx가 홀수인지 확인한다.
# 9. 홀수이면 ret에 code[idx]를 추가한다.
# 10. idx를 1 증가한다.
# 11. 순회가 끝나고 ret이 빈 문자열이라면 "EMPTY"를 반환한다.
# 12. ret이 빈 문자열이 아니라면 문자열로 합쳐서 반환한다.
def solution(code):
    mode = 0
    idx = 0
    ret = []

    for _ in range(len(code)):
        if mode == 0:
            if code[idx] == "1":
                mode = 1
            else:
                if idx % 2 == 0:
                    ret.append(code[idx])
        else:
            if code[idx] == "1":
                mode = 0
            else:
                if idx % 2 != 0:
                    ret.append(code[idx])

        idx += 1

    return "".join(ret) if ret else "EMPTY"
