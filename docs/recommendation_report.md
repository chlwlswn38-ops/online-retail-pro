# 온라인 리테일 개인화 추천 및 기법 비교 리포트

본 리포트는 **아이템 기반 협업 필터링 (Item-based CF)**과 **행렬 분해 (Matrix Factorization)** 두 가지 기법을 사용하여 추천 결과를 비교 분석합니다.

## 👤 고객 ID: 13569

### ✅ 최근 주요 구매 상품 (상위 3개)
| 상품 코드 | 상품명 | 누적 구매 수량 |
| :--- | :--- | :--- |
| 22197 | SMALL POPCORN HOLDER | 13 |
| 21506 | FANCY FONT BIRTHDAY CARD,  | 12 |
| 22596 | CHRISTMAS STAR WISH LIST CHALKBOARD | 8 |

### 🚀 방식 1. 아이템 기반 협업 필터링(CF) 추천 (TOP 10)
| 순위 | 상품 코드 | 상품명 | 추천 유사도 점수 |
| :--- | :--- | :--- | :--- |
| 1 | 22382 | LUNCH BAG SPACEBOY DESIGN  | 14.5262 |
| 2 | 20725 | LUNCH BAG RED RETROSPOT | 14.4740 |
| 3 | 23240 | SET OF 4 KNICK KNACK TINS DOILEY  | 14.4116 |
| 4 | 23209 | LUNCH BAG DOILEY PATTERN  | 14.2034 |
| 5 | 23110 | PARISIENNE KEY CABINET  | 14.1982 |
| 6 | 22908 | PACK OF 20 NAPKINS RED APPLES | 14.1411 |
| 7 | 22029 | SPACEBOY BIRTHDAY CARD | 14.1250 |
| 8 | 20726 | LUNCH BAG WOODLAND | 14.0795 |
| 9 | 22505 | MEMO BOARD COTTAGE DESIGN | 14.0167 |
| 10 | 21509 | COWBOYS AND INDIANS BIRTHDAY CARD  | 14.0084 |

### 💎 방식 2. 행렬 분해(Matrix Factorization) 추천 (TOP 10)
| 순위 | 상품 코드 | 상품명 | 예측 점수 |
| :--- | :--- | :--- | :--- |
| 1 | 21871 | SAVE THE PLANET MUG | 1.3137 |
| 2 | 22178 | VICTORIAN GLASS HANGING T-LIGHT | 1.2923 |
| 3 | 23171 | REGENCY TEA PLATE GREEN  | 1.2295 |
| 4 | 84879 | ASSORTED COLOUR BIRD ORNAMENT | 1.1384 |
| 5 | 84946 | ANTIQUE SILVER TEA GLASS ETCHED | 1.1358 |
| 6 | 21497 | FANCY FONTS BIRTHDAY WRAP | 1.0605 |
| 7 | 21877 | HOME SWEET HOME MUG | 1.0016 |
| 8 | 22041 | RECORD FRAME 7" SINGLE SIZE  | 0.9987 |
| 9 | 22699 | ROSES REGENCY TEACUP AND SAUCER  | 0.9701 |
| 10 | 20668 | DISCO BALL CHRISTMAS DECORATION | 0.9436 |

---

## 👤 고객 ID: 12599

### ✅ 최근 주요 구매 상품 (상위 3개)
| 상품 코드 | 상품명 | 누적 구매 수량 |
| :--- | :--- | :--- |
| 21086 | SET/6 RED SPOTTY PAPER CUPS | 108 |
| 21094 | SET/6 RED SPOTTY PAPER PLATES | 96 |
| 21746 | SMALL RED RETROSPOT WINDMILL | 96 |

