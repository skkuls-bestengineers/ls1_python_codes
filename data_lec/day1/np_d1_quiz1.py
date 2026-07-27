import numpy as np

scores = np.array([
    [98, 70, 99],
    [60, 55, 65],
    [92, 88, 95],
    [75, 80, 78],
    [50, 45, 60]
    ]) #5*3 arr

bonus = np.array([5, 0, 3])

#1 원본 성적 배열과 배열의 모양 출력
print('1:')
print(scores)
print(scores.shape)
print()

# 2 브로드캐스팅을 이용하여 과목별 추가 점수 적용
print('2:')
scores2 = scores+bonus
print(scores2)
print()

# 3 추가 점수를 적용한 결과가 100을 초과하면 100으로 변경
print('3:')
scores2[scores2>100]=100
print(scores2)
print()

#4 각 학생의 총점 계산
print('4:')
student_totals = scores2.sum(axis=1)
#print(scores2.sum(axis=1))
print(student_totals)
#5 각 학생의 평균 계산
print('5:')
#print(scores2.sum(axis=1)/3)
print(scores2.mean(axis=1))
print()

#6 각 과목의 평균 계산
print('6:')
#print(scores2.sum(axis=0)/5)
print(scores2.mean(axis=0))
print()

#7 한 과목이라도 95점 이상인 학생 찾기
# print(arr[(arr>3).any(axis=1)]) #해당 행에 3보다 큰 원소가 하나라도 있으면 출력
print('7:')
print(scores2[(scores2>=95).any(axis=1)])
print()

# 8 한 학생이라도 100점을 받은 과목 찾기
print('8:')
print(scores2[:, (scores2==100).any(axis=0)])
print()


# 9 학생별 성적을 오름차순으로 정렬
print('9:')
#scores2.sort(axis=1)
#print(scores2)
sorted_scores = np.sort(scores2, axis=1)
print(sorted_scores)
print()

# 10 모든 점수 중 60점 미만인 값만 출력
#print(np.where(data < 0, data, 100)) #0보다 작으면 그대로, 같거나 크면 100
print('10:')
#scores3 = np.where(scores2 < 60, scores2, 0)
#print(scores3[scores3>0])
low_scores = scores2[scores2 < 60]
print(low_scores)