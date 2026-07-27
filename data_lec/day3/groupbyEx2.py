import pandas as pd
import numpy as np

np.random.seed(42)

frame = pd.DataFrame(np.random.randn(5,5),
                     index=['joe', 'steve', 'wes', 'jim', 'travis'],
                     columns=['a','b','c','d','e'])

print(frame)
#groupby는 중복을 기준으로 함
#frame.groupby('a') # as_index: bool = True가 default임 (by='a')가 생략된 셈
#frame.groupby(axis=1) #pandas 3.0 이전에 axis=1로 줄 수 있었음 - 열을 기준으로 하라고 시킴
#frame.T.groupby(mapping)으로 사용해야 함 (pandas 버전 3.0 이후)

print(frame.T)
# a b e (red) / c d (blue) 와 같이 이름이 다른데 같은 그룹군인 경우가 대부분
mapping = {'a': 'red', 'b': 'red', 'c': 'blue', 'd': 'blue', 'e': 'red'} #dict형식으로 직접 매핑
grouped1 = frame.T.groupby(mapping)
print(grouped1.sum())
print()


labeling = ['one', 'one', 'one', 'two', 'two']
grouped2 = frame.groupby(labeling) #dataframe에다 labeling 열을 붙인 것과 똑같음 (cut을 통한 것과 유사 형태)
print(grouped2.mean())
print()

grouped3 = frame.groupby(len) #이름 인덱스의 자릿수를 계산해서 넘김
print(grouped3.sum())
#python에서 인자를 명시 안 하면 정의하는 순서대로 들어감 by= 첫번째 매개변수이기에 by=이라고 명시 안 해도 바로 들어가는 것
grouped4 = frame.groupby(lambda x: x[-1]) # x에 들어가는 건 인덱스 값 (str)
print(grouped4.sum())

def func(x):
    return x[-1]

grouped5 = frame.groupby(func)
print(grouped5.sum())
