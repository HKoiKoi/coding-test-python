# coding-test-python

Python으로 풀이한 코딩 테스트 문제들을 정리하는 저장소입니다.

## 플랫폼 파이썬 버전

- **프로그래머스:** Python 3.13.13
- **백준:** Python 3.13.1

## 디렉토리 구조

```text
coding-test-python/
└── programmers/
    ├── arithmetic/     # 사칙연산
    ├── array/          # 배열
    ├── conditionals/   # 조건문
    ├── operation/      # 연산
    └── output/         # 출력
```

## 파일 네이밍 규칙

```text
{문제번호}_{문제명_snake_case}.py
```

예시: `120802_add_two_numbers.py`

## 문제 주석 규칙

각 풀이 파일 최상단에 아래 형식의 docstring을 작성합니다.

```python
"""
문제: {문제명}
링크: {문제 링크}
유형: {문제 유형}
소요 시간: {풀이 시간}
결과: {성공 / 풀이 참고}
접근 방법: {핵심 풀이 방법}
시간복잡도: {시간복잡도}
"""
```

## 풀이 기준

### 난이도별 제한 시간 (프로그래머스 기준)

| 난이도 | 제한 시간 |
| ------ | --------- |
| Lv.0   | 15분      |
| Lv.1   | 30분      |
| Lv.2   | 45분      |
| Lv.3   | 60분      |

### 결과 표기

- **성공:** 제한 시간 내 스스로 해결
- **풀이 참고:** 제한 시간 초과 또는 풀이/힌트를 참고해 해결 _(복습 대상)_

## 풀이 목록

### 프로그래머스

