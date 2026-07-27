import pandas as pd

frame1 = pd.read_csv('./data/ex2.csv') #c1 c2 .. . 이름이 없는 것 - 첫번째 행을 헤더로 잡음
print(frame1)
print()
frame2 = pd.read_csv('./data/ex1.csv') # a b c ... 칼럼 이름이 있는 것
print(frame2)
print()

new_frame1 = pd.read_csv('./data/ex2.csv', header=None) #헤더가 없는 csv임을 명시하면 첫번째 행을 헤더로 안 잡음
print(new_frame1)
new_frame2 = pd.read_csv('./data/ex2.csv',
                         header=None,
                         names=['one', 'two', 'three', 'four', 'msg']) #헤더가 없는 csv에 헤더 정보를 명시해줄 수 있음
print(new_frame2)
print()


#알고 보니 특정 열이 인덱스일 경우
frame3 = pd.read_csv('./data/ex2.csv',
                     header=None,
                     names=['one', 'two', 'three', 'four', 'msg'],
                     index_col='msg') #msg 칼럼을 index로 지정
print(frame3)

frame4 = pd.read_csv('./data/ex2.csv',
                     header=None,
                     names=['one', 'two', 'three', 'four', 'msg'],
                     index_col=3) #칼럼 idx 값으로 four 칼럼을 index로 지정
print(frame4)

# data 내에 주석이 있을 경우 = row를 skip하는 옵션 필요 / 없이 읽으면 엉망진창
frame5 = pd.read_csv('./data/ex4.csv',
                     skiprows=[0,2,3]) #0 2 3번 row를 skip해서 읽어옴
print(frame5)
frame6 = pd.read_csv('./data/ex4.csv')
print(frame6)