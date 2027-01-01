# Database

데이터베이스 수업 과제, 점수 합이 큰 데이터를 찾는 top-k query를 Python으로 구현

| 프로젝트 | 내용 | 핵심 개념 | 시기 |
|:---|:---|:---|:---|
| [Top-k Query](./topk-query) | 정렬된 리스트를 일부만 읽어 점수 합이 큰 uid k개를 찾는 프로그램 | Fagin, TA, NRA, early termination | 2026년 10월 |
| [Top-1 Query](./top1-query) | uid 10,000개 중 점수 합이 가장 큰 uid를 찾는 프로그램 | score function, full scan | 2026년 9월 |

## 프로젝트 소개

### Top-k Query

점수가 높은 uid 몇 개만 필요할 때도 단순한 방법은 모든 값을 읽습니다. 값이 차원별로 정렬되어 있다는 점을 이용해, 나머지 uid가 순위를 바꿀 수 없는 시점에 멈추는 알고리즘 세 가지를 구현했습니다.

- **Fagin**은 uid k개가 모든 리스트에서 나올 때까지 읽은 뒤 빠진 값을 채웁니다.
- **TA**는 k번째 점수가 아직 나오지 않은 uid의 점수 상한 이상이면 멈춥니다.
- **NRA**는 값을 하나씩 지정해 읽는 random access 없이 점수의 하한과 상한만으로 판단합니다.

![차원별로 Fagin, TA, NRA가 읽은 값의 비율. 2차원에서는 4% 이하, 5차원에서는 TA 49.5%, NRA 52.3%, Fagin 71.1%](./topk-query/images/access_ratio.png)

uid 10,000개에서 top-5를 찾을 때 TA는 2차원에서 전체 값의 2.9%만 읽었지만, 5차원에서는 49.5%를 읽었습니다. 모든 조건에서 결과는 전체를 읽는 Naive와 순서까지 같았습니다.

차원이 늘면 효과가 줄어드는 이유와 TA, NRA의 선택 기준은 [Top-k Query README](./topk-query/README.md)에 있습니다.

### Top-1 Query

Top-k Query에 앞서 진행한 Warm-up 과제입니다. 전체를 정렬하지 않고 uid마다 점수를 구하며 최고 점수만 갱신합니다. 데이터가 정렬되어 있지 않아 값 100,000개를 모두 읽습니다.

구현과 정렬 방식과의 비교는 [Top-1 Query README](./top1-query/README.md)에 있습니다.

## 실행 방법

Python 3만 필요하고, 따로 설치할 라이브러리는 없습니다.

```bash
git clone https://github.com/yukinokawa/database.git
cd database

# Top-k Query: 알고리즘별로 읽은 값의 개수 출력
cd topk-query
python3 DO_NOT_SUBMIT_THIS_FILE_IF_YOU_SUBMIT_THIS_YOU_WILL_GET_ZERO.py

# Top-1 Query: 정답과 일치하면 출력 없이 종료
cd ../top1-query
python3 DO_NOT_MODIFY_get_top1.py
```

## 폴더 구조

파일 이름이 `DO_NOT`으로 시작하는 실행 코드와 데이터(`.txt`)는 수업에서 제공받았습니다.

```text
database/
├── topk-query/
│   ├── topk.py                     # Fagin, TA, NRA 구현
│   ├── DO_NOT_SUBMIT_..._ZERO.py   # 실행 코드, Naive와 결과 비교
│   ├── sorted_score_0~9.txt        # 차원별로 정렬된 데이터
│   ├── score.txt                   # 정렬하기 전 전체 데이터
│   └── images/                     # 결과 그래프
└── top1-query/
    ├── my_top1.py                  # 점수 계산과 top-1 탐색 구현
    ├── DO_NOT_MODIFY_get_top1.py   # 정답 확인 코드
    └── uid_values.txt              # uid별 값
```
