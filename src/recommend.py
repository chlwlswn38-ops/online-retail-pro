import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.decomposition import TruncatedSVD
import random
import os
import sys

# 프로젝트 루트 경로 설정 (상대 경로 기준)
PROJECT_ROOT = "online-retail"
DATA_PATH = os.path.join(PROJECT_ROOT, "data", "online_retail.parquet")
OUTPUT_REPORT_PATH = os.path.join(PROJECT_ROOT, "docs", "recommendation_report.md")

def main():
    print("데이터를 로드하는 중...")
    if not os.path.exists(DATA_PATH):
        print(f"Error: {DATA_PATH} 파일을 찾을 수 없습니다.")
        return

    df = pd.read_parquet(DATA_PATH)

    # 1. 전처리
    print("데이터 전처리 중...")
    df = df.dropna(subset=['CustomerID'])
    df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]
    df['CustomerID'] = df['CustomerID'].astype(int)

    # 상품 코드 - 설명 매핑
    item_map = df[['StockCode', 'Description']].drop_duplicates('StockCode').set_index('StockCode')['Description'].to_dict()

    # 2. 사용자-아이템 매트릭스 생성
    print("사용자-아이템 매트릭스 생성 중...")
    user_item_matrix = df.groupby(['CustomerID', 'StockCode'])['Quantity'].sum().unstack().fillna(0)

    # 3. 모델링 1: 아이템 기반 협업 필터링 (Item-based CF)
    print("기존 CF: 아이템 유사도 계산 중...")
    item_user_matrix = user_item_matrix.T
    item_similarity = cosine_similarity(item_user_matrix)
    item_similarity_df = pd.DataFrame(item_similarity, index=item_user_matrix.index, columns=item_user_matrix.index)

    # 4. 모델링 2: 행렬 분해 (Matrix Factorization)
    print("새로운 MF: TruncatedSVD 계산 중...")
    # 잠재 요인 50개 사용
    svd = TruncatedSVD(n_components=50, random_state=42)
    user_item_matrix_reduced = svd.fit_transform(user_item_matrix)
    # 복원된 행렬 (예상 성향)
    user_item_preds = np.dot(user_item_matrix_reduced, svd.components_)
    user_item_preds_df = pd.DataFrame(user_item_preds, index=user_item_matrix.index, columns=user_item_matrix.columns)

    # 5. 추천 함수 정의
    def get_cf_recommendations(user_id, num_recs=10):
        # 해당 유저의 구매 이력
        user_history = user_item_matrix.loc[user_id]
        purchased_items = user_history[user_history > 0].index.tolist()
        sim_scores = pd.Series(dtype=float)
        for item in purchased_items:
            if item in item_similarity_df.columns:
                scores = item_similarity_df[item]
                sim_scores = sim_scores.add(scores, fill_value=0)
        sim_scores = sim_scores.drop(purchased_items, errors='ignore')
        return sim_scores.sort_values(ascending=False).head(num_recs)

    def get_mf_recommendations(user_id, num_recs=10):
        # 해당 유저의 구매 이력
        user_history = user_item_matrix.loc[user_id]
        purchased_items = user_history[user_history > 0].index.tolist()
        # 예측 점수 (SVD 복원 결과)
        user_preds = user_item_preds_df.loc[user_id]
        # 이미 구매한 상품 제외
        user_preds = user_preds.drop(purchased_items, errors='ignore')
        return user_preds.sort_values(ascending=False).head(num_recs)

    # 6. 동일 유저 5명에 대해 결과 생성
    print("추천 결과 생성 및 비교 중...")
    random.seed(42)
    available_users = list(user_item_matrix.index)
    selected_users = random.sample(available_users, 5)

    report_content = "# 온라인 리테일 개인화 추천 및 기법 비교 리포트\n\n"
    report_content += "본 리포트는 **아이템 기반 협업 필터링 (Item-based CF)**과 **행렬 분해 (Matrix Factorization)** 두 가지 기법을 사용하여 추천 결과를 비교 분석합니다.\n\n"

    for user_id in selected_users:
        report_content += f"## 👤 고객 ID: {user_id}\n\n"
        
        # 상위 구매 상품 3개
        top_purchased = user_item_matrix.loc[user_id].sort_values(ascending=False).head(3)
        report_content += "### ✅ 최근 주요 구매 상품 (상위 3개)\n"
        report_content += "| 상품 코드 | 상품명 | 누적 구매 수량 |\n"
        report_content += "| :--- | :--- | :--- |\n"
        for code, qty in top_purchased.items():
            report_content += f"| {code} | {item_map.get(code, 'N/A')} | {int(qty)} |\n"
        report_content += "\n"

        # 1. 아이템 기반 CF 결과
        recs_cf = get_cf_recommendations(user_id)
        report_content += "### 🚀 방식 1. 아이템 기반 협업 필터링(CF) 추천 (TOP 10)\n"
        report_content += "| 순위 | 상품 코드 | 상품명 | 추천 유사도 점수 |\n"
        report_content += "| :--- | :--- | :--- | :--- |\n"
        for i, (code, score) in enumerate(recs_cf.items(), 1):
            report_content += f"| {i} | {code} | {item_map.get(code, 'N/A')} | {score:.4f} |\n"
        report_content += "\n"

        # 2. 행렬 분해(MF) 결과
        recs_mf = get_mf_recommendations(user_id)
        report_content += "### 💎 방식 2. 행렬 분해(Matrix Factorization) 추천 (TOP 10)\n"
        report_content += "| 순위 | 상품 코드 | 상품명 | 예측 점수 |\n"
        report_content += "| :--- | :--- | :--- | :--- |\n"
        for i, (code, score) in enumerate(recs_mf.items(), 1):
            report_content += f"| {i} | {code} | {item_map.get(code, 'N/A')} | {score:.4f} |\n"
        
        report_content += "\n---\n\n"

    # 7. 비교 및 분석 섹션
    report_content += "## 📈 추천 기법 비교 및 분석\n\n"
    report_content += "| 비교 항목 | 아이템 기반 협업 필터링 (Item-based CF) | 행렬 분해 (Matrix Factorization) |\n"
    report_content += "| :--- | :--- | :--- |\n"
    report_content += "| **주요 원리** | 상품 간의 유사도(코사인 유사도 등)를 직접 계산 | 사용자-아이템 행렬의 잠재 요인(Latent Factors)을 추출 |\n"
    report_content += "| **추천 특징** | 유저가 구매했던 상품과 직접적으로 닮은 상품을 추천 | 데이터의 숨겨진 패턴(잠재 성향)을 파악하여 의외의 상품 추천 가능 |\n"
    report_content += "| **해석 가능성** | 'A를 샀으니 이와 유사한 B를 추천' 방식이라 설명이 쉬움 | 차원이 축소된 잠재 공간에서의 연산으로 직관적인 설명이 어려움 |\n"
    report_content += "| **데이터 희소성** | 희소한 데이터에서 유사도 계산 시 노이즈에 취약할 수 있음 | 차원 축소를 통해 누락된 정보(Missing Values)의 예측 능력이 뛰어남 |\n"
    report_content += "| **성능(결과)** | 기존 구매 품목군 내에서의 정확한 추천 위주 | 카테고리를 넘나드는 다양한 추천 및 새로운 트랜드 발견에 유리 |\n\n"
    report_content += "### 💡 종합 결론\n"
    report_content += "아이템 기반 협업 필터링은 고객이 과거에 선호했던 특정 상품군의 연장선상에서 **안정적인 추천**을 제공하는 반면, 행렬 분해 기법은 고객의 전체적인 구매 패턴에 내재된 **잠재적 취향**을 반영하여 보다 **다양하고 창의적인 추천**을 보여줍니다. 실무에서는 두 방식의 장점을 합치거나 서비스 상황(데이터 양, 실시간성 등)에 맞춰 하이브리드 방식으로 사용하는 경우가 많습니다.\n"

    # 8. 저장
    with open(OUTPUT_REPORT_PATH, "w", encoding="utf-8") as f:
        f.write(report_content)
    
    print(f"리포트 생성이 완료되었습니다: {OUTPUT_REPORT_PATH}")

if __name__ == "__main__":
    main()
