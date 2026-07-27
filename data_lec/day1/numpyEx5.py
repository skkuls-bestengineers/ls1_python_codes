import numpy as np

arr1 = np.array([[1,2,3],
                 [4,5,6]]) #2*3배열

print(arr1)
print()

barr1 = np.array([[False, True, False],
                  [True, False, False]])
print(barr1)
print()

print(arr1[barr1]) #True 인덱스인 애들만 출력
print()

barr2 = np.array([True, False]) #행 참조 : [0, 1]번째 행
print(barr2)
print(arr1[barr2]) #True 행 : [1,2,3] 이 나옴
print()

barr3 = np.array([True, False, True])
barr4 = np.array([[False, False, True], [True, False, True]])
print()
print('test')
print(arr1[barr4])
print(barr3)
print(arr1[:, barr3]) #모든 행을 가져와 - 각 행에 barr3(열)을 적용
# : [1True, 2False, 3True], [4True, 5False, 6True] = [1 3] [4 6]
print()
print(arr1[1:, barr3]) #1번 행부터 가져와 - 각 행에 barr3 적용 : [4 6]

print()
arr2 = np.array([[1,2,3],
                 [4,5,6],
                 [7,8,9]])
print(arr2[barr3, :]) #행에 barr3(행)을 적용 - 모든 열 출력 : [1 2 3] [7 8 9]
print()

#정규분포로부터 data를 random하게 가져옴
np.random.seed(42) #seed가 같으면 같은 random값이 나옴 - 재현성 확보 위함
data = np.random.randn(7, 4)
print(data)

print(data < 0) #0은 scalar여서 전체에 적용 - bool 값 반환
print(data[data < 0]) #0보다 작은 값들만 출력
print()

'''
data[data<0] = 0 #0보다 작은 값들은 0으로
print(data) 
'''

print(np.where(data < 0, 100, -20)) #0보다 작으면(True) 100, 같거나 크면(False) -20
print()
print(np.where(data < 0, data, 100)) #0보다 작으면 그대로, 같거나 크면 100
