import argparse
import json # 사용자 입력값 JSON 파일로 저장

# 전체 명령줄 인자 분석 객체
parser = argparse.ArgumentParser()

# 서브커맨드 구조 생성
subparsers = parser.add_subparsers(dest="command")

# 개별 서브커맨드 생성
add_parser = subparsers.add_parser("add") # 등록
list_parser = subparsers.add_parser("list") # 조회

# add 서브커맨드 옵션 등록
add_parser.add_argument("--date", required=True) # 날짜
add_parser.add_argument("--subject", required=True, type=str) # 과목
add_parser.add_argument("--time", required=True, type=int) # 공부 시간

# list 서브커맨드 옵션 등록
list_parser.add_argument("--list_study", required=True, type=str) # 과목 조회

# JSON 파일 내용 record로 불러오기
try:
    with open("study.json", "r", encoding="utf-8") as f:
        records = json.load(f)
except FileNotFoundError:
    records = []


def add(args):
    record = {
        "date" : args.date,
        "subject" : args.subject, 
        "time" : args.time
    }   
    records.append(record)
    # JSON 파일에 영구 저장
    with open("study.json", "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=4)


    print(f"{args.date}에 '{args.subject}' 과목을 {args.time}분 공부했습니다.")

# 총 공부시간 계산
total_time = {}
for record in records :
     subject = record["subject"]
     time = record["time"]
     if subject in total_time:
          total_time[subject] += time
     else :
          total_time[subject] = time

def list(args):
    print(f"{args.list_study}를 조회했습니다.")
    time = total_time.get(args.list_study, 0) # 없으면 0분
    print(f"{args.list_study}의 총 학습 시간은 {time}분 입니다.")


# 서브커맨드와 함수를 미리 연결
add_parser.set_defaults(func=add)
list_parser.set_defaults(func=list)

args = parser.parse_args() # 명령줄 인자를 분석하고, args 변수에 저장

if args.command :
        args.func(args)