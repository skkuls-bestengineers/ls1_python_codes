from pathlib import Path
import html #html 처리
import re #정규식 사용
import unicodedata #유니코드 처리

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
INPUT_CSV_PATH = BASE_DIR / 'data' / 'customer_inquiries_raw.csv'
OUTPUT_DIR = BASE_DIR / 'output'
OUTPUT_CSV_PATH = OUTPUT_DIR / 'customer_inquiries.csv'

# ---- 정규식 ----
# r'...' : \를 일반 문자로 취급하는 원시 문자열(raw string)을 의미
#HTML 찾기
HTML_TAG_PATTERN = re.compile(r'<[^>]+>') #html 태그 <p> 등 처리 ... < 로 시작 ,  ^ : 부정 - ^>: >가 아닌 다른 글자 하나 이상(+) 존재 , > 로 끝남

#URL 찾기
URL_TAG_PATTERN = re.compile(r'https?://[^\s]+') #s? : s가 있어도 되고 없어도 됨 - https/http 둘 다, [^\s] : whitespace 제외 다른 글자 하나 이상

#연속된 공백 찾기
MULTIPLE_SPACE_PATTERN = re.compile(r'[ \t]+') #whitespace, tab 1 개 이상 연속인 경우

#연속된 줄바꿈 찾기
MULTIPLE_NEWLINE_PATTERN = re.compile(r'\n+') #여러줄바꿈에 대한 처리

def has_html(text: str) -> bool:
    return bool(HTML_TAG_PATTERN.search(text)) #값이 있는지 T/F

def has_url(text: str) -> bool:
    return bool(URL_TAG_PATTERN.search(text)) #url 값이 있는지 T/F

def has_line_break(text: str) -> bool:
    return bool('\n' in text or '\r' in text)

def has_extra_whitespace(text: str) -> bool:
    if text != text.strip():
        return True

    if '\t' in text:
        return True

    return bool(re.search(r' {2,}', text)) #{2,} : 앞에 있는 글자(whitespace)가 2개 이상

def clean_inquiry_text(text: str) -> str:
    '''
    1. 결측치 처리
    2. 유니코드 정규화
    3. HTML 특수 문자 복원
    4. HTML 태그 제거
    5. URL을 [URL]로 치환
    6. 줄바꿈과 탭을 공백으로 변환
    7. 연속 공백 정리
    8. 앞뒤 공백 제거
    '''

    #1 결측치 처리
    if pd.isna(text): #text에 na값이 있는지 확인
        return ""

    cleaned_text = str(text)

    #2 전각 문자와 호환 문자를 비교하기 쉬운 형태로 통일한다. (분해해서 다시 조립)
    # +) '가나다' <-> '가 나 다' 이런 식으로 공백이 되어 나오는 데이터 = 전각문자
    cleaned_text = unicodedata.normalize('NFKC', cleaned_text) #전각문자를 비교하기 쉬운 상태로 통합시킬 때

    #3 유니코드 정규화
    # &nbsp -> 공백
    # &quot -> " 등으로 복원
    cleaned_text = html.unescape(cleaned_text) #html 특수 문자 복원

    #4 태그 제거
    cleaned_text = HTML_TAG_PATTERN.sub(" ", cleaned_text) # tag pattern을 " "으로 치환

    # 5 url 치환
    cleaned_text = URL_TAG_PATTERN.sub("[URL]", cleaned_text)

    # 6 줄바꿈 등을 통일
    cleaned_text = cleaned_text.replace('\r\n', '\n').replace('\r', '\n')
    cleaned_text = MULTIPLE_NEWLINE_PATTERN.sub(' ', cleaned_text)  #여러줄 줄바꿈을 화이트스페이스

    # 7  연속 공백 정리
    cleaned_text = MULTIPLE_SPACE_PATTERN.sub(' ', cleaned_text)

    # 8 앞뒤 공백 제거
    cleaned_text = cleaned_text.strip()

    return cleaned_text

def main():
    if not INPUT_CSV_PATH.exists():
        print("입력 파일을 찾을 수 없습니다.")
        return

    inquiry_df = pd.read_csv(INPUT_CSV_PATH, encoding='utf-8-sig')
    print(inquiry_df.head())
    inquiry_df.info()

    inquiry_df['original_text'] = inquiry_df['inquiry_text']
    inquiry_df.info()

    text_series = (
        inquiry_df['original_text']
        .fillna('') #빈값처리
        .astype(str)

    )

    inquiry_df['had_html'] = text_series.apply(has_html)
    inquiry_df['had_url'] = text_series.apply(has_url)
    inquiry_df['had_line_break'] = text_series.apply(has_line_break)
    inquiry_df['had_extra_whitespace'] = text_series.apply(has_extra_whitespace)
    '''
    inquiry_df.info()
    print(inquiry_df.head())
    '''

    print(f'HTML 포함: {int(inquiry_df['had_html'].sum())}')
    print(f'URL 포함: {int(inquiry_df['had_url'].sum())}')
    print(f'줄바꿈 포함: {int(inquiry_df['had_line_break'].sum())}')
    print(f'불필요한 공백 포함: {int(inquiry_df['had_extra_whitespace'].sum())}')

    inquiry_df['before_length'] = text_series.str.len()
    inquiry_df['clean_text'] = inquiry_df['original_text'].apply(clean_inquiry_text)
    inquiry_df['after_length'] = inquiry_df['clean_text'].str.len()

    inquiry_df['inquiry_text'] = inquiry_df['clean_text']
    inquiry_df['clean_text'].drop(columns=['clean_text'], inplace=True)

    # comparison_df = inquiry_df[['inquiry_id', 'language', 'original_text', 'inquiry_text']]

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    print(inquiry_df.info())
    print(inquiry_df['clean_text'])
    inquiry_df.to_csv(OUTPUT_CSV_PATH, index=False, encoding='utf-8-sig')

if __name__ == '__main__':
    main()
