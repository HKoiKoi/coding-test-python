"""
문제: 문자열 반복해서 출력하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181950
유형: 출력
소요 시간: 1분
결과: 성공
접근 방법: 문자열과 정수 곱셈으로 문자열을 정수만큼 반복 출력한다.
시간복잡도: O(N * M)
"""

str, n = input().strip().split(' ')

print(str * int(n))
