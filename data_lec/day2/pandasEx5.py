import pandas as pd
import numpy as np

obj = pd.Series(range(4), index=list('dabc'))
print(obj)
print(obj.sort_index(),'\n') #Data는 축에 귀속 - 행째로 순서가 바뀜

frame = pd.DataFrame(np.arange(8).reshape((2,4)),
                     index=['three','one'],
                     columns=list('dabc'))
print(frame)
print()
print(frame.sort_index(),'\n')
print(frame.sort_index(axis=1),'\n')
print(frame.sort_index(axis=1, ascending=False),'\n')

obj = pd.Series([4,7,-3,2])
print(obj)
print()
print(obj.sort_values(),'\n')

obj = pd.Series([4, np.nan, 7, np.nan, -3, 2])
print(obj)
print(obj.sort_values(),'\n')  #NaN을 가장 나중으로 정렬

frame = pd.DataFrame({'b':[4,7,-3,2], 'a':[0,1,0,1]})
print(frame, '\n')
print(frame.sort_values(by='b'), '\n') # b 열을 기준으로 행을 재정렬
print()
print(frame.sort_values(by=['a']), '\n')
print(frame.sort_values(by=['a','b']), '\n') # a 기준으로 soring 후 b 로도 sort
print(frame.sort_values(by=['a','b'], ascending=[False, True])) # a 기준으로 내림차순, b 기준으로 오름차순