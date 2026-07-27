from pathlib import Path
import shutil
import tempfile

import pandas as pd
import pythoncom
import win32com.client as win32 #프로그램한테 던져줘서 결과값 읽어오기 용도

# 한글 없으면 html 형식으로 바꿔서 막 사용해야...
# 한글 있을 때 - 코드
BASE_DIR = Path(__file__).resolve().parent #resolve() - python 상대 경로 -> 절대 경로 등 경로 요소 정리 메서드
INPUT_PATH = BASE_DIR / 'data' / 'public_sample.hwpx'
OUTPUT_DIR = BASE_DIR / 'output'
OUTPUT_CSV_PATH = OUTPUT_DIR / 'hwp_paragraphs.csv'

def detect_file_format(file_path: Path) -> str:
    if not file_path.exists():
        raise FileNotFoundError(f'File not found: {file_path}')

    if file_path.stat().st_size == 0: #파일 크기가 0
        raise ValueError('파일 크기가 0바이트입니다.')

    signature = file_path.read_bytes()[:8] #앞에서 8바이트에 해당하는 데이터

    #hwp 파일 확인
    if signature.startswith(b'PK'):
        return "HWPX"

    hwp_signature = bytes.fromhex("D0 CF 11 E0 A1 B1 1A E1")

    if signature == hwp_signature:
        return "HWP"

    return "UNKNOWN"

def extract_hwp_text(file_path: Path) -> list[str]:
    '''
    Windows에서 설치된 한글 프로그램의 COM 자동화 기능을 이용해
    HWP 문서 텍스트를 추출한다.
    '''

    pythoncom.CoInitialize() #초기화

    hwp = None
    temporary_directory = None

    try:
        temporary_directory = tempfile.TemporaryDirectory() #디렉토리 임시로 만드는 형식
        temporary_hwp_path = Path(temporary_directory.name) / "public_sample.hwp" #원래 확장자 hwpx였지만 hwp로 가상화해서 사용하기 위함

        shutil.copy2(file_path, temporary_hwp_path)

        hwp = win32.gencache.EnsureDispatch("HWPFrame.HWPObject") #cache를 만들고 한글창을 객체로 가져옴

        hwp.XHwpWindows.Item(0).Visible = True
        try:
            hwp.RegisterModule (
                "FilePathCheckDLL",
                "FilePathCheckerModule"
            )
        except Exception:
            pass

        open_result = hwp.Open(str(temporary_hwp_path)) #hwp 파일 읽어오기

        if not open_result:
            raise RuntimeError('한글 프로그램에서 문서를 열지 못했습니다.')

        #0x00 -> 일반적인 텍스트 검색
        #0x0077 -> 본문과 여러 컨트롤 내부 텍스트 포함
        hwp.InitScan(
            0x000F, #일반적인 텍스트 + 표에 있는 데이터까지 포함
            0x0077,
            0, #시작을 어디서부터 할지
            0,
            -1,
            -1 # 71-74 모든 걸 가져오겠다
        )

        text_chunks = []

        while True:
            state, text = hwp.GetText()

            # state 값 0: 텍스트 정보 없음 / 1: 문서 끝 /
            if state <= 1:
                break #문서가 끝남 의미
            if text:
                text_chunks.append(text)

        hwp.ReleaseScan()

        full_text = "".join(text_chunks)

        full_text = full_text.replace('\r\n', '\n').replace('\r', '\n') #탭,newline or 탭에 해당하는 건 모두 newline으로 대체

        paragraphs = []

        for line in full_text.split('\n'):
            cleaned_line = line.strip()

            if cleaned_line:
                paragraphs.append(cleaned_line)

        return paragraphs


    finally:  #목적
        if hwp is not None:
           try:
                hwp.Clear(1) #문서 파일이 열려있으면 닫아주기
           except Exception:
               pass

           try:
               hwp.Quit()
           except Exception:
                pass

        if temporary_hwp_path is not None:
            temporary_directory.cleanup()

        pythoncom.CoUninitialize()

def create_paragraph_dataframe(paragraphs: list[str]) -> pd.DataFrame:

    records = []

    for paragraph_number, paragraph_text in enumerate(paragraphs, start=1):
        records.append(
            {
                'paragraph_number': paragraph_number,
                'paragraph_text': paragraph_text,
                'character_count': len(paragraph_text),
            }
        )
    return pd.DataFrame(records)


def main():
    try:
        actual_format = detect_file_format(INPUT_PATH)

        print(f'파일 확장자: {INPUT_PATH.suffix}')
        print(f'실제 파일 형식: {actual_format}')

        paragraphs = extract_hwp_text(INPUT_PATH)

    except FileNotFoundError as error:
        print('[file error]')
        print(error)

    if not paragraphs:
        print('추출된 텍스트가 없습니다.')
        return

    print(paragraphs)

    paragraph_df = create_paragraph_dataframe(paragraphs)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    paragraph_df.to_csv(OUTPUT_CSV_PATH, index=False, encoding='utf-8-sig')

if __name__ == '__main__':
    main()