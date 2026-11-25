# 지구과학 데이터 사이언스 2 | I-03. AI 코딩 도우미로 데이터 분석하기
# 책에 실린 코드만 모았습니다. 설명은 책을 참고하세요.

# %% code Ⅰ-13.
import numpy as np
import pandas as pd

rng = np.random.default_rng(0)                       # 같은 난수가 나오도록 씨앗 고정
days = pd.date_range("2025-01-01", "2025-12-31", freq="D")
doy = days.dayofyear.to_numpy()

season = -np.cos(2 * np.pi * (doy - 15) / 365)       # 1월 중순 -1, 7월 중순 +1
tmean = 12.5 + 14.5 * season                         # 일평균기온의 계절 변화(°C)
# 일교차(반년 주기: 4·10월 최대, 1·7월 최소)
drange = 8.5 + 1.5 * np.cos(4 * np.pi * (doy - 105) / 365)

df = pd.DataFrame({
    "tmax": tmean + drange / 2 + rng.normal(0, 2.0, len(days)),
    "tmin": tmean - drange / 2 + rng.normal(0, 2.0, len(days)),
}, index=days)
df.head()

# %% code Ⅰ-14.
import matplotlib.pyplot as plt

ai = df.copy()
ai["month"] = ai.index.month.astype(str) + "월"  # 1월, 2월, … 을 글자로 만든다
ai["range"] = ai["tmax"] - ai["tmin"]
monthly = ai.groupby("month")[["tmax", "tmin", "range"]].mean()

fig, ax = plt.subplots(figsize=(8.5, 4))
monthly.plot(ax=ax, marker="o")
ax.set_xlabel("월")
ax.set_ylabel("기온 (°C)")
ax.set_title("AI가 처음 그린 그래프")
plt.show()
print(list(monthly.index))

# %% code Ⅰ-15.
expected = [f"{m}월" for m in range(1, 13)]
print("월 순서가 1월~12월인가? ", list(monthly.index) == expected)

july_direct = df.loc[df.index.month == 7, "tmax"].mean()     # 다른 방법으로 다시 계산
print("7월 평균 최고기온이 같은가?",
      np.isclose(july_direct, monthly.loc["7월", "tmax"]))

# %% code Ⅰ-16.
import os

fixed = (df.assign(range=df["tmax"] - df["tmin"])
         .groupby(df.index.month)[["tmax", "tmin", "range"]].mean())

fig, ax = plt.subplots(figsize=(8.5, 4))
ax.plot(fixed.index, fixed["tmax"], marker="o", label="평균 최고기온")
ax.plot(fixed.index, fixed["tmin"], marker="o", label="평균 최저기온")
ax.plot(fixed.index, fixed["range"], marker="s", label="평균 일교차")
ax.set_xticks(range(1, 13))
ax.set_xticklabels([f"{m}월" for m in range(1, 13)])
ax.set_ylabel("기온 (°C)")
ax.set_title("고친 그래프 — 월별 기온과 일교차")
ax.grid(True, alpha=0.4)
ax.legend()
du.save_figure(fig, os.path.join(str(proj_dir), f"{proj_dir.name}_01"))
plt.show()

print("월 순서가 1~12인가?", list(fixed.index) == list(range(1, 13)))

# %% code Ⅰ-17.
def f_to_c_ai(f):                # AI가 처음 쓴 함수(괄호가 빠짐)
    return f - 32 * 5 / 9

def f_to_c(f):                   # 고친 함수
    return (f - 32) * 5 / 9

# 답을 이미 아는 값: 어는점, 끓는점, 두 눈금이 같아지는 점
known = {32: 0.0, 212: 100.0, -40: -40.0}
for func in [f_to_c_ai, f_to_c]:
    ok = all(np.isclose(func(f), c) for f, c in known.items())
    got = [round(float(func(f)), 1) for f in known]
    print(f"{func.__name__:10} {'통과' if ok else '실패'}  {got}")

# 배열에도 같은 식이 적용되는지, 거꾸로 바꾸면 원래 값인지 확인
f_arr = np.array([14.0, 50.0, 86.0])
c_arr = f_to_c(f_arr)
print("배열 변환:", c_arr)
print("왕복 확인:", np.allclose(c_arr * 9 / 5 + 32, f_arr))
