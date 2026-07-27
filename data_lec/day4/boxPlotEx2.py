import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

frame = pd.read_csv('./data/tips.csv')

print(frame.time.unique()) #time의 unique 값 출력

dinner = frame.loc[frame['time'] == 'Dinner', 'total_bill']
dinner.index.name = 'Dinner'
print(dinner)

lunch = frame.loc[frame['time'] == 'Lunch', 'total_bill']
lunch.index.name = 'Lunch'
print(lunch)

#subplots 방법
fig, axes = plt.subplots(1, 2, figsize=(10,5)) #subplot(1,2,2) = 1*2짜리 중 2번째 객체를 가져옴
# 얘는 figure 객체와 axes 객체 (2개)를 넘겨줌 + figsize도 설정 가능

print(axes)

axes[0].boxplot(dinner, vert=True, showmeans=True)
axes[0].set_title('Dinner')
#plt.show() # axes[0]만 그려짐
axes[1].boxplot(lunch, vert=True, showmeans=True)
axes[1].set_title('Lunch')
plt.show()