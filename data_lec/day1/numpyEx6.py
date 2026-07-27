import numpy as np

arr1 = np.arange(10)
print(arr1)
print()

print(np.exp(arr1))
print()
print(np.square(arr1))
print()
print(np.sin(arr1))
print(np.cos(arr1))
print()

np.random.seed(12345)
arr2 = np.random.randn(5, 4) #5*4 random 배열 생성
print(arr2)
print(arr2.mean())
print(arr2.sum())
print(arr2.std())
print()

#2차원 기준-(5,4)일 때 axis=0이 5(행), axis=1은 4(열) ...차원 확장 시 axis도 증가
print(arr2.sum(axis=1)) #각 열에 해당하는 값들을 전부 더하기 = 행 별로 sum
print(arr2.sum(axis=0)) #각 행에 해당하는 값들을 전부 더하기 = 열 별로 sum
print()
print(arr2.max(axis=1)) #행의 각 열들 중에서 가장 큰 값 = 행의 max
'''
print()
arr3 = arr1.reshape(2,5)
print(arr3)
print(arr3.sum(axis=0))
print(arr3.sum(axis=1))
'''