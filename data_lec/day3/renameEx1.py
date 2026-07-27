import pandas as pd
import numpy as np

data = pd.DataFrame(np.arange(12).reshape(3, 4),
        index=['Ohio', 'Colorado', 'New York'],
        columns=['one', 'two', 'three', 'four'])
print(data)
print(data.index.map(str.upper), '\n')
data.index = data.index.map(str.upper)
print(data, '\n')
print(data.index)
print(data.rename(index=str.title, columns=str.upper), '\n') #data.rename은 원본 훼손 X -> 원본 index는 모두 upper
print(data.rename(index={'OHIO':'INDIANA'},
                  columns={'three':'peekaboo'})) #OHIO index를 INDIANA로 이름 변경 / three column명을 peekaboo로 변경
