"""
문제: 주사위 게임 3
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181916
유형: 조건문
소요 시간: 15분
결과: 성공
접근 방법: Counter를 사용하여 숫자당 몇 번 나왔는지 파악한다.
시간복잡도: O(1)
"""

# 1. a, b, c, d에서 나온 숫자가 몇 개가 동일한지 내림차순으로 만든다.
# 2. 만약 나온 숫자가 모두 같다면 1111 * a를 반환한다.
# 3. 만약 나온 숫자가 모두 다르다면 가장 작은 숫자를 반환한다.
# 4. 만약 나온 숫자가 2개는 같고 나머지 두 개는 다르다면 나머지 두 개의 숫자를 곱해 반환한다.
# 5. 만약 네 개 중 두 개씩 같다면 두 개를 더한 값에서 두 개를 뺀 값의 절댓값을 곱해서 반환한다.
# 6. 만약 세 개가 같고 하나가 다르다면 10 * 세 개가 나온 수 + 한 개가 나온 수의 곱을 반환한다.
from collections import Counter


def solution(a, b, c, d):
    counter = Counter([a, b, c, d]).most_common()

    if len(counter) == 1:
        return 1111 * a
    elif len(counter) == 4:
        return min(a, b, c, d)
    elif len(counter) == 3:
        return counter[1][0] * counter[2][0]
    else:
        if counter[0][1] == counter[1][1]:
            return (counter[0][0] + counter[1][0]) * abs(counter[0][0] - counter[1][0])
        else:
            return (10 * counter[0][0] + counter[1][0]) ** 2
