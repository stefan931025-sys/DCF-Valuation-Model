# DCF Valuation Model

![CI Workflow](https://github.com/stefan931025-sys/DCF-Valuation-Model/actions/workflows/ci.yml/badge.svg)
![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

Valuation & Modeling: Engineered a comprehensive 3-Statement Operating Model and derived an equity valuation using DCF methodology. Conducted Sensitivity Analysis to quantify downside risk and determine a 25% margin of safety for M&A scenarios[span_1](start_span)[span_1](end_span)[span_2](start_span)[span_2](end_span).

## 🚀 Valuation Architecture & Capital Structure Modeling

A dynamic, transparent corporate finance environment built to evaluate corporate capital structures, project multi-scenario cash flow conversions, and determine intrinsic asset values[span_3](start_span)[span_3](end_span)[span_4](start_span)[span_4](end_span).

### 1. Free Cash Flow (FCF) Conversion Loops
The model bypasses standard accounting net income to isolate true economic reality by engineering a rigorous Unlevered Free Cash Flow (FCFF) pipeline[span_5](start_span)[span_5](end_span)[span_6](start_span)[span_6](end_span):
* **NOPAT:** EBIT adjusted for structural tax rates to calculate baseline operating profitability[span_7](start_span)[span_7](end_span)[span_8](start_span)[span_8](end_span).
* **Working Capital Dynamics:** Integrates Net Working Capital adjustments, tracking operational liquidity conversion efficiency[span_9](start_span)[span_9](end_span)[span_10](start_span)[span_10](end_span).
* **Capital Discipline:** Factors in Capital Expenditures (CapEx) required to sustain structural revenue growth layers[span_11](start_span)[span_11](end_span)[span_12](start_span)[span_12](end_span).

### 2. Multi-Scenario Sensitivity Stress Testing
To insulate the valuation thesis against macro shocks, the model incorporates dynamic sensitivity grids[span_13](start_span)[span_13](end_span)[span_14](start_span)[span_14](end_span):
* **WACC & Terminal Growth Matrix:** Cross-references varying Weighted Average Cost of Capital parameters against terminal growth rates to establish a robust margin-of-safety ranges[span_15](start_span)[span_15](end_span)[span_16](start_span)[span_16](end_span).
* **Revenue Degradation Models:** Simulates margin compression cycles to track structural cash flow persistence under downside economic scenarios[span_17](start_span)[span_17](end_span)[span_18](start_span)[span_18](end_span).

---

## 📊 Mathematical Specifications

### 1. Unlevered Free Cash Flow (FCFF)

$$\text{FCFF} = \text{EBIT}(1 - T_c) + \text{D\&A} - \Delta\text{NWC} - \text{CapEx}$$

### 2. Enterprise Value & Gordon Growth Terminal Value

$$\text{EV} = \sum_{t=1}^{5} \frac{\text{FCFF}_t}{(1 + \text{WACC})^t} + \frac{\text{FCFF}_5 (1 + g)}{(\text{WACC} - g)(1 + \text{WACC})^5}$$

---

## 📁 Repository Structure

```text
DCF-Valuation-Model/
├── .devcontainer/             # Devcontainer configuration for Codespaces[span_19](start_span)[span_19](end_span)[span_20](start_span)[span_20](end_span)
├── .github/
│   └── workflows/
│       └── ci.yml             # GitHub Actions automated test workflow[span_21](start_span)[span_21](end_span)[span_22](start_span)[span_22](end_span)
├── core/
│   └── wacc_calculator.py     # WACC, FCFF, and valuation engine modules[span_23](start_span)[span_23](end_span)[span_24](start_span)[span_24](end_span)
├── tests/
│   └── test_dcf_model.py      # Automated pytest suite[span_25](start_span)[span_25](end_span)[span_26](start_span)[span_26](end_span)
├── main.py                    # Main execution pipeline script[span_27](start_span)[span_27](end_span)[span_28](start_span)[span_28](end_span)
├── repo_auditor.py            # Static AST analysis governance tool[span_29](start_span)[span_29](end_span)[span_30](start_span)[span_30](end_span)
├── requirements.txt           # Python dependencies[span_31](start_span)[span_31](end_span)[span_32](start_span)[span_32](end_span)
└── README.md                  # System documentation[span_33](start_span)[span_33](end_span)[span_34](start_span)[span_34](end_span)
