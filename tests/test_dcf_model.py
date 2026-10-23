import pytest

def test_fcff_conversion():
    """Verify Unlevered Free Cash Flow (FCFF) calculation logic."""
    ebit = 1200.0
    tax_rate = 0.25
    depreciation = 180.0
    capex = 250.0
    nwc_change = 40.0
    
    nopat = ebit * (1 - tax_rate)  # 900.0
    fcff = nopat + depreciation - capex - nwc_change  # 900 + 180 - 250 - 40 = 790.0
    
    assert pytest.approx(fcff, 0.01) == 790.0

def test_wacc_cost_of_debt():
    """Verify after-tax cost of debt component in WACC."""
    pre_tax_cost_of_debt = 0.06
    tax_rate = 0.25
    
    after_tax_cost = pre_tax_cost_of_debt * (1 - tax_rate)
    
    assert pytest.approx(after_tax_cost, 0.0001) == 0.045
