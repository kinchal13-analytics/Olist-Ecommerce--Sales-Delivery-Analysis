## Olist Brazilian E-Commerce Analytics Dashboard (Python & Power BI)

## Project overview
An interactive, 3-page Power BI analytics dashboard built on the Olist Brazilian E-Commerce Public Dataset (2016–2018). The project explores customer acquisition, geographic reach, revenue performance, product category trends, seller distribution, and customer satisfaction.

## Dashboard Structure & Key Metrics


Page 1: Overview — Customer Acquisition & Geographic Reach

• KPIs: 16M Total Revenue | 99K Total Orders | 160.99 Average Order Value (AOV) | 96.096K Unique Customers
• Visuals: Monthly Customer Trend, Payment Installments Distribution, Leading States by Customer Base, Customer Geographic Map, and Orders by Payment Type.

Page 2: Revenue & Products — Sales & Category Performance

• KPIs: 2.25M Total Freight Cost | 120.65 Average Product Price | 32.951K Unique Products | 74 Product Categories
• Visuals: Monthly Revenue Trend, Top 10 Product Categories by Revenue, Total Payment by State (Treemap), and Price vs. Freight Value by Category.

Page 3: Review & Sellers — Customer Satisfaction & Seller Performance

• KPIs: 4.09 / 5 Average Review Score | 98.114K Total Reviews | 113K Total Items Sold | 3.095K Active Sellers
• Visuals: Customer Review Score Distribution, Monthly Review Trend, Single-Item vs. Multi-Item Orders, and Top Seller Cities by Revenue.

## Key Business Insights

1. Strong Geographic Concentration (80/20 Rule):
	• São Paulo (SP) dominates the marketplace, generating 5.98M in revenue and accounting for over 42K unique customers, followed by Rio de Janeiro (RJ) (2.13M) and Minas Gerais (MG).
	• Seller supply is equally concentrated in São Paulo, driving the highest merchant revenue (0.42M+ in São Paulo city alone).
2. Seasonal Peaks & Q2–Q3 Momentum:
	• Customer acquisition and revenue peak strongly between May and August (crossing 1.7M+ monthly revenue and 10K+ monthly new customers), before dipping in September and rebounding during the Q4 holiday season.
3. Payment Behavior & EMI Reliance:
	• Credit Cards are the dominant payment method, with a significant share of shoppers splitting purchases into 2 to 10 installments (EMI), showing that flexible financing drives higher-ticket conversions.
4. Top Revenue-Generating Product Categories:
	• Health & Beauty (beleza_saude), Watches & Gifts (relogios_presentes), and Bed Bath Table (cama_mesa_banho) lead overall sales, generating over 1.2M–1.4M each.
5. High Overall Satisfaction with Polarized Complaints:
	• Customers rated the platform 4.09 out of 5, with 57.82% (56.73K) giving 5-star reviews and 19.32% giving 4-star reviews. However, 11.47% (11.25K) left 1-star ratings—indicating polarized dissatisfaction typically linked to fulfillment or delivery delays.
6. Cross-Selling Opportunity (Single-Item Orders):
	• Roughly 90K orders consist of a single item, highlighting a major opportunity to increase Average Order Value (AOV) through product bundling and "Frequently Bought Together" recommendations.

## Tools & Methodology

• Data Cleaning & Preparation: Python (Google Colab) for handling missing values, standardizing timestamps, and preparing multi-table relational datasets.
• Data Modeling: Star-schema relationship modeling in Power BI connecting orders, customers, payments, order_items, products, sellers, and reviews.
• Visualization & UI Design: Custom dark-mode navigation sidebar, KPI summary cards, dynamic cross-filtering, and year slicers (2016–2018).
