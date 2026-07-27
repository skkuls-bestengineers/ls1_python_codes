import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

#dataframe으로도 그래프를 그릴 수 있음 - 빨리 그리고 싶을 때 활용 가능

np.random.seed(777)

frame = pd.DataFrame(np.random.rand(5,3),
                     index=['customer1', 'customer2', 'customer3', 'customer4', 'customer5'],
                     columns=['metric1', 'metric2', 'metric3'])
#figure객체와 axes 객체 생성해서 dataframe에다 전달 - 거기에 표현할 수 있도록

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 7))
frame.plot(kind='bar', #어떤 그래프를 그릴지
           ax=ax1, #어느 축에다 그릴지
           alpha=0.7,
           title='bar plot'
           )
ax1.set_xlabel('customer')
ax1.set_ylabel('value')
#plt.show() #index가 x축으로, column 값을 y축으로
# 바 그래프의 목적은 도수 값 얻기 위함
plt.setp(ax1.get_xticklabels(), rotation=30)# set property - tick 객체를 가져와서 권한을 넘겨서 - 30도 돌리게 함

frame.plot(kind='box',
           ax=ax2,
           title='box plot') # box 그래프에는 alpha 특성 없음
# box 그래프는 분포를 보기 위함 - x 축이 column이 됨
plt.show()