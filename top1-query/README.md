# Top-1 Query

uid마다 값 10개를 더해 점수를 구하고, 점수가 가장 큰 uid를 찾는 Warm-up 과제입니다.

`my_top1.py`의 `get_score`와 `get_top1_uid`를 구현했습니다. 함수 틀과 주석, 데이터, 정답을 확인하는 코드는 수업에서 제공받았습니다.

## 파일 구성

| 파일 | 역할 | 구분 |
|:---|:---|:---|
| `my_top1.py` | 점수 계산과 top-1 탐색 | 제공된 틀에 직접 구현 |
| `DO_NOT_MODIFY_get_top1.py` | 데이터를 읽고 결과가 정답과 같은지 확인 | 제공 |
| `uid_values.txt` | uid 10,000개와 uid마다 값 10개 | 제공 |

## 구현

| 함수 | 동작 | 시간 복잡도 |
|:---|:---|:---|
| `get_score(list_values)` | 값을 모두 더해 점수 반환 | O(d) |
| `get_top1_uid(uid2values)` | 모든 uid의 점수를 비교해 가장 큰 uid 반환 | O(n × d) |

n은 uid 개수, d는 uid마다 가진 값의 개수입니다.

점수를 정렬하지 않고, 지금까지 나온 최고 점수와 그 uid만 저장하면서 한 번 훑습니다. 점수가 같으면 먼저 나온 uid를 유지합니다.

## 실행 방법

`top1-query` 폴더에서 실행합니다.

```bash
python3 DO_NOT_MODIFY_get_top1.py
```

`assert`로 정답을 확인하므로, 맞으면 아무것도 출력하지 않고 틀리면 `AssertionError`가 발생합니다.

찾은 uid와 점수를 보려면 다음 명령을 실행합니다.

```bash
python3 -c "
from DO_NOT_MODIFY_get_top1 import read_file
from my_top1 import get_score, get_top1_uid
data = read_file()
uid = get_top1_uid(data)
print(uid, round(get_score(data[uid]), 2))
"
```

```text
id_0973 839.32
```

## 제한 사항

최고 점수를 `0.0`에서 시작하므로 모든 점수가 0 이하이면 `None`을 반환합니다. 제공된 데이터의 값은 0 이상 100 이하라 이 과제의 결과에는 영향이 없습니다.
