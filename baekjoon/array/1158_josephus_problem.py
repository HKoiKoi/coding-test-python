"""
문제: 요세푸스 문제
링크: https://acmicpc.net/problem/1158
유형: 배열
소요 시간: 30분 초과 → 18분(1일) → 15분(3일) → 26분(7일)
결과: 풀이 참고 → 성공(1일) → 성공(3일) → 성공(7일)
접근 방법: 배열과 나머지 연산으로 다음 인덱스를 계산해 제거 (TODO: deque로 개선)
시간복잡도: O(N^2)
"""

# 1. N, K를 입력받는다.
# 2. 요세푸스 문제를 푸는 함수를 만든다.
# 3. 요세푸스 순열을 담을 배열, 사람 배열, 인덱스를 각각 빈 배열, 1 ~ n 배열, K - 1로 초기화한다.
# 4. 사람 배열에 하나 남을 때까지 반복한다.
# 5. 사람 배열의 인덱스로 사람을 뽑아 요세푸스 순열에 넣는다.
# 6. 인덱스를 인덱스 + K - 1로 만들고 배열 인덱스에 적용시키기 위해 사람 배열의 길이로 나눈 나머지로 대입한다.
# 7. 마지막 하나 남은 원소를 요세푸스 순열에 넣는다.
# 8. 요세푸스 순열을 반환한다.
# 9. 문제에서 요청하는 출력 형식에 맞춰 출력한다.
import sys

input = sys.stdin.readline


def josephus_problem(n, k):
    josephus_array = []
    people = list(range(1, n + 1))
    idx = k - 1

    while len(people) > 1:
        josephus_array.append(people.pop(idx))

        idx = (idx + (k - 1)) % len(people)

    josephus_array.append(people[0])

    return josephus_array


N, K = map(int, input().split())

print("<" + ", ".join(map(str, josephus_problem(N, K))) + ">")
