# 온라인 리테일 데이터 EDA 리포트

## 1. 데이터 기본 탐색

### 상위 5개 행
|    |   InvoiceNo | StockCode   | Description                         |   Quantity | InvoiceDate         |   UnitPrice |   CustomerID | Country        |
|---:|------------:|:------------|:------------------------------------|-----------:|:--------------------|------------:|-------------:|:---------------|
|  0 |      536365 | 85123A      | WHITE HANGING HEART T-LIGHT HOLDER  |          6 | 2010-12-01 08:26:00 |        2.55 |        17850 | United Kingdom |
|  1 |      536365 | 71053       | WHITE METAL LANTERN                 |          6 | 2010-12-01 08:26:00 |        3.39 |        17850 | United Kingdom |
|  2 |      536365 | 84406B      | CREAM CUPID HEARTS COAT HANGER      |          8 | 2010-12-01 08:26:00 |        2.75 |        17850 | United Kingdom |
|  3 |      536365 | 84029G      | KNITTED UNION FLAG HOT WATER BOTTLE |          6 | 2010-12-01 08:26:00 |        3.39 |        17850 | United Kingdom |
|  4 |      536365 | 84029E      | RED WOOLLY HOTTIE WHITE HEART.      |          6 | 2010-12-01 08:26:00 |        3.39 |        17850 | United Kingdom |

### 하위 5개 행
|        |   InvoiceNo |   StockCode | Description                     |   Quantity | InvoiceDate         |   UnitPrice |   CustomerID | Country   |
|-------:|------------:|------------:|:--------------------------------|-----------:|:--------------------|------------:|-------------:|:----------|
| 541904 |      581587 |       22613 | PACK OF 20 SPACEBOY NAPKINS     |         12 | 2011-12-09 12:50:00 |        0.85 |        12680 | France    |
| 541905 |      581587 |       22899 | CHILDREN'S APRON DOLLY GIRL     |          6 | 2011-12-09 12:50:00 |        2.1  |        12680 | France    |
| 541906 |      581587 |       23254 | CHILDRENS CUTLERY DOLLY GIRL    |          4 | 2011-12-09 12:50:00 |        4.15 |        12680 | France    |
| 541907 |      581587 |       23255 | CHILDRENS CUTLERY CIRCUS PARADE |          4 | 2011-12-09 12:50:00 |        4.15 |        12680 | France    |
| 541908 |      581587 |       22138 | BAKING SET 9 PIECE RETROSPOT    |          3 | 2011-12-09 12:50:00 |        4.95 |        12680 | France    |

### 데이터 정보
```
<class 'pandas.DataFrame'>
RangeIndex: 541909 entries, 0 to 541908
Data columns (total 8 columns):
 #   Column       Non-Null Count   Dtype         
---  ------       --------------   -----         
 0   InvoiceNo    541909 non-null  category      
 1   StockCode    541909 non-null  category      
 2   Description  540455 non-null  category      
 3   Quantity     541909 non-null  int32         
 4   InvoiceDate  541909 non-null  datetime64[ns]
 5   UnitPrice    541909 non-null  float64       
 6   CustomerID   406829 non-null  float32       
 7   Country      541909 non-null  category      
dtypes: category(4), datetime64[ns](1), float32(1), float64(1), int32(1)
memory usage: 16.6 MB

```

- 전체 행 수: 541909
- 전체 열 수: 8
- 중복 데이터 수: 5268

## 2. 기술 통계 분석

### 수치형 변수
|       |     Quantity | InvoiceDate                   |    UnitPrice |   CustomerID |
|:------|-------------:|:------------------------------|-------------:|-------------:|
| count | 541909       | 541909                        | 541909       |     406829   |
| mean  |      9.55225 | 2011-07-04 13:34:57.156386048 |      4.61111 |      15287.7 |
| min   | -80995       | 2010-12-01 08:26:00           | -11062.1     |      12346   |
| 25%   |      1       | 2011-03-28 11:34:00           |      1.25    |      13953   |
| 50%   |      3       | 2011-07-19 17:17:00           |      2.08    |      15152   |
| 75%   |     10       | 2011-10-19 11:27:00           |      4.13    |      16791   |
| max   |  80995       | 2011-12-09 12:50:00           |  38970       |      18287   |
| std   |    218.081   | nan                           |     96.7599  |       1713.6 |

