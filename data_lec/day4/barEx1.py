import matplotlib.pyplot as plt

plt.rc('font', family='Malgun Gothic') #한글 나오게 설정

customer = ['김길동', '강길동', '최길동', '이길동', '오길동']
y_data = [120, 90, 200, 110, 190]

''' matplotlibEx1.py 에서 사용한 형태
plt.subplot(2,1,1) #axes 첫번째 해당하는 객체 (2,1,1) instance 가져옴
plt.plot(x, y1, 'yo-', label='result1')
'''

fig = plt.figure(figsize=(6,4)) #인치 사이즈로 figure(본판) 객체 크기 설정
ax1 = fig.add_subplot(1,1,1) #figure 객체로부터 plot할 때 - 근본적 형태 -> axes 객체 받아옴
#fig.add_subplot(111) 콤마 생략된 형태도 가능

ax1.bar(customer, y_data, color='darkblue')
ax1.set_xlabel('고객이름') #객체에서 label 세팅할 때 쓰는 함수
ax1.set_ylabel('수요')

plt.show()