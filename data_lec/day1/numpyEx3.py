import numpy as np

data1 = [10, 20, 30]
data2 = [40, 50, 60]
print(data1 + data2) #원래 concat됨

print()
arr1 = np.array(data1)
arr2 = np.array(data2)
print(arr1 + arr2) #np arr는 덧셈이 됨

print()
arr3 = np.array([[10, 20, 30],
                [40, 50, 60]])
arr4 = np.array([[1,2,3],
                [4,5,6]])
print(arr3 + arr4) #같은 위치 원소들끼리 더해짐

#broadcast 연산
print()
arr5 = np.array([100, 200, 300])
print(arr3 + arr5) #[10+100, 20+200, 30+300], [40+100, 50+100, 60+100]

#scalar 연산
print()
print(arr3 + 10000) #모든 원소들에 10000이 더해짐 [10+1000, 20+10000, 30+10000], [40+10000, 50+10000, 60+10000]

