# [Prompt] Online Retail Business Intelligence Dashboard

이 프롬프트는 `online_retail.parquet` 데이터를 활용하여 비즈니스 인사이트를 제공하는 **Streamlit 대시보드** 애플리케이션을 생성하기 위한 지침입니다.

---

## 1. 데이터 정보 (Data Context)

### 1-1. 데이터 스키마
- **파일 경로**: `online-retail/data/online_retail.parquet`
- **컬럼 구성**:
    - `InvoiceNo`: 주문 번호 (카테고리형, 'C'로 시작하면 취소분)
    - `StockCode`: 상품 코드
    - `Description`: 상품 이름/설명
    - `Quantity`: 주문 수량 (정수형)
    - `InvoiceDate`: 주문 일시 (datetime)
    - `UnitPrice`: 단가 (실수형)
    - `CustomerID`: 고객 ID (고유번호)
    - `Country`: 고객 거주 국가

### 1-2. 데이터 특징 및 전처리 지침
- **필수 전처리**:
    - `CustomerID` 결측치는 'Guest' 또는 특정 값으로 구분하거나, 분석 대상(RFM 등)에 따라 제외 처리할 것.
    - `Quantity`와 `UnitPrice`가 0 이하인 데이터(취소분 또는 오류)는 별도로 집계하거나 필요한 경우 필터링할 것.
    - `TotalPrice` 컬럼 생성: `Quantity` * `UnitPrice`.
- **EDA 주요 인사이트 반영**:
    - 매출은 10~11월에 집중되므로 연말 시즌성을 시각화할 것.
    - 영국(United Kingdom) 매출 비중이 80% 이상이므로 국가별 분석 시 영국 제외/포함 옵션을 제공할 것.
    - 시간대별(10시~15시) 주문 집중도를 히트맵 등으로 표현할 것.

---

## 2. 대시보드 요구사항 (Dashboard Requirements)

### 2-1. 레이아웃 (Layout)
- **Sidebar**: 페이지 내비게이션 (Overview, Sales, Customer, Recommendation, List) 및 전역 필터링(날짜 범위, 국가 선택).
- **Style**: 현대적이고 깔끔한 디자인 (Plotly 전용 테마 활용, 다크 모드/라이트 모드 호환). 모든 시각화는 Plotly를 사용하여 인터랙티브하게 구현할 것.

### 2-2. 주요 기능 섹션 (Tabs/Pages)

#### **A. Overview (종합 현황)**
- **KPI Cards**: 총 매출, 총 주문 수, 총 상품 수, 유니크 고객 수.
- **Top Metrics**: 전월 대비 매출 성장률, 최고 매출 국가, 베스트셀러 상품 탑 5.

#### **B. Sales Analysis (판매 분석)**
- **Trend**: 월별/일별 매출 추이 차트.
- **Geography**: 국가별 거래 비중 (Treemap 또는 Sunburst 차트를 활용하여 국가-도시/지역 등 계층구조 표현 권장).
- **Time Analysis**: 요일별/시간대별 주문량 분포 (히트맵).

#### **C. Customer Insight (고객 인사이트 - 핵심)**
- **User Activity**: DAU/MAU 추이, 월별 ARPPU(고객당 평균 결제액).
- **Acquisition**: 월별 신규 고객 획득 수 추이.
- **Retention**: 월 단위 코호트 리텐션(Cohort Retention Heatmap) 구현.
    - 첫 구매 월별로 고객을 그룹화(Cohort)하고, 이후 월별 재구매율 계산.
- **RFM Segmentation**: 고객별 Recency, Frequency, Monetary 산출 및 세그멘테이션.
    - 분위수(Quantiles) 기반 1-5점 부여 및 고객 등급(Best, Loyal, At Risk 등) 분류.
    - 고객 세그먼트별 비중을 **Sunburst Chart**로 시각화하여 등급 간 계층 구조 표현.

#### **D. Search & Explore (검색 및 조회)**
- **Search Engine**: 상품명(Description) 또는 고객 ID(CustomerID)로 거래 내역 검색 기능.
- **Data List Viewer**: 상세 마스터 데이터 목록 (상품 목록, 고객별 누적 구매액 목록 등) 및 CSV 다운로드 기능.

#### **E. Recommendation System (추천 시스템)**
- **콘텐츠 기반 추천 (Content-Based Filtering)**:
    - 상품 목록을 따로 구성하고, 상품명으로도 검색해서 볼 수 있는 기능을 추가.
    - 특정 상품을 클릭(선택)하게 되면 해당 상품과 텍스트 유사도(TF-IDF 등)가 높은 추천 상품 목록이 바로 표시되는 콘텐츠 기반의 추천 시스템 구현.
- **협업 필터링 (Collaborative Filtering)**:
    - 고객과 상품에 대한 협업 필터링 구현.
    - 고객 목록을 R, F, M 점수와 함께 보여주도록 구성할 것.
    - 해당 고객 아이디를 클릭(선택)했을 때, 해당 고객이 기존에 구매한 상품 목록과 더불어 추천 상품 목록(유사 사용자 기반 또는 User-Item Matrix 활용)을 보여주도록 구현할 것.

#### **F. Data Standards & Interpretation (필수 공통 사항)**
- **Visualization Standards**: 모든 개별 시각화 결과물 하단에는 다음 내용을 포함하는 텍스트 설명을 반드시 배치할 것.
    - **데이터 기준 및 가공 방식 (50자 이상)**: 해당 그래프를 생성하기 위해 사용된 데이터의 행(row) 수, 필터링 기준, 전처리 및 집계 로직을 상세히 설명.
    - **그래프 해석 방법 (50자 이상)**: 사용자(매니저)가 해당 지표를 어떻게 읽어야 하는지, 수치 변화가 비즈니스적으로 무엇을 의미하는지 전문적인 관점에서 설명.
- **Dashboard Footer**: 페이지 최하단에는 전체 데이터 소스(`online_retail.parquet`) 정보, 전체 데이터 규모(약 54만 행), 결측치 및 이상치 처리 원칙에 대한 요약 설명을 50자 이상으로 작성하여 고정 배치할 것.

---

## 3. 구현 기술 스택 및 스타일 가이드

- **Framework**: Streamlit
- **Visualization**: **Plotly (필수 - 범주형 데이터는 Treemap, Sunburst 적극 활용)**
- **Library**: `pandas`, `pyarrow`, `plotly`, `koreanize-matplotlib`(한글 폰트 설정 보조용)
- **Code Quality**:
    - `@st.cache_data`를 활용한 데이터 로딩 최적화.
    - 사용자 친화적인 메시지 및 한글 라벨링 적용.

---

## 4. 최종 출력 요구사항

1. 위 요구사항을 모두 충족하는 단일 `app.py` 코드를 생성하십시오.
2. 각 코드 블록에는 상세한 한국어 주석을 포함하십시오.
3. 모든 설명 텍스트(데이터 기준, 해석 방법 등)는 데이터 분석가의 관점에서 전문적이고 구체적으로 작성되도록 하십시오.
4. 데이터 로드 실패 시의 예외 처리(Try-Except)를 포함하십시오.
