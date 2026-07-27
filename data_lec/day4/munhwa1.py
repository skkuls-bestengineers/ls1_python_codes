import numpy as np
import pandas as pd

lib_data = pd.read_csv('./proj_data/seoul_library.csv',
                       header=2,
                       index_col=1)
movie_data = pd.read_csv('./proj_data/seoul_movie.csv',
                         header=1,
                         index_col=1)

print('index:', lib_data.index)
print('index:', movie_data.index)
print(movie_data.head())
print(lib_data.head())
print(movie_data.info())
print(lib_data.info())
# 송파구 / 강남구 / 강서구 상위 3개
# 중구 / 종로구 / 용산구  하위 3개
# 조인 칼럼 : 구 이름
region_mask = ['송파구', '강남구', '강서구', '중구', '종로구', '용산구']
target_lib_data = lib_data.loc[region_mask, :]
print(target_lib_data)

target_movie_data = movie_data.loc[region_mask, :]
print(target_movie_data)

target_lib_data.drop('자치구별(1)', axis=1, inplace=True)
target_movie_data.drop('자치구별(1)', axis=1, inplace=True)

target_lib_data.index.name = '자치구'
target_movie_data.index.name = '자치구'

result = pd.merge(target_movie_data, target_lib_data, left_index=True, right_index=True, how='inner')
print(result)
result = result.loc[:, ['개소수 (개소)', '소계']]
result.columns = ['영화관 수', '도서관 수']
print(result)

# movie_lib_data = result.to_csv('./proj_data/movie_lib_data.csv')
print(result.reset_index(inplace=True))

# --------------------------------- #
pop_data = pd.read_csv('./proj_data/seoul_pop.csv')
wifi_data = pd.read_csv('./proj_data/free_wifi.csv')
pop_data.columns = ['자치구', '인구']
bin_data = pd.read_csv('./proj_data/total_bin_counts.csv')
bin_data.columns = ['자치구', '쓰레기통 개수']
art_gym_data = pd.read_csv('./proj_data/art_gym_sum.csv')
total_data = pd.merge(wifi_data, result, on='자치구')
total_data = pd.merge(total_data, pop_data, on='자치구')
sati_data = pd.read_csv('./proj_data/sati.csv')
total_data = pd.merge(total_data, sati_data, on='자치구')
total_data = pd.merge(total_data, bin_data, on='자치구')
total_data = pd.merge(total_data, art_gym_data, on='자치구')

print(total_data)

total_data.to_csv('./proj_data/total_data.csv')