import numpy as np

np.random.seed(1)

arr = np.random.randn(5, 3)
print(arr)
print()

arr.sort(axis=0) #열의 값이 오름차순되도록 sort함 -> arr 자체(본문)가 변형됨
print(arr)
''' 
내림차순으로 sort
arr.sort(axis=0, descending=True)
print(arr)
'''
print()
arr.sort(axis=1) #행의 값도 오름차순되도록 sort함
print(arr)