import pandas as pd
'''
sd1 = pd.Series([4,9,2,8,1,7], index=list('abcdef'))
print(sd1)
print()

print(sd1[['b', 'd']])
print(sd1.iloc[[1, 3]]) # i=index - numpy와 같이 기존 idx기반으로 data 가져옴
print()

print(sd1.iloc[4:6]) #4 idx부터 6미포함
print()
print(sd1['e':'f']) #slicing f포함 - 이름 기반 접근이기에 맨뒤가 뭐일지 모르기 때문
'''
import numpy as np

frame = pd.DataFrame(np.arange(16).reshape((4,4)),
                     index=['서울', '부산', '인천', '대전'],
                     columns=['one', 'two', 'three', 'four'])
print(frame)
print()

#부산 행의 two 열 값 가져오는 방식
print(frame['two']['부산'])
print(frame.loc['부산']['two'])
# print(frame.loc['부산']['two']) 는 작동 안 함
print(frame.loc['부산', 'two']) #Dataframe은 Series 기반으로 접근하는데 '부산' 읽고 'two' 읽는 건 행-열 순서이기에 안 맞음
# 행에 먼저 접근하도록 loc 활용
print(frame.iloc[1,1]) #1 인덱스 행 (부산)의 1 인덱스 열 (two)
print(frame.iloc[2,1]) #2 행 1열
print(type(frame.iloc[1,1])) # 정수 data
print()

print(frame.iloc[1:, 2:])
print(frame.loc['부산': , 'three': ])
print()

print(frame.iloc[1:2, 1:2]) #행, 열을 범위로 잡음 - Dataframe type / Series가 아님 <->frame.iloc[1,1]과 다름
print(type(frame.iloc[1:2, 1:2]))
print()

print(frame.iloc[1:2, 1]) # Series - 행 범위 중 하나 data -> Series
print(type(frame.iloc[1:2,1]))
print()

print(frame.iloc[:, :2])
print(frame.three > 5)
print(frame.iloc[:, :2][frame.three > 5]) # 잘린 dataframe에 frame.three > 5 기반 bool indexing이 적용된 것
print()

print(frame.iloc[1:3, 2:])
print([frame.iloc[1:3].three>8])
print(frame.iloc[1:3, 2:][frame.iloc[1:3].three>8])
print()

frame.loc['서울', 'two'] = 100
print(frame)

frame.loc['부산'] = 100
print(frame)