| #   | 풀이 날짜  | 번호   | 문제                                                                                         | 유형     | 난이도 | 소요 시간 | 시간 복잡도            | 결과 | 풀이                                                                                  |
| --- | ---------- | ------ | -------------------------------------------------------------------------------------------- | -------- | ------ | --------- | ---------------------- | ---- | ------------------------------------------------------------------------------------- |
| 1   | 2026-11-28 | 181952 | [문자열 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181952)          | 출력     | Lv.0   | 1분       | O(1)                   | 성공 | [181952_print_string](programmers/output/181952_print_string.py)                      |
| 2   | 2026-11-28 | 181951 | [a와 b 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181951)           | 출력     | Lv.0   | 1분       | O(1)                   | 성공 | [181951_print_a_and_b](programmers/output/181951_print_a_and_b.py)                    |
| 3   | 2026-11-28 | 181950 | [문자열 반복해서 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181950) | 출력     | Lv.0   | 1분       | O(N \* M)              | 성공 | [181950_repeat_string](programmers/output/181950_repeat_string.py)                    |
| 4   | 2026-11-28 | 181949 | [대소문자 바꿔서 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181949) | 출력     | Lv.0   | 1분       | O(N)                   | 성공 | [181949_swap_case](programmers/output/181949_swap_case.py)                            |
| 5   | 2026-11-28 | 181948 | [특수문자 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181948)        | 출력     | Lv.0   | 1분       | O(1)                   | 성공 | [181948_print_special_chars](programmers/output/181948_print_special_chars.py)        |
| 6   | 2026-11-28 | 181947 | [덧셈식 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181947)          | 출력     | Lv.0   | 1분       | O(1)                   | 성공 | [181947_print_addition](programmers/output/181947_print_addition.py)                  |
| 7   | 2026-11-28 | 181946 | [문자열 붙여서 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181946)   | 출력     | Lv.0   | 1분       | O(N + M)               | 성공 | [181946_concat_strings](programmers/output/181946_concat_strings.py)                  |
| 8   | 2026-11-28 | 181945 | [문자열 돌리기](https://school.programmers.co.kr/learn/courses/30/lessons/181945)            | 출력     | Lv.0   | 1분       | O(N)                   | 성공 | [181945_rotate_string](programmers/output/181945_rotate_string.py)                    |
| 9   | 2026-11-28 | 181944 | [홀짝 구분하기](https://school.programmers.co.kr/learn/courses/30/lessons/181944)            | 출력     | Lv.0   | 1분       | O(1)                   | 성공 | [181944_check_even_odd](programmers/output/181944_check_even_odd.py)                  |
| 10  | 2026-11-28 | 181943 | [문자열 겹쳐쓰기](https://school.programmers.co.kr/learn/courses/30/lessons/181943)          | 연산     | Lv.0   | 1분       | O(N)                   | 성공 | [181943_overwrite_string](programmers/operation/181943_overwrite_string.py)           |
| 11  | 2026-11-28 | 120802 | [두 수의 합 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/120802)        | 사칙연산 | Lv.0   | 1분       | O(1)                   | 성공 | [120802_add_two_numbers](programmers/arithmetic/120802_add_two_numbers.py)            |
| 12  | 2026-11-28 | 120803 | [두 수의 차 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/120803)        | 사칙연산 | Lv.0   | 1분       | O(1)                   | 성공 | [120803_subtract_two_numbers](programmers/arithmetic/120803_subtract_two_numbers.py)  |
| 13  | 2026-11-28 | 120804 | [두 수의 곱 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/120804)        | 사칙연산 | Lv.0   | 1분       | O(1)                   | 성공 | [120804_multiply_two_numbers](programmers/arithmetic/120804_multiply_two_numbers.py)  |
| 14  | 2026-11-28 | 120805 | [몫 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/120805)                | 사칙연산 | Lv.0   | 1분       | O(1)                   | 성공 | [120805_get_quotient](programmers/arithmetic/120805_get_quotient.py)                  |
| 15  | 2026-11-28 | 120806 | [두 수의 나눗셈](https://school.programmers.co.kr/learn/courses/30/lessons/120806)           | 사칙연산 | Lv.0   | 1분       | O(1)                   | 성공 | [120806_divide_two_numbers](programmers/arithmetic/120806_divide_two_numbers.py)      |
| 16  | 2026-11-28 | 120807 | [숫자 비교하기](https://school.programmers.co.kr/learn/courses/30/lessons/120807)            | 조건문   | Lv.0   | 1분       | O(1)                   | 성공 | [120807_compare_numbers](programmers/conditionals/120807_compare_numbers.py)          |
| 17  | 2026-11-28 | 120808 | [분수의 덧셈](https://school.programmers.co.kr/learn/courses/30/lessons/120808)              | 사칙연산 | Lv.0   | 3분       | O(log(min(분자, 분모)) | 성공 | [120808_add_fractions](programmers/arithmetic/120808_add_fractions.py)                |
| 18  | 2026-11-28 | 120809 | [배열 두 배 만들기](https://school.programmers.co.kr/learn/courses/30/lessons/120809)        | 배열     | Lv.0   | 1분       | O(N)                   | 성공 | [120809_double_array](programmers/array/120809_double_array.py)                       |
| 19  | 2026-11-29 | 120899 | [가장 큰 수 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/120899)          | 배열     | Lv.0   | 1분       | O(N)                   | 성공 | [120899_find_the_largest_number](programmers/array/120899_find_the_largest_number.py) |
| 20  | 2026-11-29 | 120812 | [최빈값 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/120812)            | 배열     | Lv.0   | 13분      | O(N)                   | 성공 | [120812_find_the_mode](programmers/array/120812_find_the_mode.py)                     |

### 백준

| #   | 풀이 날짜  | 번호 | 문제                                       | 유형 | 난이도   | 소요 시간 | 시간 복잡도 | 결과 | 풀이                                           |
| --- | ---------- | ---- | ------------------------------------------ | ---- | -------- | --------- | ----------- | ---- | ---------------------------------------------- |
| 1   | 2026-11-29 | 2562 | [최댓값](https://acmicpc.net/problem/2562) | 배열 | Bronze.3 | 5분       | O(N)        | 성공 | [2562_maximum](baekjoon/array/2562_maximum.py) |
