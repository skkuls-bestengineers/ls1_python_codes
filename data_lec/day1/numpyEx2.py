import numpy as np

arr1 = np.arange(0,10,2)
print(arr1) # 0 2 4 6 8

print(type(arr1))
print()

arr2 = np.linspace(-3,3,5) #그래프 그릴 때 자주 사용
# -3 시작 3 종료 , 5는 얼마나 균등하게 그래프를 자를 것이냐 (point 지점) ---- -3 -1.5 0 1.5 3
print(arr2)
print(type(arr2))

print()
arr3 = np.ones((2, 3)) #2*3짜리 배열을 1로 채움 (2,3) [2,3] list나 tuple 모두 가능
print(arr3)
print(type(arr3))

arr4 = np.zeros((4, 3)) #4*3짜리 배열을 0으로 채움
print(arr4)
print(type(arr4))

print()
arr5 = np.ones_like(arr4) #4*3을 1로 채움 .. ones_like 는 매개변수로 들어가는 애들의 크기를 one으로 채움 ... _like 유사 동작
print(arr5)