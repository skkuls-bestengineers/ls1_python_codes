import numpy as np

arr1 = np.arange(1, 7).reshape(2, 3)
arr2 = np.arange(7, 13).reshape(2, 3)
print(arr1)
print()
print(arr2)
print()

print(np.concatenate((arr1, arr2), axis=0)) #행으로 붙임 (세로 방향으로 붙음)
print() # + tuple형태, list형태 무관
print(np.concatenate([arr1, arr2], axis=1)) #열로 붙임 (가로 방향으로 붙음)

print()
print(np.vstack([arr1, arr2])) #vertical하게 붙임
print()
print(np.hstack([arr1, arr2])) #horizon 방향으로 붙임
print()

print(np.stack([arr1, arr2])) #arr를 하나의 객체로 보고 붙여줌 default : axis = 0
print()
print(np.stack([arr1, arr2], axis=1))# 같은 행을 같은 객체에 붙여줌 - AI conv layer와 같이 같은 위치의 값을 합쳐야 할 경우 사용
print()

arr4 = np.arange(13, 19).reshape(2,3)
print(np.stack([arr1, arr2, arr4]))
print()
print(np.stack([arr1, arr2, arr4], axis=1))