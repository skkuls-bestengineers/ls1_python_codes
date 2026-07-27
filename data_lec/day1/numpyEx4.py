import numpy as np

arr1 = np.array([5,7,1,9,8,4,2])
print(arr1)
print(arr1[1])
print(arr1[-1]) #reverse 순서 뒤에서 첫번째 - 크기 모를 때 활용 좋음

#slicing
print(arr1[2:5]) # arr1[2] arr1[3] arr1[4] 출력
print(arr1[-3:]) #뒤에서 3개 출력 arr1[-3], arr1[-2], arr1[-1]
print()

arr2 = np.array([[2, 3, 7, 1],
                [40, 50, 10, 20],
                [100, 200, 300, 500]
                ])
print(arr2)

#[row, col]
print(arr2[1,1]) #50 출력
print(arr2[1][1]) #arr2[1]을 먼저 가져옴 : [40,50,10,20] - 여기서 [1] item 가져옴 : 50
print()

print(arr2[1:, 2:]) #행은 1번부터 끝까지, 열은 2번열부터 끝까지 -
print(arr2[1:][2:]) #arr2의 1번째 행부터 (1, 2) - 그 중 2번째 행부터 끝 (없음...행이 2개뿐) : 빈 배열 출력
print(arr2[1:][1:]) #arr2의 1번째 행부터 (1, 2) - 그 중 1번째 행부터 끝 : 100,200,300,500
print(arr2[1:][0:]) #arr2의 1번째 행부터 (1, 2) - 그 중 0번째 행부터 끝 : [40,50,10,20] [100,200,300,500]




