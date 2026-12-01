# coding-test-python

Python으로 풀이한 코딩 테스트 문제들을 정리하는 저장소입니다.

## 플랫폼 파이썬 버전

- **프로그래머스:** Python 3.13.13
- **백준:** Python 3.13.1

## 디렉토리 구조

```text
coding-test-python/
├── baekjoon/
│   ├── array/          # 배열
│   ├── math/           # 수학
│   └── string/         # 문자열
└── programmers/
    ├── arithmetic/     # 사칙연산
    ├── array/          # 배열
    ├── conditionals/   # 조건문
    ├── math/           # 수학
    ├── operation/      # 연산
    ├── output/         # 출력
    └── string/         # 문자열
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

### 난이도별 제한 시간

| 프로그래머스 | 백준 (solved.ac)    | 제한 시간 |
| ------------ | ------------------- | --------- |
| Lv.0         | Bronze              | 15분      |
| Lv.1         | Silver V ~ III      | 30분      |
| Lv.2         | Silver II ~ Gold IV | 45분      |
| Lv.3         | Gold III ~ I        | 60분      |

### 결과 표기

- **성공:** 제한 시간 내 스스로 해결
- **풀이 참고:** 제한 시간 초과 또는 풀이/힌트를 참고해 해결 _(복습 대상)_

## 풀이 목록

### 프로그래머스

| #   | 풀이 날짜  | 번호   | 문제                                                                                                | 유형     | 난이도 | 소요 시간        | 시간 복잡도             | 결과                     | 풀이                                                                                                                       |
| --- | ---------- | ------ | --------------------------------------------------------------------------------------------------- | -------- | ------ | ---------------- | ----------------------- | ------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
| 1   | 2026-11-28 | 181952 | [문자열 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181952)                 | 출력     | Lv.0   | 1분              | O(1)                    | 성공                     | [181952_print_string](programmers/output/181952_print_string.py)                                                           |
| 2   | 2026-11-28 | 181951 | [a와 b 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181951)                  | 출력     | Lv.0   | 1분              | O(1)                    | 성공                     | [181951_print_a_and_b](programmers/output/181951_print_a_and_b.py)                                                         |
| 3   | 2026-11-28 | 181950 | [문자열 반복해서 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181950)        | 출력     | Lv.0   | 1분              | O(N \* M)               | 성공                     | [181950_repeat_string](programmers/output/181950_repeat_string.py)                                                         |
| 4   | 2026-11-28 | 181949 | [대소문자 바꿔서 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181949)        | 출력     | Lv.0   | 1분              | O(N)                    | 성공                     | [181949_swap_case](programmers/output/181949_swap_case.py)                                                                 |
| 5   | 2026-11-28 | 181948 | [특수문자 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181948)               | 출력     | Lv.0   | 1분              | O(1)                    | 성공                     | [181948_print_special_chars](programmers/output/181948_print_special_chars.py)                                             |
| 6   | 2026-11-28 | 181947 | [덧셈식 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181947)                 | 출력     | Lv.0   | 1분              | O(1)                    | 성공                     | [181947_print_addition](programmers/output/181947_print_addition.py)                                                       |
| 7   | 2026-11-28 | 181946 | [문자열 붙여서 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/181946)          | 출력     | Lv.0   | 1분              | O(N + M)                | 성공                     | [181946_concat_strings](programmers/output/181946_concat_strings.py)                                                       |
| 8   | 2026-11-28 | 181945 | [문자열 돌리기](https://school.programmers.co.kr/learn/courses/30/lessons/181945)                   | 출력     | Lv.0   | 1분              | O(N)                    | 성공                     | [181945_rotate_string](programmers/output/181945_rotate_string.py)                                                         |
| 9   | 2026-11-28 | 181944 | [홀짝 구분하기](https://school.programmers.co.kr/learn/courses/30/lessons/181944)                   | 출력     | Lv.0   | 1분              | O(1)                    | 성공                     | [181944_check_even_odd](programmers/output/181944_check_even_odd.py)                                                       |
| 10  | 2026-11-28 | 181943 | [문자열 겹쳐쓰기](https://school.programmers.co.kr/learn/courses/30/lessons/181943)                 | 연산     | Lv.0   | 1분              | O(N)                    | 성공                     | [181943_overwrite_string](programmers/operation/181943_overwrite_string.py)                                                |
| 11  | 2026-11-28 | 120802 | [두 수의 합 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/120802)               | 사칙연산 | Lv.0   | 1분              | O(1)                    | 성공                     | [120802_add_two_numbers](programmers/arithmetic/120802_add_two_numbers.py)                                                 |
| 12  | 2026-11-28 | 120803 | [두 수의 차 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/120803)               | 사칙연산 | Lv.0   | 1분              | O(1)                    | 성공                     | [120803_subtract_two_numbers](programmers/arithmetic/120803_subtract_two_numbers.py)                                       |
| 13  | 2026-11-28 | 120804 | [두 수의 곱 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/120804)               | 사칙연산 | Lv.0   | 1분              | O(1)                    | 성공                     | [120804_multiply_two_numbers](programmers/arithmetic/120804_multiply_two_numbers.py)                                       |
| 14  | 2026-11-28 | 120805 | [몫 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/120805)                       | 사칙연산 | Lv.0   | 1분              | O(1)                    | 성공                     | [120805_get_quotient](programmers/arithmetic/120805_get_quotient.py)                                                       |
| 15  | 2026-11-28 | 120806 | [두 수의 나눗셈](https://school.programmers.co.kr/learn/courses/30/lessons/120806)                  | 사칙연산 | Lv.0   | 1분              | O(1)                    | 성공                     | [120806_divide_two_numbers](programmers/arithmetic/120806_divide_two_numbers.py)                                           |
| 16  | 2026-11-28 | 120807 | [숫자 비교하기](https://school.programmers.co.kr/learn/courses/30/lessons/120807)                   | 조건문   | Lv.0   | 1분              | O(1)                    | 성공                     | [120807_compare_numbers](programmers/conditionals/120807_compare_numbers.py)                                               |
| 17  | 2026-11-28 | 120808 | [분수의 덧셈](https://school.programmers.co.kr/learn/courses/30/lessons/120808)                     | 사칙연산 | Lv.0   | 3분              | O(log(min(분자, 분모))) | 성공                     | [120808_add_fractions](programmers/arithmetic/120808_add_fractions.py)                                                     |
| 18  | 2026-11-28 | 120809 | [배열 두 배 만들기](https://school.programmers.co.kr/learn/courses/30/lessons/120809)               | 배열     | Lv.0   | 1분              | O(N)                    | 성공                     | [120809_double_array](programmers/array/120809_double_array.py)                                                            |
| 19  | 2026-11-29 | 120899 | [가장 큰 수 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/120899)                 | 배열     | Lv.0   | 1분              | O(N)                    | 성공                     | [120899_find_the_largest_number](programmers/array/120899_find_the_largest_number.py)                                      |
| 20  | 2026-11-29 | 120812 | [최빈값 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/120812)                   | 배열     | Lv.0   | 13분             | O(N)                    | 성공                     | [120812_find_the_mode](programmers/array/120812_find_the_mode.py)                                                          |
| 21  | 2026-11-29 | 181942 | [문자열 섞기](https://school.programmers.co.kr/learn/courses/30/lessons/181942)                     | 연산     | Lv.0   | 2분              | O(N)                    | 성공                     | [181942_shuffle_strings](programmers/operation/181942_shuffle_strings.py)                                                  |
| 22  | 2026-11-29 | 181941 | [문자 리스트를 문자열로 변환하기](https://school.programmers.co.kr/learn/courses/30/lessons/181941) | 연산     | Lv.0   | 1분              | O(N)                    | 성공                     | [181941_convert_char_list_to_string](programmers/operation/181941_convert_char_list_to_string.py)                          |
| 23  | 2026-11-29 | 181940 | [문자열 곱하기](https://school.programmers.co.kr/learn/courses/30/lessons/181940)                   | 연산     | Lv.0   | 1분              | O(N \* M)               | 성공                     | [181940_multiply_string](programmers/operation/181940_multiply_string.py)                                                  |
| 24  | 2026-11-29 | 181939 | [더 크게 합치기](https://school.programmers.co.kr/learn/courses/30/lessons/181939)                  | 연산     | Lv.0   | 2분              | O(N)                    | 성공                     | [181939_combine_bigger](programmers/operation/181939_combine_bigger.py)                                                    |
| 25  | 2026-11-29 | 181938 | [두 수의 연산값 비교하기](https://school.programmers.co.kr/learn/courses/30/lessons/181938)         | 연산     | Lv.0   | 2분              | O(N)                    | 성공                     | [181938_compare_operation_values](programmers/operation/181938_compare_operation_values.py)                                |
| 26  | 2026-11-29 | 181937 | [n의 배수](https://school.programmers.co.kr/learn/courses/30/lessons/181937)                        | 연산     | Lv.0   | 1분              | O(1)                    | 성공                     | [181937_multiple_of_n](programmers/operation/181937_multiple_of_n.py)                                                      |
| 27  | 2026-11-29 | 181936 | [공배수](https://school.programmers.co.kr/learn/courses/30/lessons/181936)                          | 연산     | Lv.0   | 1분              | O(1)                    | 성공                     | [181936_common_multiple](programmers/operation/181936_common_multiple.py)                                                  |
| 28  | 2026-11-29 | 181935 | [홀짝에 따라 다른 값 반환하기](https://school.programmers.co.kr/learn/courses/30/lessons/181935)    | 조건문   | Lv.0   | 3분              | O(N)                    | 성공                     | [181935_return_different_values_by_odd_or_even](programmers/conditionals/181935_return_different_values_by_odd_or_even.py) |
| 29  | 2026-11-29 | 181934 | [조건 문자열](https://school.programmers.co.kr/learn/courses/30/lessons/181934)                     | 조건문   | Lv.0   | 3분              | O(1)                    | 성공                     | [181934_conditional_string](programmers/conditionals/181934_conditional_string.py)                                         |
| 30  | 2026-11-29 | 181933 | [flag에 따라 다른 값 반환하기](https://school.programmers.co.kr/learn/courses/30/lessons/181933)    | 조건문   | Lv.0   | 1분              | O(1)                    | 성공                     | [181933_return_different_values_by_flag](programmers/conditionals/181933_return_different_values_by_flag.py)               |
| 31  | 2026-11-29 | 120810 | [나머지 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/120810)                   | 사칙연산 | Lv.0   | 1분              | O(1)                    | 성공                     | [120810_find_remainder](programmers/arithmetic/120810_find_remainder.py)                                                   |
| 32  | 2026-11-29 | 120811 | [중앙값 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/120811)                   | 배열     | Lv.0   | 2분              | O(N log N)              | 성공                     | [120811_find_median](programmers/array/120811_find_median.py)                                                              |
| 33  | 2026-11-29 | 120813 | [짝수는 싫어요](https://school.programmers.co.kr/learn/courses/30/lessons/120813)                   | 수학     | Lv.0   | 1분              | O(N)                    | 성공                     | [120813_hate_even_numbers](programmers/math/120813_hate_even_numbers.py)                                                   |
| 34  | 2026-11-29 | 120814 | [피자 나눠 먹기 (1)](https://school.programmers.co.kr/learn/courses/30/lessons/120814)              | 수학     | Lv.0   | 5분              | O(1)                    | 성공                     | [120814_sharing_pizza_1](programmers/math/120814_sharing_pizza_1.py)                                                       |
| 35  | 2026-11-29 | 120815 | [피자 나눠 먹기 (2)](https://school.programmers.co.kr/learn/courses/30/lessons/120815)              | 수학     | Lv.0   | 4분              | O(1)                    | 성공                     | [120815_sharing_pizza_2](programmers/math/120815_sharing_pizza_2.py)                                                       |
| 36  | 2026-11-29 | 120816 | [피자 나눠 먹기 (3)](https://school.programmers.co.kr/learn/courses/30/lessons/120816)              | 수학     | Lv.0   | 3분              | O(1)                    | 성공                     | [120816_sharing_pizza_3](programmers/math/120816_sharing_pizza_3.py)                                                       |
| 37  | 2026-11-29 | 120817 | [배열의 평균값](https://school.programmers.co.kr/learn/courses/30/lessons/120817)                   | 배열     | Lv.0   | 2분              | O(N)                    | 성공                     | [120817_average_value_of_array](programmers/array/120817_average_value_of_array.py)                                        |
| 38  | 2026-11-30 | 120904 | [숫자 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/120904)                       | 문자열   | Lv.0   | 15분 초과 \| 4분 | O(N)                    | 풀이 참고 \| 1일 후 성공 | [120904_find_digit](programmers/string//120904_find_digit.py)                                                              |
| 39  | 2026-11-30 | 12921  | [소수 찾기](https://acmicpc.net/problem/1929)                                                       | 수학     | Lv.1   | 6분              | O(N log(log N))         | 성공                     | [12921_find_prime_numbers](programmers/math/12921_find_prime_numbers.py)                                                   |

### 백준

| #   | 풀이 날짜  | 번호  | 문제                                             | 유형   | 난이도   | 소요 시간         | 시간 복잡도     | 결과                     | 풀이                                                                |
| --- | ---------- | ----- | ------------------------------------------------ | ------ | -------- | ----------------- | --------------- | ------------------------ | ------------------------------------------------------------------- |
| 1   | 2026-11-29 | 2562  | [최댓값](https://acmicpc.net/problem/2562)       | 배열   | Bronze.3 | 5분               | O(N)            | 성공                     | [2562_maximum](baekjoon/array/2562_maximum.py)                      |
| 2   | 2026-11-30 | 10809 | [알파벳 찾기](https://acmicpc.net/problem/10809) | 문자열 | Bronze.2 | 13분              | O(N)            | 성공                     | [10809_find_alphabet](baekjoon/string/10809_find_alphabet.py)       |
| 3   | 2026-11-30 | 1929  | [소수 구하기](https://acmicpc.net/problem/1929)  | 수학   | Silver.3 | 30분 초과 \| 19분 | O(N log(log N)) | 풀이 참고 \| 1일 후 성공 | [1929_find_prime_numbers](baekjoon/math/1929_find_prime_numbers.py) |

## 재풀이 목록

### 프로그래머스

| 플랫폼       | 번호   | 문제                                                                          | 1일 후 예정일 | 1일 후 결과 | 3일 후 예정일 | 3일 후 결과 | 7일 후 예정일 | 7일 후 결과 |
| ------------ | ------ | ----------------------------------------------------------------------------- | ------------- | ----------- | ------------- | ----------- | ------------- | ----------- |
| 프로그래머스 | 120904 | [숫자 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/120904) | 2026-12-01    | 성공        | 2026-12-03    |             | 2026-12-07    |             |
| 백준         | 1929   | [소수 구하기](https://acmicpc.net/problem/1929)                               | 2026-12-01    | 성공        | 2026-12-03    |             | 2026-12-07    |             |