### 🚀 방식 1. 아이템 기반 협업 필터링(CF) 추천 (TOP 10)
| 순위 | 상품 코드 | 상품명 | 추천 유사도 점수 |
| :--- | :--- | :--- | :--- |
| 1 | 23240 | SET OF 4 KNICK KNACK TINS DOILEY  | 13.3534 |
| 2 | 23389 | SPACEBOY MINI BACKPACK | 13.3199 |
| 3 | 23390 | DOLLY GIRL MINI BACKPACK | 13.1441 |
| 4 | 23388 | WOODLAND MINI BACKPACK | 13.1018 |
| 5 | 22630 | DOLLY GIRL LUNCH BOX | 13.0976 |
| 6 | 21509 | COWBOYS AND INDIANS BIRTHDAY CARD  | 13.0935 |
| 7 | 22331 | WOODLAND PARTY BAG + STICKER SET | 13.0866 |
| 8 | 22712 | CARD DOLLY GIRL  | 13.0558 |
| 9 | 22631 | CIRCUS PARADE LUNCH BOX  | 13.0443 |
| 10 | 22613 | PACK OF 20 SPACEBOY NAPKINS | 13.0264 |

### 💎 방식 2. 행렬 분해(Matrix Factorization) 추천 (TOP 10)
| 순위 | 상품 코드 | 상품명 | 예측 점수 |
| :--- | :--- | :--- | :--- |
| 1 | 17003 | BROCADE RING PURSE  | 34.8966 |
| 2 | 22492 | MINI PAINT SET VINTAGE  | 20.1848 |
| 3 | 84212 | ASSORTED FLOWER COLOUR "LEIS" | 16.6297 |
| 4 | 21928 | JUMBO BAG SCANDINAVIAN PAISLEY | 9.3588 |
| 5 | 22065 | CHRISTMAS PUDDING TRINKET POT  | 8.8664 |
| 6 | 22333 | RETROSPOT PARTY BAG + STICKER SET | 8.7845 |
| 7 | 21936 | RED RETROSPOT PICNIC BAG | 8.3087 |
| 8 | 21915 | RED  HARMONICA IN BOX  | 8.2577 |
| 9 | 20668 | DISCO BALL CHRISTMAS DECORATION | 8.1945 |
| 10 | 21231 | SWEETHEART CERAMIC TRINKET BOX | 8.1029 |

---

## 👤 고객 ID: 15416

### ✅ 최근 주요 구매 상품 (상위 3개)
| 상품 코드 | 상품명 | 누적 구매 수량 |
| :--- | :--- | :--- |
| 84879 | ASSORTED COLOUR BIRD ORNAMENT | 80 |
| 22266 | EASTER DECORATION HANGING BUNNY | 72 |
| 22084 | PAPER CHAIN KIT EMPIRE | 64 |

### 🚀 방식 1. 아이템 기반 협업 필터링(CF) 추천 (TOP 10)
| 순위 | 상품 코드 | 상품명 | 추천 유사도 점수 |
| :--- | :--- | :--- | :--- |
| 1 | 23192 | BUNDLE OF 3 ALPHABET EXERCISE BOOKS | 28.5257 |
| 2 | 23206 | LUNCH BAG APPLE DESIGN | 28.2360 |
| 3 | 22907 | PACK OF 20 NAPKINS PANTRY DESIGN | 27.5760 |
| 4 | 22993 | SET OF 4 PANTRY JELLY MOULDS | 27.1788 |
| 5 | 20725 | LUNCH BAG RED RETROSPOT | 26.6010 |
| 6 | 23240 | SET OF 4 KNICK KNACK TINS DOILEY  | 25.4768 |
| 7 | 22966 | GINGERBREAD MAN COOKIE CUTTER | 25.2097 |
| 8 | 23110 | PARISIENNE KEY CABINET  | 25.1148 |
| 9 | 21508 | VINTAGE KID DOLLY CARD  | 25.0308 |
| 10 | 22382 | LUNCH BAG SPACEBOY DESIGN  | 24.7668 |