### 범주형 변수
|        |   InvoiceNo | StockCode   | Description                        | Country        |
|:-------|------------:|:------------|:-----------------------------------|:---------------|
| count  |      541909 | 541909      | 540455                             | 541909         |
| unique |       25900 | 4070        | 4223                               | 38             |
| top    |      573585 | 85123A      | WHITE HANGING HEART T-LIGHT HOLDER | United Kingdom |
| freq   |        1114 | 2313        | 2369                               | 495478         |

## 3. 히스토그램 bins 설정 실험

### 히스토그램 (bins=1)
![히스토그램 bins=1](../images/hist_bins_1.png)

**해석**: bins 값을 1로 설정했을 때의 데이터 분포입니다.

### 히스토그램 (bins=10)
![히스토그램 bins=10](../images/hist_bins_10.png)

**해석**: bins 값을 10로 설정했을 때의 데이터 분포입니다.

### 히스토그램 (bins=50)
![히스토그램 bins=50](../images/hist_bins_50.png)

**해석**: bins 값을 50로 설정했을 때의 데이터 분포입니다.

### 국가별 주문 빈도 (상위 30개)
![국가별 주문 빈도 (상위 30개)](../images/01_country_dist.png)

#### 데이터 요약 표
|    | Country              |   count |
|---:|:---------------------|--------:|
|  0 | United Kingdom       |  495478 |
|  1 | Germany              |    9495 |
|  2 | France               |    8557 |
|  3 | EIRE                 |    8196 |
|  4 | Spain                |    2533 |
|  5 | Netherlands          |    2371 |
|  6 | Belgium              |    2069 |
|  7 | Switzerland          |    2002 |
|  8 | Portugal             |    1519 |
|  9 | Australia            |    1259 |
| 10 | Norway               |    1086 |
| 11 | Italy                |     803 |
| 12 | Channel Islands      |     758 |
| 13 | Finland              |     695 |
| 14 | Cyprus               |     622 |
| 15 | Sweden               |     462 |
| 16 | Unspecified          |     446 |
| 17 | Austria              |     401 |
| 18 | Denmark              |     389 |
| 19 | Japan                |     358 |
| 20 | Poland               |     341 |
| 21 | Israel               |     297 |
| 22 | USA                  |     291 |
| 23 | Hong Kong            |     288 |
| 24 | Singapore            |     229 |
| 25 | Iceland              |     182 |
| 26 | Canada               |     151 |
| 27 | Greece               |     146 |
| 28 | Malta                |     127 |
| 29 | United Arab Emirates |      68 |

**해석**: 대부분의 주문이 영국(United Kingdom)에서 발생하고 있으며, 이는 리테일러의 주요 시장이 영국임을 시사합니다. 상위 30개 국가 외에는 주문 빈도가 급격히 낮아지는 경향을 보입니다.

### 월별 매출 추이
![월별 매출 추이](../images/02_monthly_revenue.png)

#### 데이터 요약 표
|    | YearMonth   |       TotalPrice |
|---:|:------------|-----------------:|
|  0 | 2010-12     | 748957           |
|  1 | 2011-01     | 560000           |
|  2 | 2011-02     | 498063           |
|  3 | 2011-03     | 683267           |
|  4 | 2011-04     | 493207           |
|  5 | 2011-05     | 723334           |
|  6 | 2011-06     | 691123           |
|  7 | 2011-07     | 681300           |
|  8 | 2011-08     | 682681           |
|  9 | 2011-09     |      1.01969e+06 |
| 10 | 2011-10     |      1.0707e+06  |
| 11 | 2011-11     |      1.46176e+06 |
| 12 | 2011-12     | 433668           |

