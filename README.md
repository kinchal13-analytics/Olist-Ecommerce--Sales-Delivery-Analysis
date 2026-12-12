## Olist Brazilian E-Commerce Analytics Dashboard (Python & Power BI)

## Project overview
An interactive, 3-page Power BI analytics dashboard built on the Olist Brazilian E-Commerce Public Dataset (2016–2018). The project explores customer acquisition, geographic reach, revenue performance, product category trends, seller distribution, and customer satisfaction.

## Dashboard Structure & Key Metrics


Page 1: Overview — Customer Acquisition & Geographic Reach

https://1drv.ms/i/c/b0dc47a87e09cd82/IQBKuzLoL3Y3TKhv4VObfuH1AWyOxZtCUPpGY0mu-KEe63k?e=NdsRBi


page 2: Revenue & Products — Sales & Category Performance

https://1drv.ms/i/c/b0dc47a87e09cd82/IQCMUpQscnbuQo74CWTikAl2AbEZ9omZPiXUcVuY4NudFGo?e=ugjWLQ

Page 3: Review & Sellers — Customer Satisfaction & Seller Performance

https://1drv.ms/i/c/b0dc47a87e09cd82/IQAarv81YgRIRpOAeRuectK2AQ2Fe6rIZcra0fIv0bIvJLQ?e=YrKOyh
 
## Key Business Insights

## Key Business Insights

1. **Geographic concentration:** São Paulo leads with R$5.96M (about 37% of R$16M revenue) and 42K customers. Together, SP, RJ and MG account for about 62% of revenue.

2. **Payment behaviour:** Credit cards account for 75.24% of payments, followed by boleto (19.46%), voucher (3.8%) and debit card (1.5%). Single-installment payments are the most common.

3. **Top categories:** Health & Beauty (about R$1.26M), Watches & Gifts (about R$1.2M) and Bed, Bath & Table (about R$1.04M) generate the most revenue.

4. **Freight cost:** Total freight is R$2.25M. Several furniture categories have high freight relative to their price, so their logistics costs are worth reviewing.

5. **Customer satisfaction:** The average review score is 4.09. About 77% of reviews are 4 or 5 stars, while about 15% are 1 or 2 stars.

6. **Cross-selling opportunity:** Roughly 9 in 10 orders contain a single item, suggesting scope for product bundles and recommendations.

7. **Seller base:** The marketplace has 3,095 sellers, and São Paulo city leads seller revenue with about R$0.42M.

## Tools & Methodology

• Data Cleaning & Preparation: Python (Google Colab) for handling missing values, standardizing timestamps, and preparing multi-table relational datasets.
• Data Modeling: Star-schema relationship modeling in Power BI connecting orders, customers, payments, order_items, products, sellers, and reviews.
• Visualization & UI Design: Custom dark-mode navigation sidebar, KPI summary cards, dynamic cross-filtering, and year slicers (2016–2018).
