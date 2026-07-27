import pandas as pd

ages = [20, 22, 45, 78, 45, 34, 61, 42, 47, 29, 21, 80]
bins = [18, 25, 35, 60, 100] #범위 18< <=25, 25< <=35 ... 60< <=100
# default (18, 25] (25, 35] (35, 60] (60, 100]
cdata = pd.cut(ages, bins=bins)
print(cdata) # 범위로 라벨링된 데이터 출력
print(cdata.value_counts())
print()

#right = False 설정 시 범위가 [18, 25) [25, 35)
cdata = pd.cut(ages, bins=bins, right=False)
print(cdata)
print()

#라벨 이름 설정
cdata = pd.cut(ages, bins=bins, labels=['Youth', 'YoungAdult', 'MiddleAged', 'Senior'])
# Youth = 18-25 / YoungAdult = 25-35 / MiddleAged = 35-60 / Senior = 60-100
print(cdata)
print(cdata.value_counts())

'''
https://www.data.go.kr/data/15070003/fileData.do - 서울시설공단_서울도시고속도로 노선별 요일별 속도
https://www.data.go.kr/data/15048032/fileData.do - 서울교통공사_역별 일별 시간대별 승하차인원 정보
https://www.data.go.kr/data/15024830/fileData.do - 서울교통공사_지하역사 공기질 측정 정보
https://www.data.go.kr/data/15126779/fileData.do - 서울교통공사_호선별 불편민원 건수

https://www.data.go.kr/data/15044245/fileData.do - 서울교통공사_월별 환승유입인원

https://www.data.go.kr/data/15123586/fileData.do - 서울교통공사_노선별 지연시간 정보

https://www.data.go.kr/data/15054738/fileData.do - 서울특별시경찰청_경찰서별 5대범죄 발생 검거 현황
https://www.data.go.kr/data/15069446/fileData.do - 서울시설공단_서울도시고속도로 요일변동계수
서울 - 교통량/유동인구 관련 데이터
'''