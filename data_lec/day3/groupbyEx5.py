import pandas as pd
import numpy as np

states = ['ohio', 'new_york', 'vermont', 'florida', #east
          'oregon', 'nevada', 'california', 'idaho'] #west

data = pd.Series(np.random.randn(8), index=states)
data[['vermont', 'nevada', 'idaho']] = np.nan
print(data)

#결측치는 east의 평균/west의 평균으로 넣고 싶음
#groupby -  apply - fillna

group_label = ['East']*4 + ['West']*4
print(group_label)
print()

print(data.groupby(group_label).mean())

def fill_mean(group):
    return group.fillna(group.mean())

print(data.groupby(group_label).apply(fill_mean)) #groupby -> East 그룹 , West 그룹 2개 생성 - East 먼저 fill_mean을 적용 - East 그룹에 대한 평균 값으로 채움 / 이후 West