### 💎 방식 2. 행렬 분해(Matrix Factorization) 추천 (TOP 10)
| 순위 | 상품 코드 | 상품명 | 예측 점수 |
| :--- | :--- | :--- | :--- |
| 1 | 84949 | SILVER HANGING T-LIGHT HOLDER | 20.6762 |
| 2 | 22952 | 60 CAKE CASES VINTAGE CHRISTMAS | 14.0716 |
| 3 | 21985 | PACK OF 12 HEARTS DESIGN TISSUES  | 13.7322 |
| 4 | 71459 | HANGING JAM JAR T-LIGHT HOLDER | 13.4707 |
| 5 | 84991 | 60 TEATIME FAIRY CAKE CASES | 11.6321 |
| 6 | 23203 | JUMBO BAG DOILEY PATTERNS | 11.0740 |
| 7 | 20974 | 12 PENCILS SMALL TUBE SKULL | 11.0252 |
| 8 | 84992 | 72 SWEETHEART FAIRY CAKE CASES | 10.1472 |
| 9 | 84946 | ANTIQUE SILVER TEA GLASS ETCHED | 10.0281 |
| 10 | 21986 | PACK OF 12 PINK POLKADOT TISSUES | 9.5700 |

---

## 👤 고객 ID: 15092

### ✅ 최근 주요 구매 상품 (상위 3개)
| 상품 코드 | 상품명 | 누적 구매 수량 |
| :--- | :--- | :--- |
| 21165 | BEWARE OF THE CAT METAL SIGN  | 12 |
| 85062 | PEARL CRYSTAL PUMPKIN T-LIGHT HLDR | 12 |
| 22567 | 20 DOLLY PEGS RETROSPOT | 12 |

### 🚀 방식 1. 아이템 기반 협업 필터링(CF) 추천 (TOP 10)
| 순위 | 상품 코드 | 상품명 | 추천 유사도 점수 |
| :--- | :--- | :--- | :--- |
| 1 | 20685 | DOORMAT RED RETROSPOT | 6.7227 |
| 2 | 21872 | GLAMOROUS  MUG | 6.5483 |
| 3 | 21523 | DOORMAT FANCY FONT HOME SWEET HOME | 6.3662 |
| 4 | 22507 | MEMO BOARD RETROSPOT  DESIGN | 6.2711 |
| 5 | 22689 | DOORMAT MERRY CHRISTMAS RED  | 6.2668 |
| 6 | 23093 | SMALL PARISIENNE HEART PHOTO FRAME  | 6.1377 |
| 7 | 22365 | DOORMAT RESPECTABLE HOUSE | 6.0731 |
| 8 | 48194 | DOORMAT HEARTS | 6.0285 |
| 9 | 48116 | DOORMAT MULTICOLOUR STRIPE | 6.0154 |
| 10 | 82484 | WOOD BLACK BOARD ANT WHITE FINISH | 5.9715 |

### 💎 방식 2. 행렬 분해(Matrix Factorization) 추천 (TOP 10)
| 순위 | 상품 코드 | 상품명 | 예측 점수 |
| :--- | :--- | :--- | :--- |
| 1 | 84946 | ANTIQUE SILVER TEA GLASS ETCHED | 3.5147 |
| 2 | 71459 | HANGING JAM JAR T-LIGHT HOLDER | 1.9926 |
| 3 | 71477 | COLOUR GLASS. STAR T-LIGHT HOLDER | 1.7453 |
| 4 | 22791 | T-LIGHT GLASS FLUTED ANTIQUE | 1.7398 |
| 5 | 17084R | ASSORTED INCENSE PACK | 1.4653 |
| 6 | 21169 | YOU'RE CONFUSING ME METAL SIGN  | 1.2261 |
| 7 | 84978 | HANGING HEART JAR T-LIGHT HOLDER | 1.1604 |
| 8 | 21166 | COOK WITH WINE METAL SIGN  | 1.0892 |
| 9 | 22423 | REGENCY CAKESTAND 3 TIER | 0.9994 |
| 10 | 22961 | JAM MAKING SET PRINTED | 0.9342 |

---

## 👤 고객 ID: 14844

### ✅ 최근 주요 구매 상품 (상위 3개)
| 상품 코드 | 상품명 | 누적 구매 수량 |
| :--- | :--- | :--- |
| 85099B | JUMBO BAG RED RETROSPOT | 500 |
| 22045 | SPACEBOY GIFT WRAP | 50 |
| 16156S | WRAP PINK FAIRY CAKES  | 50 |

