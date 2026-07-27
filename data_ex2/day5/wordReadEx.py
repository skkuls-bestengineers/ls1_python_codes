from pathlib import Path
import pandas as pd
from docx import Document

# Git Github
BASE_DIR = Path(__file__).resolve().parent
DOCX_PATH = BASE_DIR / 'data' / 'global_customer_inquiry_review.docx'
OUTPUT_DIR = BASE_DIR / 'output'

PARAGRAPH_OUTPUT_PATH = OUTPUT_DIR / 'word_paragraphs.csv'
TABLE_OUTPUT_PATH = OUTPUT_DIR / 'word_tables.csv'

def read_paragraphs(document: Document) -> pd.DataFrame:
    '''
    word 문서의 일반 문단 -> pd.DataFrame 변환 / 표는 빠짐
    '''
    paragraphs_records = [] #빈 list 생성

    for paragraph_number, paragraph in enumerate(document.paragraphs, start=1): #하나씩 읽어줌
        paragraph_text = paragraph.text.strip() #문장을 가져올 때 strip을 한 번씩 해줘라

        if not paragraph_text:
            continue

        paragraphs_records.append(
            {
                'paragraph_number': paragraph_number,
                'style_name': paragraph.style.name, #어떤 형식인지 이름 (normal, heading ...)
                'paragraph_text': paragraph_text,
                'character_count': len(paragraph.text),
            }
        )

    return pd.DataFrame(paragraphs_records) #df 형식으로 반환

def read_tables(document: Document) -> pd.DataFrame:
    '''
    word 문서의 모든 표를 => pd.DataFrame 변환

    각 셀의 위치를 확인할 수 있도록 표 번호, 행 번호, 열 번호를 저장
    '''
    table_records = []
    for table_number, table in enumerate(document.tables, start=1): #document.tables - table만 다룰 수 있게
        for row_number, row in enumerate(table.rows, start=1): #표를 한 행으로 읽어오고
            for column_number, cell in enumerate(row.cells, start=1): #행의 셀을 하나하나 읽어와서 처리
                cell_text = cell.text.strip()
                table_records.append(
                    {
                        'table_number': table_number,
                        'row_number': row_number,
                        'column_number': column_number,
                        'cell_text': cell_text,
                    }
                )

    return pd.DataFrame(table_records) # 표 df 반환

def print_table_preview(table_df: pd.DataFrame)-> None:
    first_table = table_df[table_df['table_number']==1] #첫번째 table만 가져옴
    first_table_matrix = first_table.pivot(
        index='row_number',
        columns='column_number',
        values='cell_text',
    )

    print('\n[첫 번째 표 미리보기')
    print(first_table_matrix.to_string(index=False, header=False))

def main():
    if not DOCX_PATH.exists():
        raise FileNotFoundError(f'Word 파일을 찾을 수 없습니다: {DOCX_PATH}')

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    document = Document(DOCX_PATH)
    print(f'word file : {DOCX_PATH.name}') #print (document)하면 document 객체 위치 찍힘
    print(f'전체 일반 문단 수 : {len(document.paragraphs)}')
    print(f'전체 표 수 : {len(document.tables)}')

    paragraphs_df = read_paragraphs(document) #document를 읽을 수 있는 함수

    print('\n[문단 데이터 앞 부분')
    print(
        paragraphs_df[['paragraph_number', 'style_name', 'paragraph_text']].head(10).to_string(index=False)
    )

    table_df = read_tables(document) #테이블 읽어오는 함수
    print_table_preview(table_df)


    paragraphs_df.to_csv(
        PARAGRAPH_OUTPUT_PATH,
        index=False,
        encoding='utf-8-sig',
    )

    table_df.to_csv(
        TABLE_OUTPUT_PATH,
        index=False,
        encoding='utf-8-sig',
    )

if __name__ == '__main__':
    main()