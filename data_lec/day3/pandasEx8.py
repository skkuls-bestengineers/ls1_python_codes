import pandas as pd

df1 = pd.DataFrame({'key':['b','b','a','c','a','a','b'],
                    'data1':range(7)})
df2 = pd.DataFrame({'key':['a','b','d'],
                    'data2':range(3)})

print(df1)
print()
print(df2)

print(pd.merge(df1, df2, on='key')) #key 열을 기준으로 merge - default how = 'inner'
# #df1 에서 key b를 찾아 df2의 key b값과 join. - df1에서 b가 여러 번 나오니 df2의 동일 b값이 여러번 join됨
print()

print(pd.merge(df1, df2, on='key', how='right')) #df2에만 있는 d 포함
print()
print(pd.merge(df1, df2, on='key', how='left'))  #df1에만 있는 c 포함
print()

# join하고자 하는 컬럼명이 다를 때 on을 활용
df1 = pd.DataFrame({'lkey':['b','b','a','c','a','a','b'],
                    'data1':range(7)})
df2 = pd.DataFrame({'rkey':['a','b','d'],
                    'data2':range(3)})

print(pd.merge(df1, df2, left_on='lkey', right_on='rkey')) # 이 경우 lkey, rkey 칼럼이 모두 나옴
print()
print(pd.merge(df1, df2, left_on='lkey', right_on='rkey').drop('rkey', axis=1)) # 칼럼 drop해서 출력
print()

