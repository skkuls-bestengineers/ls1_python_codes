import matplotlib.pyplot as plt
import numpy as np
'''
plt.title('plotEx1')
plt.plot([10,3,7,4]) #값이 하나면 y값으로 사용됨 / 명시 안 하면 x는 디폴트로 사용됨
#plt.show()

plt.plot([10,20,30,40], [10,3,7,4]) #값이 2개면 첫번째가 x값, 두번째가 y값
#plt.show()

plt.plot([10,20,30,40], [10,3,7,4], 'rs--') #r : red 색상 / s: sqaure 마커 / -- dash: 점선
#plt.show()

# 명시적인 형태로 적은 버전 
# lw = linewidth, ls = linestyle, 
# ms = marker size, 
# mew = marker edge 두께, mec = marker edge 색, 
# mfc = marker face(내부) 색

plt.plot([10,20,30,40], [10,3,7,4],
         color='yellow', lw=5, ls='--', marker='o', ms=12, mew=5, mec='red', mfc='green')
#plt.show()

plt.plot([10,20,30,40], [10,3,7,4],
         color='yellow', lw=5, ls='--', marker='o', ms=12, mew=5, mec='red', mfc='green')
plt.xlim([0, 50]) #x 범위 지정
plt.ylim([-10, 30]) #y 범위 지정
#plt.show()



x = np.linspace(-np.pi, np.pi, 256)
y = np.cos(x)
plt.plot(x, y)
plt.xticks([-np.pi, -np.pi/2, 0, np.pi/2, np.pi], #x tick 설정
           ['-pi', '-pi/2', '0', 'pi/2', 'pi'],) #해당 tick들에 이름 설정

plt.yticks([-1,0,1],
           ['low', '0', 'high']) #y tick 설정
plt.show()


x = np.linspace(-np.pi, np.pi, 256)
y1, y2 = np.cos(x), np.sin(x)
plt.plot(x, y1)
plt.plot(x, y2) #2개 그래프 표시
plt.legend(loc=1) #그래프 별 label 명시 안 하면 정보가 안 뜸
plt.show()

plt.plot(x, y1, label='sin')
plt.plot(x, y2, label='cos')
plt.legend(loc=2) # loc으로 범례 위치 설정 / loc = best는 자동으로 넓은 공간에 띄움
plt.show()
'''
#subplot(2,1,1) -> 2개 행, 1개 열, 그중 1번째 위치
x = np.linspace(0, 30, 50)
y1 = np.cos(3 * np.pi * x) * np.exp(-2*x)
y2 = np.cos(3 * np.pi * x)

plt.subplot(2,1,1) #axes 첫번째 해당하는 객체 (2,1,1) instance 가져옴
plt.plot(x, y1, 'yo-', label='result1')
plt.xlabel('x1')
plt.ylabel('y1')
# 이 값은 2,1,1에 그려짐

plt.subplot(2,1,2)
plt.plot(x, y2, 'r.-', label='result2')
plt.xlabel('x2')
plt.ylabel('y2')
#여러 개 그리면 공간이 오밀조밀해져서 label이 없어질 수도 있음
#plt.tight_layout() #공간을 꽉 채워서 쓰도록 설정
#plt.subplots_adjust(left=0.1, right=0.9, top=0.9, bottom=0.1) #subplot의 l r t b edge 위치 설정
plt.subplots_adjust(hspace=0.9) #horizontal space 설정  -> 서브 플롯 간 수직 간격
plt.show()
#이 값은 2,1,2에 그려짐