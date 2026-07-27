from pathlib import Path
import pandas as pd
from pypdf import PdfReader

# __file__ : 현재 실행 중인 파이썬 파일의 경로 / Path(__file__): 경로 객체로 변환
# resolve() :절대 경로로 만들어줌 / .parent : 파일명을 떼어내고 파일이 들어있는 상위 폴더 경로를 가져옴
BASE_DIR = Path(__file__).resolve().parent
PDF_PATH = BASE_DIR / 'data' / 'global_customer_support_report.pdf'
OUTPUT_PATH = BASE_DIR / 'output' / 'pdf_page_text.csv'

# 어떤 data가 들어오고 어떤 data가 return되는지 형식 지정 가능해서 좋음
def extract_pdf_pages(pdf_path: Path) -> pd.DataFrame:
    """
    :return:
    file name   :원본 pdf 파일명
    page_number : pdf 페이지 번호
    page_text   : 해당 페이지에서 추출한 텍스트
    character_count : 추출한 문자의 개수
    """

    # 데이터를 하나 처리하고 끝낼 게 아니기에 - 문제가 될 수 있는 것들을 앞에서 체크하고 exception 처리하는 게 중요
    if not pdf_path.exists(): #pdf가 없다면
        raise FileNotFoundError(f'pdf 파일을 찾을 수 없습니다.: {pdf_path}')

    reader = PdfReader(str(pdf_path)) # 페이지 당 읽어와서 해당 페이지의 정보값을 가져오는 객체

    page_readers = []

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text() or "" #page text, 만약 읽어올 수 없으면 빈 텍스트를 반환
        page_text = page_text.strip() #whitespace 제거

        #보통 dictionary 형태로 처리 (json은 dict과 호환 쉽기 때문)
        page_readers.append(
            {
                'file_name': pdf_path.name,
                'page_number': page_number,
                'page_text': page_text,
                'character_count': len(page_text),
                # list 형태에 dict 형식 => dataframe 으로 만들어줄 수 있음 (key가 컬럼)
            }
        )
    return pd.DataFrame(page_readers)


def main():
    pdf_df = extract_pdf_pages(PDF_PATH)

    print(f'전체 페이지 수 : {len(pdf_df)}') #pdf 데이터프레임도 len function 쓰면 행의 개수를 반환 +) dataframe도 iterator를 기본적으로 제공
    print()

    for row in pdf_df.itertuples(index=False): # index를 무시하고 tuple형태로 가져오기 <-> iterrows로 받으면 Series로 가져옴
        #print(row) # file_name, page_number, page_text, character_count - 설정한 형식으로 가져옴
        print('-'*70)
        print(f'{row.page_number}페이지')
        print(f'추출 문자 수 : {row.character_count}')
        print('-'*70)
        print(row.page_text)
        print(end='\n\n')

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True) #parents=True : 상위 폴더가 없다면 줄줄이 다 만들어라 exist_ok True = 있으면 안 만들고 없으면 만들기

    pdf_df.to_csv(OUTPUT_PATH,
                  index=False,
                  encoding='utf-8-sig',)
    print('='*80)
    print(f'CSV 저장 완료 : {OUTPUT_PATH}') #저장되면 출력




if __name__ == '__main__':
    main() #이 파일에서 main이 실행됐는지 - 그 경우에만 실행
