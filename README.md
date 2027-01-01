# Database

데이터베이스 수업에서 배운 질의 처리를 Python으로 구현한 저장소입니다.

| 프로젝트 | 내용 | 핵심 개념 | 시기 |
|:---|:---|:---|:---|
| [Top-1 Query](./top1-query) | uid 10,000개 중 점수 합이 가장 큰 uid를 찾는 프로그램 | score function, full scan | 2026년 9월 |

## 실행 방법

Python 3만 필요하고, 따로 설치할 라이브러리는 없습니다.

```bash
git clone https://github.com/yukinokawa/database.git
cd database/top1-query
python3 DO_NOT_MODIFY_get_top1.py   # 정답과 일치하면 출력 없이 종료
```

## 폴더 구조

```text
database/
└── top1-query/
    ├── my_top1.py                  # 직접 구현한 점수 계산과 top-1 탐색
    ├── DO_NOT_MODIFY_get_top1.py   # 수업에서 제공한 정답 확인 코드
    └── uid_values.txt              # 수업에서 제공한 데이터
```
