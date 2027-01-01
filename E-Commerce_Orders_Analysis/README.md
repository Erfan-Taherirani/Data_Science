![E-Commerce Orders Analysis](figures/project-banner.png)

# E-Commerce Orders Analysis

An end-to-end data analytics project that transforms e-commerce transaction data into business insights through data quality assessment, Python-based data preparation, dimensional modeling, financial analysis, and Power BI reporting.

- **Author:** [Erfan Taherirani](https://www.linkedin.com/in/erfan-taherirani/)
- **Status:** In active development

## Dashboard portfolio

### Overall Financial Health Performance

An executive dashboard designed to help managers monitor financial performance, identify profitability trends, and investigate periods of underperformance.

**Business questions:** How is the business performing? How are revenue, estimated profit and order demand evolving? What explains changes in financial performance?

- **Financial Health Overview**
  
![Financial Health Overview](snapshots/financial_health_overview.png)

- **Monthly Financial Detail Tooltip**
 
![Monthly Financial Detail Tooltip](snapshots/monthly_financial_tooltip.png)

- **Monthly Financial Detail Drill Through**

![Monthly Financial Detail Drill Through](snapshots/monthly_financial_detail_drill_through.png)

- [Watch the dashboard walkthrough Video (Youtube)](https://youtu.be/ipoo0JcSFJI)
- [Watch the dashboard walkthrough Video (Aparat)](https://aparat.com/v/dvef7x8)

| Explore the analysis | Resource |
| --- | --- |
| Interactive dashboard source | [Power BI project (.pbip)](powerbi/e-commerce_orders_analysis.pbip) |
| Business analysis | [English report (PDF)](reports/Overall%20Financial%20Health%20Analysis%20-%20Eng.pdf) · [Persian report (PDF)](reports/Overall%20Financial%20Health%20Analysis%20-%20Farsi.pdf) |
| Supporting visuals | [Net profit margin](snapshots/estimated%20net%20profit%20margin.png) · [Calendar-adjusted demand](snapshots/calendar-adjusted%20demand%20analysis.png) · [Revenue change drivers](snapshots/divers%20of%20net%20revenue%20change.png) |
| Technical implementation | [Report definition](powerbi/e-commerce_orders_analysis.Report/) · [Semantic model](powerbi/e-commerce_orders_analysis.SemanticModel/) |

<!-- Repeat this dashboard subsection for future completed dashboards. -->

## Financial performance highlights

Data covers January 1, 2024 to August 30, 2026; 2026 is a partial year. The analysis uses four related data entities: customers, orders, order items, and products.

| KPI | Financial analysis period |
| --- | ---: |
| Net revenue | $3.61M |
| Estimated net profit | $319.3K |
| Estimated net profit margin | 8.84% |
| Average order value | $98.41 |
| Order qualification rate | 74.75% |

**Key insight:** From 2024 to 2025, net revenue decreased by 0.31% and estimated net profit decreased by 2.79%, despite a 0.14% increase in total orders. Order growth alone was therefore not a reliable indicator of financial improvement.

The financial analysis counts delivered and shipped orders as qualified orders for the net-revenue and order-performance calculations. Estimated profitability uses modeled operating expenses (43.5% of net revenue before shipping recovery) and a 21% modeled income tax rate; interest expense is excluded. These estimates are not audited financial results.

## Project workflow

| Stage | Scope |
| --- | --- |
| Data understanding & quality | Business questions, data dictionary, profiling, missing values, inconsistencies and duplicate detection |
| Data preparation | Data cleaning, deterministic imputation, validation and reusable Python functions |
| Data modeling | SQL Server dimensional modeling and Power BI semantic model |
| Business analysis | Sales, customer segments, channels, discounts, financial health and time-series performance |
| Communication | Power BI dashboards, supporting visualizations and bilingual business reports |

Earlier data-quality and sales analyses are documented in the repository. Financial KPIs shown above follow the later financial analysis definitions rather than the earlier sales baseline.

## Repository structure

| Path | Contents |
| --- | --- |
| [data/](data/) | Source data and analytical data exports |
| [notebooks/](notebooks/) | Data preparation, analysis and visualization notebooks |
| [docs/](docs/) | Business questions, methodology and technical documentation |
| [figures/](figures/) | Exported analytical charts |
| [snapshots/](snapshots/) | Supporting financial analysis images |
| [powerbi/](powerbi/) | PBIP project, report definitions and semantic model |
| [reports/](reports/) | Business analysis reports in English and Persian |
| [src/](src/) · [utils/](utils/) | Reusable Python analysis and data-quality utilities |

**Tools:** Python (pandas, NumPy, Matplotlib, Seaborn) · SQL Server / T-SQL · Power BI / DAX / TMDL · Jupyter · Git

## Reproduce or inspect the project

Clone the repository and navigate to the project folder:

```bash
git clone https://github.com/Erfan-Taherirani/Data_Science.git
cd Data_Science/E-Commerce_Orders_Analysis
pip install -r requirements.txt
```

Explore the analysis notebooks in [notebooks/](notebooks/).

To open the dashboard locally, use a compatible version of Power BI Desktop and open [e-commerce_orders_analysis.pbip](powerbi/e-commerce_orders_analysis.pbip). Keep both the `.Report` and `.SemanticModel` directories alongside the project file. Update data-source connections to your local environment and refresh the model if required.

The project files allow inspection of the report and semantic model; data access and configuration may be required to reproduce the results.

## Next steps

- Add dashboard screenshots and a short video walkthrough.
- Extend the portfolio with customer, product and operational analyses.
- Continue refining data-model validation and documenting reproducibility.

<!-- Maintainer: reconcile the earlier README's order count (49,093) against the later financial analysis (49,105), verify whether the older discount-rate dimension mapping issue remains unresolved, and confirm data-source refresh instructions before claiming full reproducibility. -->

## Contact

- [LinkedIn](https://www.linkedin.com/in/erfan-taherirani/)
- [GitHub](https://github.com/Erfan-Taherirani)
