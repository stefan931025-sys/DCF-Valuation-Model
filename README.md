# DCF Valuation Model

[![DCF Valuation Model CI](https://img.shields.io/badge/build-passing-brightgreen)](https://github.com/tshepokotelo95-commits/DCF-Valuation-Model)
[![Python Version](https://img.shields.io/badge/python-3.10-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Valuation & Modeling: Engineered a comprehensive 3-Statement Operating Model and derived an equity valuation using DCF methodology. Conducted Sensitivity Analysis to quantify downside risk and determine a 25% margin of safety for M&A scenarios[span_5](start_span)[span_5](end_span).

---

## Valuation Architecture & Capital Structure Modeling

A dynamic, transparent corporate finance environment built to evaluate corporate capital structures, project multi-scenario cash flow conversions, and determine intrinsic asset value[span_6](start_span)[span_6](end_span).

### 1. Free Cash Flow (FCF) Conversion Loops
The model bypasses standard accounting net income to isolate true economic reality by engineering a rigorous Unlevered Free Cash Flow ($\text{FCFF}$) pipeline[span_7](start_span)[span_7](end_span):
* **NOPAT:** EBIT adjusted for structural tax rates to calculate baseline operating profitability[span_8](start_span)[span_8](end_span).
* **Working Capital Dynamics:** Integrates Net Working Capital adjustments, tracking operational liquidity conversion efficiency[span_9](start_span)[span_9](end_span).
* **Capital Discipline:** Factors in Capital Expenditures ($\text{CapEx}$) required to sustain structural revenue growth layers[span_10](start_span)[span_10](end_span).

### 2. Multi-Scenario Sensitivity Stress Testing
To insulate the valuation thesis against macro shocks, the model incorporates dynamic sensitivity grids[span_11](start_span)[span_11](end_span):
* **WACC & Terminal Growth Matrix:** Cross-references varying Weighted Average Cost of Capital parameters against terminal growth rates to establish a robust margin-of-safety range[span_12](start_span)[span_12](end_span).
* **Revenue Degradation Models:** Simulates margin compression cycles to track structural cash flow persistence under downside economic scenarios[span_13](start_span)[span_13](end_span).

---

## Mathematical Specifications

### 1. Unlevered Free Cash Flow ($\text{FCFF}$)
$$\text{FCFF} = \text{EBIT}(1 - T_c) + \text{D\&A} - \Delta\text{NWC} - \text{CapEx}$$

### 2. Enterprise Value & Gordon Growth Terminal Value
$$\text{EV} = \sum_{t=1}^{n} \frac{\text{FCFF}_t}{(1 + \text{WACC})^t} + \frac{\text{FCFF}_n (1 + g)}{(\text{WACC} - g)(1 + \text{WACC})^n}$$

---

## System Architecture & Data Flow

```text
+-----------------------------------------------------------------------------------+
|                     3-STATEMENT FINANCIALS & DRIVER ASSUMPTIONS                   |
|        (Income Statements, Balance Sheets, Cash Flows, & Tax Schedules)           |
+-----------------------------------------------------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
|                      FCFF CONVERSION & WACC VALUATION ENGINE                      |
|  * NOPAT & Working Capital Adjustment Loops    * Dynamic WACC & Cost of Capital   |
|  * Gordon Growth Terminal Value Solver         * Equity-to-Enterprise Bridge      |
+-----------------------------------------------------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
|                        SENSITIVITY & STRESS TESTING DESK                          |
|           (WACC vs. Growth Matrices, Margin Compression, & M&A Scenarios)         |
+-----------------------------------------------------------------------------------+
