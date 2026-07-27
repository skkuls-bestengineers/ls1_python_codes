'''
1. 4 X 7 형태의 데이터 행렬 randn함수를 이용하여 구성한다.

  ㄱ. 첫 번째 열 값으로 모든 행으로 정렬
  ㄴ. 두 번째 행 값으로 모든 열을 정렬

2. 아래 코드를 이용하여 데이터 프레임을 구성한다.
myindex = ['김구', '이봉창', '안중근', '윤봉길']
mycolumns = ['강남구', '은평구', '마포구', '용산구']
mylist = list(10 * onedata for onedata in range(1, 17))

 ㄱ.1번째 행 데이터를 조회
 ㄴ.1번째와 3번째 행 데이터를 조회
 ㄷ.'윤봉길'행만 조회
 ㄹ.'이봉창'과 '윤봉길' 행을 조회
 ㅁ.'윤봉길'행의 '은평구' 데이터만 조회
 ㅂ.'김구'와 '이봉창'의 '용산구'와 '은평구' 데이터 조회
 ㅅ.'은평구'의 값이 100이하인 행들을 조회
 ㅇ.'은평구'의 값인 100인 행들을 조회
 ㅈ.'김구'부터 '안중근' 까지 '용산구' 데이터를 80으로 변경
'''

import pandas as pd
import numpy as np

print('2.문제')
myindex = ['김구', '이봉창', '안중근', '윤봉길']
mycolumns = ['강남구', '은평구', '마포구', '용산구']
mylist = list(10 * onedata for onedata in range(1, 17))
mylist2 = np.array(mylist).reshape(4,4)
print(mylist2)
#
dframe = pd.DataFrame(mylist2, index=myindex, columns=mycolumns)
print(dframe)
print()
#
# # 1
print('ㄱ.')
print(dframe.iloc[1:2]) #print(dframe.iloc[[1]]) 도 범위로 인식
print()
# 2
print('ㄴ.')
print(dframe.iloc[[1, 3]])
print()
#3
print('ㄷ.')
print(dframe.loc['윤봉길'])
#dframe 형식 원하면 print(dframe.loc[['윤봉길']])
print()
#4
print('ㄹ.')
print(dframe.loc[['이봉창','윤봉길']])
print()
#5
print('ㅁ.')
print(dframe.loc['윤봉길', '은평구'])
#dframe 원하면 dframe.loc[['윤봉길'],['은평구']]
#seriese 원하면 dframe.loc[['윤봉길'], '은평구']
print()
#6
print('ㅂ.')
print(dframe.loc[['김구','윤봉길'], ['용산구','은평구']])
print()
#7
print('ㅅ.')
print(dframe['은평구']<=100)
print(dframe.loc[dframe['은평구']<=100])
print()
#8
print('ㅇ.')
print(dframe.loc[dframe['은평구']==100])
print()
#9 frame.loc['서울', 'two'] = 100
print('ㅈ.')
print(dframe.loc['김구':'안중근']['용산구'])
dframe.loc['김구':'안중근','용산구'] = 80
print(dframe)
print()


np.random.seed(0)
'''
print('1. 문제')
# 1
darr = np.random.randn(4, 6)
print(darr)
order = np.argsort(darr[:,0])
print('첫번째 열 값으로 정렬 idx: ')
print(order)
sorted_darr = darr[order]
print(sorted_darr)

#2
order2 = np.argsort(darr[1, :])
print('두번째 행 값으로 정렬 idx: ')
print(order2)
sorted_darr2 = darr[:, order2]
print(sorted_darr2)
'''
darr = np.random.randn(4, 6)
num_frame = pd.DataFrame(darr)
print(num_frame)
print()
print(num_frame.sort_values(by=[1]))
print()
print(num_frame.sort_values(by=[2], axis=1))