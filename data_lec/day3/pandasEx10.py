import pandas as pd
import numpy as np

#누락된 데이터에 대한 처리 함수

data = pd.Series([1, np.nan, 3.5, np.nan, 7])
print('\n',data,'\n')
print('\n',data.dropna(),'\n') #누락 data를 없앰 / inplace 옵션으로 원본 수정 가능
print('\n',data[data.notnull()],'\n') #.notnull() - null이 아닌 것에 대한 bool 값
# <-> isnull()- null이면 True

np.random.seed(12345)
df= pd.DataFrame(np.random.randn(7,3))
df.iloc[:4, 1] = np.nan
print('\n',df,'\n')
df.iloc[:2,2] = np.nan
print('\n',df,'\n')

print('\n',df.fillna(0),'\n') #NaN을 0으로 변경

print('\n',df.fillna({1:0.5,2:-1}),'\n') #dict를 활용해 1번 열에는 0.5를 NaN에, 2번 열에는 -1을 NaN에
print(df.fillna(pd.Series([0.5, -1], [1,2]))) #Series를 사용해 동일 기능
# index와 column 을 맞춰서 data를 채워넣음
print()

#결측치를 각 열의 평균값으로 넣어주고 싶은 경우
print(df.mean(),'\n') #Series
print('\n',df.fillna(df.mean()),'\n') #Series기에 column 값이랑 매칭돼서 data가 채워짐

#Series 객체만 들어가면 됨 - 함수도 세부 설정 가능
def f1(x):
    return x.max() - x.min()
result = df.apply(f1)
print('\n',result,'\n')
print('\n',df.fillna(result),'\n')
print('\n',df.fillna(df.apply(f1)),'\n')