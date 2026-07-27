import numpy as np

np.random.seed(0)
data = np.random.randn(10) #평균 0, 표준편차 1인 분포도에서 10개 난수 생성
print(data)
print()

data2 = np.random.normal(loc=10, scale=5, size=[10000,3]) #평균값(loc): 10, 표준편차(std):5 분포도에서 size만큼 난수 생성
print(data2)
print(data2.shape)
print(data2.mean()) #평균값 10과 유사
print(data2.std()) #표준편차 5와 유사
print()

data3 = np.random.randint(low=1, high=10, size=[10,3]) #low 이상 high 미만인 정수형 난수 생성
print(data3)
print()
#shuffle은 원문을 바꿈
data4 = np.arange(10)
print(data4)
np.random.shuffle(data4)
print(data4)
print()

#permutation은 copy를 바꿈 (원문 변형 X)
data5 = np.arange(10)
print(data5)
np.random.permutation(data5)
print(data5)
data6 = np.random.permutation(data5)
print(data6)

data7 = np.array([], dtype=np.float64) #빈 배열 선언 - 빈 list로 array 만듦 - 이 경우 dtype 명시 권장
print(data7)