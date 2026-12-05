# DCF Valuation Model

![DCF Valuation Model CI](https://github.com/stefan931025-sys/DCF-Valuation-Model/actions/workflows/ci.yml/badge.svg)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![License MIT](https://img.shields.io/badge/License-MIT-green.svg)

Valuation & Modeling: Engineered a comprehensive 3-Statement Operating Model and derived an equity valuation using DCF methodology. Conducted Sensitivity Analysis to quantify downside risk and determine a 25% margin of safety for M&A scenarios.

---

## Valuation Architecture & Capital Structure Modeling

A dynamic, transparent corporate finance environment built to evaluate corporate capital structures, project multi-scenario cash flow conversions, and determine intrinsic asset values.

### 1. Free Cash Flow (FCF) Conversion Loops

The model bypasses standard accounting net income to isolate true economic reality by engineering a rigorous Unlevered Free Cash Flow (FCFF) pipeline:

* **NOPAT:** EBIT adjusted for structural tax rates to calculate baseline operating profitability.
* **Working Capital Dynamics:** Integrates Net Working Capital adjustments, tracking operational liquidity conversion efficiency.
* **Capital Discipline:** Factors in Capital Expenditures (CapEx) required to sustain structural revenue growth layers.

### 2. Multi-Scenario Sensitivity Stress Testing

To insulate the valuation thesis against macro shocks, the model incorporates dynamic sensitivity grids:

* **WACC & Terminal Growth Matrix:** Cross-references varying Weighted Average Cost of Capital parameters against terminal growth rates to establish a robust margin-of-safety ranges.
* **Revenue Degradation Models:** Simulates margin compression cycles to track structural cash flow persistence under downside economic scenarios.

---

## Mathematical Specifications

### 1. Unlevered Free Cash Flow (FCFF)

$$\text{FCFF} = \text{EBIT}(1 - T_c) + \text{DA} - \Delta\text{NWC} - \text{CapEx}$$

### 2. Enterprise Value & Gordon Growth Terminal Value

$$\text{EV} = \sum_{t=1}^{5} \frac{\text{FCFF}_t}{(1 + \text{WACC})^t} + \frac{\text{FCFF}_5(1 + g)}{(\text{WACC} - g)(1 + \text{WACC})^5}$$

---

## Repository Structure

```text
DCF-Valuation-Model/
├── .devcontainer/           # Devcontainer configuration for Codespaces
├── .github/
│   └── workflows/
│       └── ci.yml           # GitHub Actions automated test workflow
├── src/
│   └── wacc_calculator.py   # WACC & DCF valuation calculations
├── tests/
│   └── test_dcf_model.py    # Automated pytest suite
├── README.md                # System documentation
└── repo_auditor.py          # Static AST analysis governance tool