**해석**: 2011년 연말(10월, 11월)에 매출이 급격히 상승하는 계절성을 보입니다. 이는 크리스마스 등 연말 시즌 쇼핑 수요가 반영된 것으로 보입니다. 12월 데이터는 수집 중단 등으로 인해 낮게 나타났을 가능성이 있습니다.

### 상품별 판매 수량 상위 30개
![상품별 판매 수량 상위 30개](../images/03_top_products.png)

#### 데이터 요약 표
|    | Description                         |   Quantity |
|---:|:------------------------------------|-----------:|
|  0 | WORLD WAR 2 GLIDERS ASSTD DESIGNS   |      53847 |
|  1 | JUMBO BAG RED RETROSPOT             |      47363 |
|  2 | ASSORTED COLOUR BIRD ORNAMENT       |      36381 |
|  3 | POPCORN HOLDER                      |      36334 |
|  4 | PACK OF 72 RETROSPOT CAKE CASES     |      36039 |
|  5 | WHITE HANGING HEART T-LIGHT HOLDER  |      35317 |
|  6 | RABBIT NIGHT LIGHT                  |      30680 |
|  7 | MINI PAINT SET VINTAGE              |      26437 |
|  8 | PACK OF 12 LONDON TISSUES           |      26315 |
|  9 | PACK OF 60 PINK PAISLEY CAKE CASES  |      24753 |
| 10 | VICTORIAN GLASS HANGING T-LIGHT     |      23854 |
| 11 | ASSORTED COLOURS SILK FAN           |      23082 |
| 12 | BROCADE RING PURSE                  |      23053 |
| 13 | RED  HARMONICA IN BOX               |      21866 |
| 14 | JUMBO BAG PINK POLKADOT             |      21009 |
| 15 | SMALL POPCORN HOLDER                |      20116 |
| 16 | PAPER CHAIN KIT 50'S CHRISTMAS      |      18902 |
| 17 | LUNCH BAG RED RETROSPOT             |      18779 |
| 18 | 60 TEATIME FAIRY CAKE CASES         |      18040 |
| 19 | PARTY BUNTING                       |      18022 |
| 20 | CHARLOTTE BAG SUKI DESIGN           |      18002 |
| 21 | HEART OF WICKER SMALL               |      17836 |
| 22 | RED RETROSPOT CHARLOTTE BAG         |      17548 |
| 23 | JUMBO BAG STRAWBERRY                |      17072 |
| 24 | COLOUR GLASS T-LIGHT HOLDER HANGING |      16380 |
| 25 | GROW A FLYTRAP OR SUNFLOWER IN TIN  |      16172 |
| 26 | JAM MAKING SET PRINTED              |      16081 |
| 27 | 60 CAKE CASES VINTAGE CHRISTMAS     |      15743 |
| 28 | PACK OF 72 SKULL CAKE CASES         |      15128 |
| 29 | VINTAGE SNAP CARDS                  |      14443 |

**해석**: 특정 인기 상품들의 판매량이 압도적으로 높게 나타납니다. "WORLD WAR 2 GLIDERS ASSTD DESIGNS"와 같은 저가형 대량 판매 품목이 상위권을 차지하고 있습니다.

### 주문 수량 분포 (99분위 이하)
![주문 수량 분포 (99분위 이하)](../images/04_quantity_dist.png)

#### 데이터 요약 표
|       |     Quantity |
|:------|-------------:|
| count | 541909       |
| mean  |      9.55225 |
| std   |    218.081   |
| min   | -80995       |
| 25%   |      1       |
| 50%   |      3       |
| 75%   |     10       |
| max   |  80995       |

**해석**: 대부분의 주문 수량은 10개 미만의 소량 주문입니다. B2C 고객의 특징이 잘 드러나며, 일부 대량 주문은 B2B 성격의 거래로 판단됩니다.

