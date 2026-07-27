from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / 'data'
OUTPUT_DIR = BASE_DIR / 'output'

INQUIRY_PATH = DATA_DIR / 'customer_inquiries_clean.csv'
COUNTRY_MAPPING_PATH = DATA_DIR / 'country_mapping.csv'
LANGUAGE_MAPPING_PATH = DATA_DIR / 'language_mapping.csv'

OUTPUT_CSV_PATH = OUTPUT_DIR / 'customer_inquiries_standardized.csv'
UNMATCHED_PATH = OUTPUT_DIR / 'unmatched_country_language.csv'

def load_data(): #데이터 읽어올 것들 정리
    inquiry_df = pd.read_csv(INQUIRY_PATH, encoding='utf-8-sig')
    country_mapping_df = pd.read_csv(COUNTRY_MAPPING_PATH, encoding='utf-8-sig')
    language_mapping_df = pd.read_csv(LANGUAGE_MAPPING_PATH, encoding='utf-8-sig')

    return inquiry_df, country_mapping_df, language_mapping_df

def standardize_country(inquiry_df=pd.DataFrame, country_mapping_df = pd.DataFrame, ) -> pd.DataFrame:

    result_df = inquiry_df.merge(country_mapping_df,
                                 how = 'left',
                                 left_on = 'country',
                                 right_on = 'country_raw',
                                 )

    return result_df

def standardize_language(inquiry_df=pd.DataFrame, language_mapping_df = pd.DataFrame, ) -> pd.DataFrame:

    result_df = inquiry_df.merge(language_mapping_df,
                                 how = 'left',
                                 left_on = 'language',
                                 right_on = 'language_raw',
                                 )

    return result_df

def add_mapping_status(inquiry_df = pd.DataFrame)  -> pd.DataFrame: #국가와 언어가 기준정보에 정상적으로 연결이 됐는지 확인
        inquiry_df['country_mapping_status'] = (inquiry_df['country_code_2'].notna().map({True: 'MATCHED',
                                                                                         False: 'UNMATCHED'}))
        # map 장점 : notna 하면 T/F만 가지는 Series - 원래 함수로 하나하나 매칭 필요해야 하는데
        # dict을 넣어주면 Series의 값과 dictionary의 키 값과 매칭하여 반환 (bool 외 어떤 형태도 가능)

        inquiry_df['language_mapping_status'] = (inquiry_df['language_code']
                                                 .notna()
                                                 .map({True: 'MATCHED', False: 'UNMATCHED'}))

        #아예 처음부터 데이터에 관한 것들을 정리해두는 게 좋음
        inquiry_df['mapping_status'] = (inquiry_df[['country_mapping_status', 'language_mapping_status']]
                                       .eq('MATCHED') #equal - matching 값이 있는지 확인 -> True, True 등과 같이 dataframe 반환
                                       .all(axis=1) # 둘 다 MATCHED일 경우에만
                                       .map({True: 'MATCHED', False: 'CHECK'}))

        return inquiry_df

def main() -> None:
    inquiry_df, country_mapping_df, language_mapping_df = load_data()
    print(f'전체 문의 건수: {len(inquiry_df)}')
    print(f'국가 기준정보 건수: {len(country_mapping_df)}')
    print(f'언어 기준정보 건수: {len(language_mapping_df)}')


    standardized_df = standardize_country(
        inquiry_df = inquiry_df,
        country_mapping_df = country_mapping_df
    )

    standardized_df = standardize_language(
        inquiry_df=standardized_df,
        language_mapping_df=language_mapping_df
    )

    standardized_df = add_mapping_status(standardized_df)

    standardized_df = standardized_df.drop(columns=['country_raw', 'language_raw'])

    #unmatched된 데이터는 따로 둬서 사용하는 게 좋음
    unmatched_df = standardized_df[standardized_df['mapping_status'] == 'CHECK'].copy()

    print('=' * 80)
    print('매핑 결과')
    print('=' * 80)
    print(f'국가 매핑 성공: {int(standardized_df['country_code_2'].notna().sum())}건')
    print(f'언어 매핑 성공: {int(standardized_df['language_code'].notna().sum())}건')

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    standardized_df.to_csv(
        OUTPUT_CSV_PATH,
        index=False,
        encoding='utf-8-sig',
    )

    unmatched_df.to_csv(
        UNMATCHED_PATH,
        index=False,
        encoding='utf-8-sig',
    )


if __name__ == '__main__':
    main()

