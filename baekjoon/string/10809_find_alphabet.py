"""
문제: 알파벳 찾기
링크: https://acmicpc.net/problem/10809
유형: 문자열
소요 시간: 13분
결과: 성공
접근 방법: 아스키 코드를 활용해서 배열의 인덱스를 만듭니다.
시간복잡도: O(N)
"""

# 1. S를 입력받는다.
# 2. 알파벳 크기만큼의 길이를 가진 배열을 "-1"로 초기화한다.
# 3. S의 문자와 인덱스를 가지고 순회한다.
# 4. 아스키 코드를 활용해서 문자를 아스키 코드로 변환한 후 "a"의 아스키 코드를 빼 인덱스를 찾는다.
# 5. 해당 인덱스가 "-1"인 경우에만 해당 문자의 인덱스를 문자열로 넣는다.
# 6. 알파벳 배열을 공백으로 구분하여 출력한다.
import sys

input = sys.stdin.readline

S = input().rstrip()
alphabet_index_array = ["-1"] * 26

for i, ch in enumerate(S):
    if alphabet_index_array[ord(ch) - ord("a")] == "-1":
        alphabet_index_array[ord(ch) - ord("a")] = str(i)

print(" ".join(alphabet_index_array))