### 단위 가격 분포 (95분위 이하)
![단위 가격 분포 (95분위 이하)](../images/05_unitprice_dist.png)

#### 데이터 요약 표
|       |    UnitPrice |
|:------|-------------:|
| count | 541909       |
| mean  |      4.61111 |
| std   |     96.7599  |
| min   | -11062.1     |
| 25%   |      1.25    |
| 50%   |      2.08    |
| 75%   |      4.13    |
| max   |  38970       |

**해석**: 상품의 단위 가격은 대부분 5달러 미만의 저가형 상품들로 구성되어 있습니다. 저렴한 선물용품이나 소품류가 주력 상품임을 알 수 있습니다.

### 요일별 주문 빈도
![요일별 주문 빈도](../images/06_day_dist.png)

#### 데이터 요약 표
|    | DayOfWeek   |   count |
|---:|:------------|--------:|
|  0 | Monday      |   95111 |
|  1 | Tuesday     |  101808 |
|  2 | Wednesday   |   94565 |
|  3 | Thursday    |  103857 |
|  4 | Friday      |   82193 |
|  5 | Saturday    |     nan |
|  6 | Sunday      |   64375 |

**해석**: 목요일에 주문이 가장 많고, 토요일에는 주문 데이터가 거의 존재하지 않는 독특한 패턴을 보입니다. 이는 해당 쇼핑몰의 운영 정책이나 데이터 수집 방식의 차이일 수 있습니다.

### 시간대별 주문 빈도
![시간대별 주문 빈도](../images/07_hour_dist.png)

#### 데이터 요약 표
|    |   Hour |   count |
|---:|-------:|--------:|
|  0 |      6 |      41 |
|  1 |      7 |     383 |
|  2 |      8 |    8909 |
|  3 |      9 |   34332 |
|  4 |     10 |   49037 |
|  5 |     11 |   57674 |
|  6 |     12 |   78709 |
|  7 |     13 |   72259 |
|  8 |     14 |   67471 |
|  9 |     15 |   77519 |
| 10 |     16 |   54516 |
| 11 |     17 |   28509 |
| 12 |     18 |    7974 |
| 13 |     19 |    3705 |
| 14 |     20 |     871 |

**해석**: 오전 10시부터 오후 3시 사이에 주문이 가장 집중되는 낮 시간대 활동성이 두드러집니다. 퇴근 시간 이후에는 주문량이 급격히 감소하는 양상을 보입니다.

### 국가별 평균 주문 금액 (상위 30개 국가)
![국가별 평균 주문 금액 (상위 30개 국가)](../images/08_country_avg_revenue.png)

#### 데이터 요약 표
|    | Country              |   TotalPrice |
|---:|:---------------------|-------------:|
|  0 | Netherlands          |    120.06    |
|  1 | Australia            |    108.878   |
|  2 | Japan                |     98.7168  |
|  3 | Sweden               |     79.2119  |
|  4 | Denmark              |     48.2471  |
|  5 | Singapore            |     39.827   |
|  6 | Hong Kong            |     35.1286  |
|  7 | Norway               |     32.3789  |
|  8 | Greece               |     32.2638  |
|  9 | Finland              |     32.1248  |
| 10 | EIRE                 |     32.1226  |
| 11 | Switzerland          |     28.1645  |
| 12 | United Arab Emirates |     27.9747  |
| 13 | Israel               |     26.6257  |
| 14 | Channel Islands      |     26.4991  |
| 15 | Austria              |     25.3225  |
| 16 | Canada               |     24.2807  |
| 17 | Iceland              |     23.6813  |
| 18 | Germany              |     23.3489  |
| 19 | France               |     23.0693  |
| 20 | Spain                |     21.6244  |
| 21 | Poland               |     21.1529  |
| 22 | Italy                |     21.0343  |
| 23 | Cyprus               |     20.814   |
| 24 | Belgium              |     19.7733  |
| 25 | Malta                |     19.7281  |
| 26 | Portugal             |     19.3331  |
| 27 | United Kingdom       |     16.5251  |
| 28 | Unspecified          |     10.6498  |
| 29 | USA                  |      5.94818 |

