import pandas as pd


def 정제(df):
    # 원본 df를 직접 수정하지 않고 복사본을 생성
    result = df.copy()
    print("시작:", len(result))

    # 1) 점수가 비어 있는 행 삭제
    result = result.dropna(subset=["점수"])
    print("점수 빈칸 제거:", len(result))

    # 2) 모든 열이 완전히 같은 행은 하나만 남김
    result = result.drop_duplicates()
    print("완전 중복 제거:", len(result))

    # 3) 반과 과목의 앞뒤 공백 제거
    result["반"] = result["반"].str.strip()
    result["과목"] = result["과목"].str.strip()
    print("앞뒤 공백 제거:", len(result))

    # 4) 점수가 0~100 밖인 행 삭제
    result = result[(result["점수"] >= 0) & (result["점수"] <= 100)]
    print("범위 밖 점수 제거:", len(result))

    return result


def 반별평균(df):
    # '반'으로 묶어 평균을 계산하고 소수 둘째 자리까지 반올림해 딕셔너리로 반환
    return df.groupby("반")["점수"].mean().round(2).to_dict()


def 반별통계(df):
    # '반'으로 묶어 개수, 평균, 중앙값, 최댓값을 한 표로 정리
    return df.groupby("반")["점수"].agg(
        개수="count",
        평균=lambda s: round(s.mean(), 2),
        중앙값=lambda s: round(s.median(), 2),
        최댓값="max",
    )


if __name__ == "__main__":
    raw_df = pd.read_csv("scores_2026.csv")
    clean_df = 정제(raw_df)

    # B. 필터링
    math_df = clean_df[clean_df["과목"] == "수학"]
    print("\n[필터링] 수학 행 수:", len(math_df))

    top_class1 = clean_df[(clean_df["반"] == "1반") & (clean_df["점수"] >= 90)]
    print("[필터링] 1반 90점 이상 행 수:", len(top_class1))

    # C. 그룹화
    print("\n[그룹화] 반별 평균:")
    print(clean_df.groupby("반")["점수"].mean().round(2))

    print("\n[그룹화] 과목 및 반별 평균:")
    print(clean_df.groupby(["과목", "반"])["점수"].mean().round(2))

    # D. 통계
    print("\n[통계] 반별 요약 통계:")
    print(반별통계(clean_df))
