import pandas as pd

'''
sdata = pd.Series(list('abaeacvfc'))
print(sdata)
print(sdata.value_counts()) #data가 몇 번 나오는지 cnt 값을 담은 Series 객체 생성
print()
'''


# data chunking ex
chunker = pd.read_csv('./data/ex6.csv', chunksize=1000) #1000개 씩 잘라서 전달할 수 있는 reader 객체 생성
print(chunker)

#큰 data라면 value_counts의 경우에도 잘라서 합쳐서 연산해야 함
tot = pd.Series([], dtype='float64') #빈 series 생성

for chunk in chunker: #chunker는 iterator를 지원하기에 1000개씩 잘라서 해줌
    # print(chunk, end='\n\n')
    # tot.add(chunk['key'].value_counts()) #기존 값에 더해주겠다 - 게산값에 Null이 들어가면 결괏값이 Null이 되어버림 (tot가 비어있기에 nan값으로 들어가게 됨)
    tot = tot.add(chunk['key'].value_counts(), fill_value=0) #NaN 값을 0으로 넣어서 써야 함
print(tot) #key 빈도 수 저장


# 빈도 높은 걸 쓰고 싶음
tot.sort_values(ascending=False, inplace=True) #tot 원본을 내림차순으로 변경
print(tot[:10]) # 빈도 수가 높은 상위 10개를 출력