**해석**: 네덜란드(Netherlands)와 호주(Australia) 등 일부 국가의 평균 주문 금액이 매우 높게 나타납니다. 이는 해당 국가들이 주로 도매(Wholesale) 성격의 대량 주문을 진행하기 때문으로 보입니다.

### 매출 비중 상위 10개 국가
![매출 비중 상위 10개 국가](../images/09_revenue_pie.png)

#### 데이터 요약 표
|    | Country        |       TotalPrice |
|---:|:---------------|-----------------:|
|  0 | United Kingdom |      8.18781e+06 |
|  1 | Netherlands    | 284662           |
|  2 | EIRE           | 263277           |
|  3 | Germany        | 221698           |
|  4 | France         | 197404           |
|  5 | Australia      | 137077           |
|  6 | Switzerland    |  56385.3         |
|  7 | Spain          |  54774.6         |
|  8 | Belgium        |  40911           |
|  9 | Sweden         |  36595.9         |

**해석**: 영국이 전체 매출의 약 80% 이상을 차지하며 절대적인 비중을 보여줍니다. 다른 국가들의 비중은 상대적으로 미미하며, 해외 시장 확장의 잠재력이 큼을 시사합니다.

### 수량 vs 단위 가격 상관관계
![수량 vs 단위 가격 상관관계](../images/10_qty_price_scatter.png)

#### 데이터 요약 표
|           |    Quantity |   UnitPrice |
|:----------|------------:|------------:|
| Quantity  |  1          | -0.00123492 |
| UnitPrice | -0.00123492 |  1          |

**해석**: 수량과 단위 가격 사이에는 뚜렷한 음의 상관관계나 양의 상관관계가 보이지 않습니다. 다만 가격이 낮은 상품일수록 대량 주문이 발생하는 경향은 일부 관찰됩니다.

## 4. 텍스트 분석 (Description)

### 상품 설명 핵심 키워드 (TF-IDF 상위 30개)
![상품 설명 핵심 키워드 (TF-IDF 상위 30개)](../images/11_tfidf_keywords.png)

#### 데이터 요약 표
|    | keyword    |    score |
|---:|:-----------|---------:|
| 24 | set        | 320.622  |
| 20 | pink       | 256.407  |
|  2 | blue       | 190.978  |
| 27 | vintage    | 172.129  |
| 13 | heart      | 162.594  |
| 21 | red        | 151.969  |
|  0 | bag        | 130.202  |
| 10 | glass      | 128.604  |
|  6 | christmas  | 120.393  |
|  3 | box        | 116.038  |
| 29 | white      | 115.734  |
|  8 | design     | 109.187  |
| 17 | metal      |  96.2496 |
|  9 | flower     |  90.7319 |
| 28 | wall       |  89.3272 |
| 26 | small      |  87.6366 |
| 11 | green      |  87.6015 |
| 15 | large      |  84.9663 |
|  1 | black      |  84.4464 |
| 18 | necklace   |  84.0848 |
| 23 | rose       |  80.7809 |
|  5 | card       |  79.5128 |
|  7 | decoration |  77.7915 |
| 16 | light      |  77.7709 |
|  4 | candle     |  77.2248 |
| 14 | holder     |  75.8861 |
| 12 | hanging    |  75.6951 |
| 25 | silver     |  75.6302 |
| 19 | paper      |  73.0476 |
| 22 | retrospot  |  71.3432 |

**해석**: 상품 설명에서 추출된 핵심 키워드를 보면 "BAG", "HEART", "VINTAGE", "DESIGN" 등이 상위권을 차지하고 있습니다. 이는 해당 쇼핑몰의 주력 상품군이 가방, 디자인 소품, 빈티지 스타일의 아이템임을 나타냅니다.