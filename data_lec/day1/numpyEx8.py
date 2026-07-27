import numpy as np

arr = np.arange(8) # == np.arange(0,8,1) 축약형
print(arr)

arr2 = arr.reshape(4,2) #1차원 배열을 4*2배열로 재형성
print(arr2)
print(arr.reshape(2,4))
print()
print(arr2.T) #전치행렬 (Transpose) 행과 열을 뒤바꿔줌 - permute로도 가능 ... 다차원에서 활용
