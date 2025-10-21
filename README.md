# yahoo-ff-analyitcs

A comprehensive data analytics platform built on Google Cloud Platform (GCP) to analyze fantasy football performance, league trends, and decision-making patterns across multiple seasons using event-based data models.

## Project Overview

This project demonstrates end-to-end data engineering and business intelligence skills by:

- Extracting fantasy sports data from Yahoo Fantasy API
- Building scalable ETL pipelines using Python and GCP
- Implementing GA4-style event-based data models in BigQuery
- Creating interactive dashboards in Looker Studio for actionable insights

## Architecture

```
Yahoo Fantasy API → Python ETL → BigQuery → Looker Studio
                     (Pandas)    (Data Warehouse)  (BI Layer)
```

**Tech Stack:**

- **Data Source:** Yahoo Fantasy Sports API (OAuth 2.0)
- **ETL/Processing:** Python, Pandas
- **Data Warehouse:** Google BigQuery (partitioned tables, SQL views)
- **Visualization:** Google Looker Studio
- **Cloud Platform:** Google Cloud Platform (GCP)

## Dashboard Pages

### Page 1: Personal Performance Analysis

![Personal Performance Dashboard](My_Team_AnalyticsP1.png)

**Key Insights:**

- **Season Record Scorecards:** Current 2025 season performance (4-2 record, 842.22 total points)
- **Performance Trends:** Win/loss trends and total scoring across 3 seasons (2023-2025)
- **League Standing Evolution:** Ranking progression showing consistent 9-8 records in 2023-2024, currently tied for 1st in 2025
- **Win Percentage Analysis:** 52.9% win rate showing steady improvement to 66.7% in 2025 (partial season)

**Business Value:** Tracks personal performance metrics over time to identify strengths, weaknesses, and strategic improvements in roster management and draft decisions.

---

### Page 2: League Insights & Competitive Analysis

![League Analysis Dashboard](League_AnalyticsP2.png)

**Key Insights:**

- **2025 Season Standings:** Real-time league rankings with 4-way tie for 1st place (4-2 records)
- **Roster Activity by Team:** Waiver wire and transaction analysis showing most active managers (300+ moves by top teams)
- **League Competitiveness:** Score variance analysis revealing 2024 was the most competitive season (highest variance = closer matchups)
- **Activity Correlation:** Identifies relationship between roster moves and winning records

**Business Value:** Provides league-wide competitive intelligence to understand if active roster management (waiver pickups, trades)
