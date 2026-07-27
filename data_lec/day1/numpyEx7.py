import numpy as np

np.random.seed(1)

arr = np.random.randn(10, 4) * 4

print(arr)
print()

print((arr > 3).any(axis=1))
print()

print(arr[(arr>3).any(axis=1)]) #해당 행에 3보다 큰 원소가 하나라도 있으면 출력
print()
# print(arr[(arr>6).any(axis=0)]) # 행은 10개 열은 4개이기에 개수가 안 맞아서 에러
print(arr[:,(arr>6).any(axis=0)]) #행은 :로 해주고 열 부분에 연산자 대입

