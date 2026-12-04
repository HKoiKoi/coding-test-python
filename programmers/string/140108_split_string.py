"""
문제: 문자열 나누기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/140108
유형: 문자열
소요 시간: 30분 초과 → 11분(1일) → 6분(3일)
결과: 풀이 참고 → 성공(1일) → 성공(3일)
접근 방법: 단일 균형 변수의 값이 0이 되는 시점을 기준으로 구간을 분리한다.
시간복잡도: O(N)
"""


# 1. 정답과 x인지 아닌지 차이 값, x를 0과 빈 문자열로 초기화한다.
# 2. s를 돌며 문자가 x인지 확인한다.
# 3. 만약 x인지 아닌지 차이값이 0일 때 즉, 문자열 구간이 시작될 때에는 x를 현재 문자로 지정하고 정답을 1 증가한다.
# 4. 만약 x와 현재 문자가 같다면 1 증가, 다르다면 1 감소를 한다.
def solution(s):
    answer = 0
    diff = 0
    x = ""

    for ch in s:
        if diff == 0:
            answer += 1
            x = ch

        diff += 1 if x == ch else -1

    return answer
