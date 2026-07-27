import pandas as pd

frame = pd.read_excel('./data/class_info.xlsx') #class_info는 sheet가 2개
print(frame) #sheet가 하나만 들어옴 -> sheet_name으로 어떤 시트 가져올지 설정

frame2 = pd.read_excel('./data/class_info.xlsx',
                       sheet_name=1) #2번째 sheet 가져옴
print(frame2)

frame3 = pd.read_excel('./data/class_info.xlsx',
                       sheet_name=None)
print(frame3) #dataframe이 아니라 dictionary로 들어옴
print(frame3['1학년'])

frame4 = pd.read_excel('./data/class_info.xlsx',
                       sheet_name=['1학년', '2학년'])
print(frame4)  #여러 개 sheet를 가져오면 dictionary로 ㄷ르어옴

frame5 = pd.read_excel('./data/monthly_sales.xlsx')
print(frame5)  #이상하게 읽어옴 - 첫 줄을 header로 읽어오고 이후를 data로 봄 - 실질적으로 header는 두번째 줄

frame5_new = pd.read_excel('./data/monthly_sales.xlsx',
                           header=1,
                           index_col=0) #1번행(헤더)부터 읽고 index를 0번열로 설정
print(frame5_new)
print()

frame5_new.to_csv('./data/monthly_sales.csv') #frame5를 csv파일로 저장

# +) index가 명시 안 돼있으면 0 1 2 로 default로 인덱스가 붙어서 저장됨 (<anonymous>)

frame6 = pd.read_excel('./data/monthly_sales.xlsx',
                       header=1)
print(frame6)
frame6.to_csv('./data/monthly_sales2.csv')
# index = False 옵션으로 설정하면 없이 저장
frame6.to_csv('./data/monthly_sales3.csv', index=False)

