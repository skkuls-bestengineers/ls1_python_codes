'''2.  실습 문제: 학생 성적 관리

여러 학생의 이름과 국어, 영어, 수학 점수를 반복해서 입력받아 성적을 분석하는 프로그램을 작성하세요.

요구사항

1. 학생의 이름과 국어, 영어, 수학 점수를 입력받습니다.
2. 입력한 이름은 리스트에, 점수는 2차원 리스트에 저장합니다.
3. 계속 입력할 것인지 `y/n`으로 확인하며, `n`을 입력하면 입력을 종료합니다.
4. 점수 데이터를 NumPy 배열로 변환한 뒤 전체 성적을 출력합니다.
5. `axis=0`을 이용하여 국어, 영어, 수학의 과목별 총점을 출력합니다.
6. 성적을 조회할 학생의 이름을 입력받습니다.
7. 이름 배열과 불리언 인덱싱을 이용하여 해당 학생의 점수를 찾습니다.
8. 조회한 학생의 과목 점수, 평균, 표준편차, 분산을 출력합니다.
9. 입력한 이름의 학생이 없으면 `해당 학생을 찾을 수 없습니다.`를 출력합니다.

 실행 조건

* 학생 이름은 중복되지 않는다고 가정합니다.
* 점수는 `국어 영어 수학` 순서로 입력합니다.
* 점수는 공백으로 구분된 정수 3개를 입력합니다.
* NumPy의 `array`, `sum`, `mean`, `std`, `var`와 불리언 인덱싱을 사용합니다.'''

import numpy as np
std_names = []
std_scores = []
idx = 0
user_input = 'y'

while user_input == 'y':
    user_input = input('학생 이름 입력: ')
    std_name = user_input
    std_names += [std_name]

    user_input = input('국어 영어 수학 점수 입력: ')
    score_arr = user_input.split()
    std_scores += [score_arr]

    user_input = input('학생을 추가 입력하려면 y, 하지 않는다면 n을 입력하세요:')


print('학생 이름 리스트: ')
print(std_names)
print('학생 점수 리스트: ')
print(std_scores)
print()

scores_arr = np.array(std_scores)
scores_arr = scores_arr.astype(int)
print('Numpy 배열 전체 성적 출력:')
print(scores_arr)
print('과목별 총점 출력:')
print(scores_arr.sum(axis=0))

print('성적을 조회할 학생의 이름을 입력하세요:')
find_std = input()
#print((arr > 3).any(axis=1))
if find_std not in std_names:     #9
    print('해당 학생을 찾을 수 없습니다.')
else:
    mask = (np.array(std_names) == find_std)
    print(mask)
    print(scores_arr[mask]) #7
    '''
    idx = std_names.index(find_std)
    print('students at'+idx)
    print(scores_arr[idx]) #7
    '''
    # 8
    target_score = scores_arr[mask]
    print('조회한 학생의 과목 점수:')
    print(target_score)
    print('조회한 학생의 평균: ')
    print(target_score.mean())
    print('조회한 학생의 표준편차: ')
    print(target_score.std())
    print('조회한 학생의 분산: ')
    print(target_score.var())

