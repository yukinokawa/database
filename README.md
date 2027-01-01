# Database

데이터베이스

| 프로젝트 | 내용 | 핵심 개념 | 시기 |
|:---|:---|:---|:---|
| [Top-1 Query](./top1-query) | uid 10,000개 중 점수 합이 가장 큰 uid를 찾는 프로그램 | score function, full scan | 2026년 9월 |
| [Top-k Query](./topk-query) | 정렬된 리스트를 일부만 읽어 점수 합이 큰 uid k개를 찾는 프로그램 | Fagin, TA, NRA, early termination | 2026년 10월 |

## 실행 방법

Python 3만 필요하고, 따로 설치할 라이브러리는 없습니다.

```bash
git clone https://github.com/yukinokawa/database.git
cd database

# Top-1 Query: 정답과 일치하면 출력 없이 종료
cd top1-query
python3 DO_NOT_MODIFY_get_top1.py

# Top-k Query: 알고리즘별 access 수 출력
cd ../topk-query
python3 DO_NOT_SUBMIT_THIS_FILE_IF_YOU_SUBMIT_THIS_YOU_WILL_GET_ZERO.py
```

## 폴더 구조

```text
database/
├── top1-query/
│   ├── my_top1.py                  # 직접 구현한 점수 계산과 top-1 탐색
│   ├── DO_NOT_MODIFY_get_top1.py   # 수업에서 제공한 정답 확인 코드
│   └── uid_values.txt              # 수업에서 제공한 데이터
└── topk-query/
    ├── topk.py                     # Fagin, TA, NRA 구현
    ├── images/                     # 결과 그래프
    ├── DO_NOT_SUBMIT_..._ZERO.py   # 수업에서 제공한 실행 코드
    ├── sorted_score_0~9.txt        # 수업에서 제공한 차원별 정렬 데이터
    └── score.txt                   # 수업에서 제공한 전체 데이터
```
