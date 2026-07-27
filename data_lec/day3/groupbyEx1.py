import pandas as pd
import numpy as np

np.random.seed(0)

frame1 = pd.DataFrame({
    'city':['seoul', 'seoul', 'busan', 'busan', 'seoul'],
    'num': ['one', 'two', 'one', 'two', 'one'],
    'data1': np.random.randn(5),
    'data2': np.random.randn(5),
})
print(frame1)
print()

grouped1 = frame1.groupby('city')
print(grouped1) #groupby object - iterator
print()

for city in grouped1:
    print(city, end='\n\n') # 각 city group이 출력됨 - tuple type ( ) 로 출력

print(grouped1[['data1', 'data2']].mean()) # group 객체에 mean 함수 적용 -> 평균값 출력됨
print()

print(grouped1[['data2']].sum()) #하나 group만 가져와서도 가능
print()

for name, data in grouped1: # tuple형태기에 unpack할 수 있음
    print(f"city:'{name}'")
    print(data, end='\n\n')
    print(type(data)) # data type은 dataframe

#dictionary를 만들 때 방법 여러 개 / 그 중 하나가 [(),(),()] list와 tuple로 만드는 방법 / 또 하나는 keyword argument로 하는 방법
ldata = list(grouped1)
print(ldata) #list에 group tuple이 2개 들어가있음 / 각 tuple은 key와 data
ddata = dict(ldata)
print(ddata) #dict에 key -value 쌍으로 들어감
print()
print(ddata['busan'])
print()

#그래서 이걸 한 번에 사용 groupby object->list->dict
ddata2 = dict(list(grouped1))
print(ddata2)
print()
print(ddata2['seoul'])