import pandas as pd
import numpy as np

np.random.seed(0)
frame1 = pd.DataFrame([[10,20,30], [40,50,60]]) #같은 idx가 같은 column 으로 들어감 (객체가 하나의 행처럼 들어감)
print(frame1)
print()

frame2 = pd.DataFrame([[10,20,30], [40,50,60]],
                      index=['one', 'two'],
                      columns=['first', 'second', 'third'])
print(frame2)
print()

ldata = [('김가', 180, 90),('최가', 170, 80),('이가', 160, 50)]
frame3 = pd.DataFrame(ldata,
                      index=[100, 101, 102],
                      columns=['이름', '신장', '몸무게'])
print(frame3)
print()

ddata = {'state': ['ohio', 'ohio', 'nevada', 'nevada'], #series1
         'year': [2022, 2023, 2022, 2023], #series2
         'pop': [1.5, 1.9, 2.3, 2.7] #series3
         }
print(ddata)
print()

frame4 = pd.DataFrame(ddata,
                      columns=['year', 'pop', 'state'],
                      index=['one', 'two', 'three', 'four']) #key 기반으로 데이터를 가져옴 - 원본 우선이 아니라 column 우선
print(frame4)
print()

print(frame4['year']) #year Series를 출력
print(frame4.year) # .접근도 가능

frame5 = pd.DataFrame(ddata,
                      columns=['year', 'area', 'state'])
print(frame5) #없는 column이 우선돼서 NaN이 출력됨
print()

#행으로는 접근 불가 (데이터 형식이 다름)
# print(frame4.loc['one']) #행 기준으로 Series 객체를 새로 생성 (location)
# print(type(frame4.loc['one']))
# print(frame4.loc['one'].values)
# print()
#
# sd1 = frame4.loc['one']
# print(sd1)
# print(sd1.values) #이전에는 상위 type인 문자열로 됐는데 최근에 기존 data type을 보존하도록 변경됨 (python version 상)
# print()

#Series를 Dataframe에 추가하고 싶을 때
# insertData1 = pd.Series([1000, 1000, 7000, 7000])
# frame4['area'] = insertData1
# print(frame4) #area가 NaN으로 삽입됨 - index를 기준으로 들어가게 되는데 'one', 'two' 인덱스가 없어서 삽입이 안 됨

# insertData2 = pd.Series([1000, 1000, 7000, 7000],
#                         index=['one', 'two', 'three', 'five']) #index를 명시해서 붙이는 게 좋음 - 실수 방지
# frame4['area'] = insertData2
# print(frame4) #four 대신 index가 'five'라서 four에는 NaN임

#Series에는 column이 없음  = index와 data로 지정
insertData2 = pd.Series([1000, 1000, 7000, 7000],
                       index=['one', 'two', 'three', 'four']) #index를 명시해서 붙이는 게 좋음 - 실수 방지
frame4['area'] = insertData2
print(frame4)

#Row로 'five'를 추가하고 싶을 때
insertData3 = pd.Series([2022, 3.4, 'utah', 5000],
                        index=['year', 'pop', 'state', 'area']) #index 있어야
frame4.loc['five'] = insertData3 #행이기에 loc 필요
print(frame4)
print()

#표 형식
frame4.index.name = 'id' #인덱스의 이름을 지정
frame4.columns.name = 'info' #column의 이름을 지정
print(frame4)