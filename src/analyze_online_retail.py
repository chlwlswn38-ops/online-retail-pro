import pandas as pd
import matplotlib.pyplot as plt
import koreanize_matplotlib
from sklearn.feature_extraction.text import TfidfVectorizer
import os

# 디렉토리 설정
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGE_DIR = os.path.join(BASE_DIR, 'images')
DOC_DIR = os.path.join(BASE_DIR, 'docs')
DATA_PATH = os.path.join(BASE_DIR, 'data', 'online_retail.parquet')

# 폴더 생성
os.makedirs(IMAGE_DIR, exist_ok=True)
os.makedirs(DOC_DIR, exist_ok=True)

# 1. 데이터 로드 및 기본 탐색
df = pd.read_parquet(DATA_PATH)

# 리포트 생성을 위한 로그 리스트
logs = []

def log_print(text):
    print(text)
    logs.append(text)

log_print("# 온라인 리테일 데이터 EDA 리포트")
log_print("\n## 1. 데이터 기본 탐색")
log_print("\n### 상위 5개 행")
log_print(df.head().to_markdown())
log_print("\n### 하위 5개 행")
log_print(df.tail().to_markdown())

log_print("\n### 데이터 정보")
import io
buffer = io.StringIO()
df.info(buf=buffer)
log_print(f"```\n{buffer.getvalue()}\n```")

log_print(f"\n- 전체 행 수: {df.shape[0]}")
log_print(f"- 전체 열 수: {df.shape[1]}")
log_print(f"- 중복 데이터 수: {df.duplicated().sum()}")

# 2. 기술 통계 분석
log_print("\n## 2. 기술 통계 분석")
log_print("\n### 수치형 변수")
log_print(df.describe().to_markdown())
log_print("\n### 범주형 변수")
log_print(df.describe(include=['category']).to_markdown())

# 수치형 변수 히스토그램 (bins 1, 10, 50 실험)
log_print("\n## 3. 히스토그램 bins 설정 실험")
bins_list = [1, 10, 50]
for b in bins_list:
    plt.figure(figsize=(15, 10))
    df.hist(bins=b, grid=False, layout=(2, 2), figsize=(15, 10))
    path = os.path.join(IMAGE_DIR, f'hist_bins_{b}.png')
    plt.suptitle(f'수치형 변수 히스토그램 (bins={b})', fontsize=16)
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig(path)
    plt.close()
    
    log_print(f"\n### 히스토그램 (bins={b})")
    log_print(f"![히스토그램 bins={b}](../images/hist_bins_{b}.png)")
    log_print(f"\n**해석**: bins 값을 {b}로 설정했을 때의 데이터 분포입니다.")

# 데이터 전처리: TotalPrice 추가, 날짜 변환
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
df['YearMonth'] = df['InvoiceDate'].dt.to_period('M')

# 3. 변수별 상세 분석 및 시각화 (10개 이상의 그래프)
plt.rcParams['figure.figsize'] = (12, 6)

def save_and_log_plot(filename, title, description, table_df=None):
    path = os.path.join(IMAGE_DIR, filename)
    plt.title(title)
    plt.tight_layout()
    plt.savefig(path)
    plt.close()
    
    log_print(f"\n### {title}")
    log_print(f"![{title}](../images/{filename})")
    if table_df is not None:
        log_print("\n#### 데이터 요약 표")
        log_print(table_df.to_markdown())
    log_print(f"\n**해석**: {description}")

# 1. 국가별 주문 빈도 (상위 30개)
country_counts = df['Country'].value_counts().head(30)
country_counts.plot(kind='bar')
save_and_log_plot('01_country_dist.png', '국가별 주문 빈도 (상위 30개)', 
                  '대부분의 주문이 영국(United Kingdom)에서 발생하고 있으며, 이는 리테일러의 주요 시장이 영국임을 시사합니다. 상위 30개 국가 외에는 주문 빈도가 급격히 낮아지는 경향을 보입니다.',
                  country_counts.reset_index())

# 2. 월별 매출 추이
monthly_revenue = df.groupby('YearMonth')['TotalPrice'].sum()
monthly_revenue.plot(kind='line', marker='o')
save_and_log_plot('02_monthly_revenue.png', '월별 매출 추이', 
                  '2011년 연말(10월, 11월)에 매출이 급격히 상승하는 계절성을 보입니다. 이는 크리스마스 등 연말 시즌 쇼핑 수요가 반영된 것으로 보입니다. 12월 데이터는 수집 중단 등으로 인해 낮게 나타났을 가능성이 있습니다.',
                  monthly_revenue.reset_index())

# 3. 상품별 판매 수량 (상위 30개)
top_products = df.groupby('Description', observed=True)['Quantity'].sum().sort_values(ascending=False).head(30)
top_products.plot(kind='bar')
save_and_log_plot('03_top_products.png', '상품별 판매 수량 상위 30개', 
                  '특정 인기 상품들의 판매량이 압도적으로 높게 나타납니다. "WORLD WAR 2 GLIDERS ASSTD DESIGNS"와 같은 저가형 대량 판매 품목이 상위권을 차지하고 있습니다.',
                  top_products.reset_index())

# 4. 수량(Quantity) 분포 (이상치 제외)
q_limit = df['Quantity'].quantile(0.99)
df[df['Quantity'] < q_limit]['Quantity'].plot(kind='hist', bins=50)
save_and_log_plot('04_quantity_dist.png', '주문 수량 분포 (99분위 이하)', 
                  '대부분의 주문 수량은 10개 미만의 소량 주문입니다. B2C 고객의 특징이 잘 드러나며, 일부 대량 주문은 B2B 성격의 거래로 판단됩니다.',
                  df['Quantity'].describe().to_frame())

