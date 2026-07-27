import numpy as np

data1 = [6, 8.5, 0, 1]
print(data1)
arr1 = np.array(data1)
print(arr1)
print(type(arr1))

data2 = [[10,20,30],
        [40, 50, 60],
        [70, 80, 90]]
print()
print(data2)


arr2 = np.array(data2)
print(arr2)
print(arr2.shape) #3*3 array 출력
print(arr2.dtype) #int64

arr3 = np.array(data2,dtype=np.float64) #arr type을 float형태로 지정
print(arr3)