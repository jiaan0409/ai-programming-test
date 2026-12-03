import pandas as pd


def 정제(df):
    cleaned = df.copy()

    cleaned = cleaned.dropna(subset=["점수"])
    print(f"결측 점수 제거 후: {len(cleaned)}행")

    cleaned = cleaned.drop_duplicates()
    print(f"중복 제거 후: {len(cleaned)}행")

    cleaned["반"] = cleaned["반"].str.strip()
    cleaned["과목"] = cleaned["과목"].str.strip()
    print(f"공백 제거 후: {len(cleaned)}행")

    cleaned["점수"] = pd.to_numeric(cleaned["점수"])
    cleaned = cleaned[cleaned["점수"].between(0, 100)]
    print(f"점수 범위 정리 후: {len(cleaned)}행")

    return cleaned


def 반별평균(df):
    return df.groupby("반")["점수"].mean()