### 🚀 방식 1. 아이템 기반 협업 필터링(CF) 추천 (TOP 10)
| 순위 | 상품 코드 | 상품명 | 추천 유사도 점수 |
| :--- | :--- | :--- | :--- |
| 1 | 23192 | BUNDLE OF 3 ALPHABET EXERCISE BOOKS | 17.3344 |
| 2 | 23206 | LUNCH BAG APPLE DESIGN | 16.7714 |
| 3 | 20725 | LUNCH BAG RED RETROSPOT | 16.6498 |
| 4 | 22989 | SET 2 PANTRY DESIGN TEA TOWELS | 16.3634 |
| 5 | 22846 | BREAD BIN DINER STYLE RED  | 15.5240 |
| 6 | 22720 | SET OF 3 CAKE TINS PANTRY DESIGN  | 15.3897 |
| 7 | 21672 | WHITE SPOT RED CERAMIC DRAWER KNOB | 15.3714 |
| 8 | 22382 | LUNCH BAG SPACEBOY DESIGN  | 15.3619 |
| 9 | 23240 | SET OF 4 KNICK KNACK TINS DOILEY  | 15.3172 |
| 10 | 22629 | SPACEBOY LUNCH BOX  | 15.2054 |

### 💎 방식 2. 행렬 분해(Matrix Factorization) 추천 (TOP 10)
| 순위 | 상품 코드 | 상품명 | 예측 점수 |
| :--- | :--- | :--- | :--- |
| 1 | 22386 | JUMBO BAG PINK POLKADOT | 105.1160 |
| 2 | 85099F | JUMBO BAG STRAWBERRY | 103.6510 |
| 3 | 22379 | RECYCLING BAG RETROSPOT  | 75.4212 |
| 4 | 22759 | SET OF 3 NOTEBOOKS IN PARCEL | 53.2597 |
| 5 | 22381 | TOY TIDY PINK POLKADOT | 45.6279 |
| 6 | 21232 | STRAWBERRY CERAMIC TRINKET BOX | 45.2057 |
| 7 | 21928 | JUMBO BAG SCANDINAVIAN PAISLEY | 40.8471 |
| 8 | 20725 | LUNCH BAG RED RETROSPOT | 31.9469 |
| 9 | 21231 | SWEETHEART CERAMIC TRINKET BOX | 31.2199 |
| 10 | 22646 | CERAMIC STRAWBERRY CAKE MONEY BANK | 30.4721 |

---

## 📈 추천 기법 비교 및 분석

| 비교 항목 | 아이템 기반 협업 필터링 (Item-based CF) | 행렬 분해 (Matrix Factorization) |
| :--- | :--- | :--- |
| **주요 원리** | 상품 간의 유사도(코사인 유사도 등)를 직접 계산 | 사용자-아이템 행렬의 잠재 요인(Latent Factors)을 추출 |
| **추천 특징** | 유저가 구매했던 상품과 직접적으로 닮은 상품을 추천 | 데이터의 숨겨진 패턴(잠재 성향)을 파악하여 의외의 상품 추천 가능 |
| **해석 가능성** | 'A를 샀으니 이와 유사한 B를 추천' 방식이라 설명이 쉬움 | 차원이 축소된 잠재 공간에서의 연산으로 직관적인 설명이 어려움 |
| **데이터 희소성** | 희소한 데이터에서 유사도 계산 시 노이즈에 취약할 수 있음 | 차원 축소를 통해 누락된 정보(Missing Values)의 예측 능력이 뛰어남 |
| **성능(결과)** | 기존 구매 품목군 내에서의 정확한 추천 위주 | 카테고리를 넘나드는 다양한 추천 및 새로운 트랜드 발견에 유리 |

### 💡 종합 결론
아이템 기반 협업 필터링은 고객이 과거에 선호했던 특정 상품군의 연장선상에서 **안정적인 추천**을 제공하는 반면, 행렬 분해 기법은 고객의 전체적인 구매 패턴에 내재된 **잠재적 취향**을 반영하여 보다 **다양하고 창의적인 추천**을 보여줍니다. 실무에서는 두 방식의 장점을 합치거나 서비스 상황(데이터 양, 실시간성 등)에 맞춰 하이브리드 방식으로 사용하는 경우가 많습니다.
