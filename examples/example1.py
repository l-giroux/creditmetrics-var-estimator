from creditmetrics.config import CreditMetricsConfig
from creditmetrics.main import main
import pandas as pd

config = CreditMetricsConfig(
    ratings=["AAA", "A", "BBB", "B", "CCC"],
    probability_table=pd.DataFrame({
    "AAA": [90.8, 0.09, 0.2, 0, 0.22],
    "A": [9.01, 93.32, 6.28, 0.36, 0.21],
    "BBB": [0.06, 5.52, 86.93, 0.43, 1.3],
    "B": [0.12, 1, 5.29, 89.94, 13.62],
    "CCC": [0.01, 0.01, 1.12, 4.07, 64.86],
    "Default" : [0, 0.06, 0.18, 5.2, 19.79],
}),
    forward_rates=pd.DataFrame({
    "1": [3.4, 3.6, 4.21, 8.75, 14.25],
    "2": [3.8, 4.55, 5.89, 9.22, 15.65],
    "3": [4.21, 5.19, 6.24, 10.52, 16.88],
    "4": [5.13, 5.9, 6.99, 11.25, 17.99],
    "5": [5.99, 7.58, 8.52, 12.33, 18.15]
}),
    bond_seniorities={"SS": 70, "SU": 65, "SSUB": 60, "SUB": 40, "JSUB": 20},
    correlation_matrix=([
    [1,0.2,0.3],
    [0.2,1,0.4],
    [0.3,0.4,1]
]),
    simulations=100000,
    VaR_level=99.9,
    seed=99,
    assert_inputs=True
)

main(face=[100,110,120], 
     coupon_rate=[2,3,4], 
     t=[2,3,4], 
     rating=["A", "BBB", "CCC"], 
     seniority=["JSUB", "SSUB", "SUB"], 
     config=config)
