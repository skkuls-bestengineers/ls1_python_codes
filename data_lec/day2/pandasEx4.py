import pandas as pd
import numpy as np

sd1 = pd.Series([1,2,3,4,5,6],
                index=list('abcdef'))
print(sd1)
print()

print(sd1.drop(['a', 'c']))
print()
print(sd1)

sd1.drop(['a','c'], inplace=True) #inplace True로 설정 시 원본 수정
print(sd1)
print()

frame = pd.DataFrame(np.random.randn(4,4),
                     index=list('abcd'),
                     columns=list('wxyz'))
print(frame)
print()

print(frame.drop('a')) # a 행을 제거 (axis = 0)이 생략됨
print()
print(frame.drop('y', axis='columns')) # axis=1과 같은 의미
print(frame.drop('x', axis=1))
print()

print(frame.drop(index='c', columns='z', inplace=False))
print()
print(frame.drop(index='c', columns='z', inplace=True)) #inplace=True 시 return값이 없음 / false 시만 copy를 변형해서 return

