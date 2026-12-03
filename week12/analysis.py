import pandas as pd


def 정제(df):
    print("시작:", len(df))

    # 빈 칸 제거
    df = df.dropna(subset=["점수"])
    print("빈 칸 제거:", len(df))

    # 중복 제거
    df = df.drop_duplicates().copy()
    print("중복 제거:", len(df))

    # 공백 제거
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()

    # 범위 밖 점수 제거
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("범위 밖 제거:", len(df))

    return df

def 반별평균(df):
    return df.groupby("반")["점수"].mean()
if __name__ == "__main__":
    df = pd.read_csv("scores_2026.csv")
    df = 정제(df)

    print("반 종류:", sorted(df["반"].unique()))
    print("과목 종류:", sorted(df["과목"].unique()))
        # 수학 필터링
    수학 = df[df["과목"] == "수학"]
    print("\n수학 행 수:", len(수학))
        # 반별 평균
    print("\n[반별 평균]")
    print(df.groupby("반")["점수"].mean())

    # 과목별 반 평균
    print("\n[과목별 반 평균]")
    print(df.groupby(["과목", "반"])["점수"].mean())
        # 반별 통계
    print("\n[반별 통계]")
    print(df.groupby("반")["점수"]
          .agg(["count", "mean", "median", "max"])
          .round(2))
        # 합계 검증
    print("\n[합계 검증]")
    print(df.groupby("반")["점수"].sum().sum())
    print(df["점수"].sum())

    # 개수 검증
    print("\n[개수 검증]")
    print(df.groupby("반")["점수"].count().sum())
    print(len(df))

    # 스팟 체크
    print("\n[스팟 체크]")
    점수 = df[(df["반"] == "1반") &
              (df["과목"] == "수학")]["점수"]
    print(점수.tolist())
    print("평균:", 점수.mean())
        # 미니 데이터 검증
    print("\n[미니 데이터 검증]")
    미니 = 정제(pd.read_csv("mini.csv"))
    print(반별평균(미니))