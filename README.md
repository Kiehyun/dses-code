# 지구과학 데이터 사이언스 — 예제 코드

「지구과학 데이터 사이언스」 1·2권에 실린 코드만 모은 저장소입니다. 장 표지의 QR 코드가 https://kiehyun.github.io/dses-code/ 의 장별 쪽을 엽니다.

- `1/`, `2/` — 권별 · 장별(`NN-NN/`) 폴더: `code.py`, `code.ipynb`(Colab에서 열기)
- 설명과 실행 결과는 책에 있습니다.

코드: MIT License. 책 본문(설명·그림)의 저작권은 지은이와 출판사에 있습니다.

## 공통 함수 `dses_utils.py`

책의 실습 노트북이 함께 쓰는 공통 함수입니다(2026-12-15 `Kiehyun/dses_utils` 저장소에서 합침 — **이 저장소가 원본**).

```python
import urllib.request, os
URL = "https://raw.githubusercontent.com/Kiehyun/dses-code/main/dses_utils.py"
if not os.path.exists("dses_utils.py"):
    urllib.request.urlretrieve(URL, "dses_utils.py")
import dses_utils as du
```

책에 실린 옛 주소 `github.com/Kiehyun/dses_utils` 와 그 내려받기 주소도 계속 작동합니다(같은 파일을 둡니다).
