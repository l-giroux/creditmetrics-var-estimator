from creditmetrics.config import CreditMetricsConfig
from creditmetrics.main import main
import pandas as pd
import numpy as np

config = CreditMetricsConfig(
    ratings=["AAA", "AA", "A", "BBB", "BB", "B", "CCC"],
    probability_table=pd.DataFrame({
    "AAA": [92.0, 1.5, 0.3, 0.1, 0.05, 0.02, 0.0],
    "AA": [7.0, 91.0, 2.5, 0.8, 0.2, 0.1, 0.05],
    "A": [0.7, 6.0, 88.0, 4.5, 1.2, 0.4, 0.2],
    "BBB": [0.2, 1.0, 7.5, 85.0, 6.5, 1.8, 0.6],
    "BB": [0.05, 0.3, 1.0, 7.0, 78.0, 7.5, 2.0],
    "B": [0.03, 0.1, 0.4, 1.8, 10.0, 75.0, 6.0],
    "CCC": [0.01, 0.05, 0.2, 0.5, 2.5, 10.0, 65.0],
    "Default": [0.01, 0.05, 0.1, 0.3, 1.55, 5.18, 26.15],
}),
    forward_rates=pd.DataFrame({
    "1": [2.2, 2.5, 2.9, 3.6, 5.2, 7.5, 11.0],
    "2": [2.4, 2.8, 3.2, 4.0, 5.8, 8.2, 12.0],
    "3": [2.7, 3.1, 3.6, 4.5, 6.5, 9.0, 13.0],
    "4": [3.0, 3.5, 4.0, 5.0, 7.2, 10.0, 14.0],
    "5": [3.3, 3.9, 4.5, 5.6, 8.0, 11.0, 15.0],
}),
    bond_seniorities={"SS": 70, "SU": 65, "SSUB": 60, "SUB": 40, "JSUB": 20},
    correlation_matrix=([
    [1,0.2,0.3,0.4],
    [0.2,1,0.4,0.3],
    [0.3,0.4,1,0.15],
    [0.4,0.3,0.15,1]
]),
    simulations=100000,
    VaR_level=99.9,
    seed=99,
    assert_inputs=True
)

main(face=[120,110,100,90], 
     coupon_rate=[2,3,4,6], 
     t=[2,3,4,5], 
     rating=["AA", "BB", "CCC", "A"], 
     seniority=["JSUB", "SSUB", "SUB", "SSUB"], 
     config=config)