# 5. 단위 가격(UnitPrice) 분포 (이상치 제외)
p_limit = df['UnitPrice'].quantile(0.95)
df[df['UnitPrice'] < p_limit]['UnitPrice'].plot(kind='hist', bins=50)
save_and_log_plot('05_unitprice_dist.png', '단위 가격 분포 (95분위 이하)', 
                  '상품의 단위 가격은 대부분 5달러 미만의 저가형 상품들로 구성되어 있습니다. 저렴한 선물용품이나 소품류가 주력 상품임을 알 수 있습니다.',
                  df['UnitPrice'].describe().to_frame())

# 6. 요일별 주문 빈도
df['DayOfWeek'] = df['InvoiceDate'].dt.day_name()
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
day_counts = df['DayOfWeek'].value_counts().reindex(day_order)
day_counts.plot(kind='bar')
save_and_log_plot('06_day_dist.png', '요일별 주문 빈도', 
                  '목요일에 주문이 가장 많고, 토요일에는 주문 데이터가 거의 존재하지 않는 독특한 패턴을 보입니다. 이는 해당 쇼핑몰의 운영 정책이나 데이터 수집 방식의 차이일 수 있습니다.',
                  day_counts.reset_index())

# 7. 시간대별 주문 빈도
df['Hour'] = df['InvoiceDate'].dt.hour
hour_counts = df['Hour'].value_counts().sort_index()
hour_counts.plot(kind='line', marker='s')
save_and_log_plot('07_hour_dist.png', '시간대별 주문 빈도', 
                  '오전 10시부터 오후 3시 사이에 주문이 가장 집중되는 낮 시간대 활동성이 두드러집니다. 퇴근 시간 이후에는 주문량이 급격히 감소하는 양상을 보입니다.',
                  hour_counts.reset_index())

# 8. 국가별 평균 주문 금액 (상위 30개 빈도 국가 중)
top_countries = country_counts.index
country_avg_price = df[df['Country'].isin(top_countries)].groupby('Country', observed=True)['TotalPrice'].mean().sort_values(ascending=False).head(30)
country_avg_price.plot(kind='bar')
save_and_log_plot('08_country_avg_revenue.png', '국가별 평균 주문 금액 (상위 30개 국가)', 
                  '네덜란드(Netherlands)와 호주(Australia) 등 일부 국가의 평균 주문 금액이 매우 높게 나타납니다. 이는 해당 국가들이 주로 도매(Wholesale) 성격의 대량 주문을 진행하기 때문으로 보입니다.',
                  country_avg_price.reset_index())

# 9. 매출 비중 상위 10개 국가
country_total_revenue = df.groupby('Country', observed=True)['TotalPrice'].sum().sort_values(ascending=False).head(10)
country_total_revenue.plot(kind='pie', autopct='%1.1f%%')
save_and_log_plot('09_revenue_pie.png', '매출 비중 상위 10개 국가', 
                  '영국이 전체 매출의 약 80% 이상을 차지하며 절대적인 비중을 보여줍니다. 다른 국가들의 비중은 상대적으로 미미하며, 해외 시장 확장의 잠재력이 큼을 시사합니다.',
                  country_total_revenue.reset_index())

# 10. 수량 vs 단위 가격 상관관계 (샘플링)
sample_df = df.sample(1000)
plt.scatter(sample_df['Quantity'], sample_df['UnitPrice'], alpha=0.5)
plt.xlabel('Quantity')
plt.ylabel('UnitPrice')
save_and_log_plot('10_qty_price_scatter.png', '수량 vs 단위 가격 상관관계', 
                  '수량과 단위 가격 사이에는 뚜렷한 음의 상관관계나 양의 상관관계가 보이지 않습니다. 다만 가격이 낮은 상품일수록 대량 주문이 발생하는 경향은 일부 관찰됩니다.',
                  df[['Quantity', 'UnitPrice']].corr())

# 4. 텍스트 분석 (TF-IDF)
log_print("\n## 4. 텍스트 분석 (Description)")
# 결측치 제거
desc_df = df['Description'].dropna().astype(str).unique()
vectorizer = TfidfVectorizer(max_features=30, stop_words='english')
tfidf_matrix = vectorizer.fit_transform(desc_df)
feature_names = vectorizer.get_feature_names_out()
tfidf_scores = tfidf_matrix.sum(axis=0).A1
tfidf_results = pd.DataFrame({'keyword': feature_names, 'score': tfidf_scores}).sort_values(by='score', ascending=False)

plt.figure(figsize=(12, 8))
plt.barh(tfidf_results['keyword'], tfidf_results['score'])
plt.gca().invert_yaxis()
save_and_log_plot('11_tfidf_keywords.png', '상품 설명 핵심 키워드 (TF-IDF 상위 30개)', 
                  '상품 설명에서 추출된 핵심 키워드를 보면 "BAG", "HEART", "VINTAGE", "DESIGN" 등이 상위권을 차지하고 있습니다. 이는 해당 쇼핑몰의 주력 상품군이 가방, 디자인 소품, 빈티지 스타일의 아이템임을 나타냅니다.',
                  tfidf_results)

# 최종 리포트 저장
with open(os.path.join(DOC_DIR, 'eda_report.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(logs))

print("EDA 분석 완료! 리포트와 이미지가 생성되었습니다.")
