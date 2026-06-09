# 🤖 AI Real Estate Agent - Test Examples

This document contains sample test cases and outputs used to validate the property recommendation agent.

---

## 📌 Test Case 1: Furnished 2-Bedroom Apartment in Riyadh with Parking

### 📥 Input
```text
I need a furnished 2-bedroom apartment in Riyadh with parking, budget under 7,000 SAR/month
```

### 🔍 Extracted Criteria

| Field | Value |
| :--- | :--- |
| **City** | Riyadh |
| **Property Type** | Apartment |
| **Purpose** | Rent |
| **Maximum Price** | 7,000 SAR |
| **Bedrooms** | 2 |
| **Parking** | Yes |
| **Furnishing** | Furnished |

### 🏆 Top 4 Recommendations

| Rank | Property | Price | Match Score | Key Reason |
| :---: | :--- | :---: | :---: | :--- |
| **1** | Affordable 2-Bedroom | 3,800 SAR | `95%` | Within budget, exactly 2 bedrooms, parking available |
| **2** | Executive Apartment | 7,500 SAR | `60%` | Exactly 2 bedrooms, furnished (over budget by 500 SAR) |
| **3** | Luxury Apartment in Olaya | 8,500 SAR | `45%` | 3 bedrooms (more than 2), furnished (over budget) |
| **4** | Penthouse in Kingdom Tower | 25,000 SAR | `45%` | 4 bedrooms (more than 2), furnished (over budget) |

---

## 📌 Test Case 2: Studio in Jeddah Under 3,000 SAR

### 📥 Input
```text
Looking for a studio in Jeddah under 3,000 SAR
```

### 🔍 Extracted Criteria

| Field | Value |
| :--- | :--- |
| **City** | Jeddah |
| **Property Type** | Studio |
| **Purpose** | Rent |
| **Maximum Price** | 3,000 SAR |
| **Bedrooms** | 0 (auto-detected) |

### 🏆 Top Recommendation

| Rank | Property | Price | Match Score | Key Reason |
| :---: | :--- | :---: | :---: | :--- |
| **1** | Cheapest Studio | 1,800 SAR | `80%` | Within budget and exact studio match |

---

## 📌 Test Case 3: Family Villa with 5 Bedrooms in Riyadh

### 📥 Input
```text
Family villa with 5 bedrooms in Riyadh, budget up to 15,000
```

### 🔍 Extracted Criteria

| Field | Value |
| :--- | :--- |
| **City** | Riyadh |
| **Property Type** | Villa |
| **Purpose** | Rent |
| **Maximum Price** | 15,000 SAR |
| **Bedrooms** | 5 |

### 🏆 Top 3 Recommendations

| Rank | Property | Price | Match Score | Key Reason |
| :---: | :--- | :---: | :---: | :--- |
| **1** | Family Villa in Al Nakheel | 12,000 SAR | `80%` | Within budget, exactly 5 bedrooms |
| **2** | Luxury Villa | 18,000 SAR | `25%` | Exactly 5 bedrooms (over budget by 3,000 SAR) |
| **3** | Diplomatic Quarter Villa | 22,000 SAR | `25%` | Exactly 5 bedrooms (over budget by 7,000 SAR) |

---

## 📌 Test Case 4: Apartment for Sale in Dammam

### 📥 Input
```text
Apartment for sale in Dammam with 2 bedrooms
```

### 🔍 Extracted Criteria

| Field | Value |
| :--- | :--- |
| **City** | Dammam |
| **Property Type** | Apartment |
| **Purpose** | Sale |
| **Bedrooms** | 2 |

> ℹ️ **Note:** Budget is not required for sale properties.

### 🏆 Top Recommendation

| Rank | Property | Price | Match Score | Key Reason |
| :---: | :--- | :---: | :---: | :--- |
| **1** | Downtown Apartment | 480,000 SAR | `45%` | Exactly 2 bedrooms, apartment type, and sale listing |

---

## 📌 Test Case 5: Townhouse with Parking Under 8,000 SAR

### 📥 Input
```text
4-bedroom townhouse with parking, under 8,000 SAR for rent in Jeddah
```

### 🔍 Extracted Criteria

| Field | Value |
| :--- | :--- |
| **City** | Jeddah |
| **Property Type** | Townhouse |
| **Purpose** | Rent |
| **Maximum Price** | 8,000 SAR |
| **Bedrooms** | 4 |
| **Parking** | Yes | phot |

### 🏆 Top Recommendation

| Rank | Property | Price | Match Score | Key Reason |
| :---: | :--- | :---: | :---: | :--- |
| **1** | Townhouse in Al Safa | 9,000 SAR | `40%` | Exactly 4 bedrooms, parking available (over budget by 1,000 SAR) |

> ⚠️ **Note:** The only matching townhouse exceeds the budget by 1,000 SAR. The agent still displays it with an over‑budget warning.

---

## 📊 Test Summary

| Test Case | Query Type | Matches Found | Score Range |
| :---: | :--- | :---: | :---: |
| **Test 1** | Riyadh, 2-bed, furnished apartment | 4 | 45% – 95% |
| **Test 2** | Jeddah studio | 1 | 80% |
| **Test 3** | Riyadh villa, 5 bedrooms | 3 | 25% – 80% |
| **Test 4** | Apartment for sale in Dammam | 1 | 45% |
| **Test 5** | 4‑bed townhouse under 8k in Jeddah | 1 | 40% |

### 📈 Overall Results

| Metric | Value |
| :--- | :---: |
| **Total Test Cases** | 5 |
| **Successful Matches** | 5 |
| **No-Match Cases** | 0 |
| **Success Rate** | `100%` |

---

## 💡 Conclusion
The agent successfully returned relevant property recommendations for all 5 test scenarios. In cases where properties exceeded the budget, the agent clearly indicated the overage while still providing useful options.
