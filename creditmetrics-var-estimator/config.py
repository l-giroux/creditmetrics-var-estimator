import pandas as pd
from dataclasses import dataclass, field
import numpy as np
from scipy.stats import norm

@dataclass
class CreditMetricsConfig:
    ratings: list
    probability_table: pd.DataFrame
    forward_rates: pd.DataFrame
    bond_seniorities: dict
    correlation_matrix: np.ndarray
    simulations: int
    VaR_level: float
    seed: int
    assert_inputs: bool

    discount_table: pd.DataFrame = field(init=False)
    transition_table: pd.DataFrame = field(init=False)
    dratings: list = field(init=False)
    rating_map: list = field(init=False)

    def __post_init__(self):
        self.forward_rates.index = self.ratings
        self.probability_table.index = self.ratings
        self.forward_rates.loc["Default"] = 0

        self.dratings = np.array(self.ratings + ["Default"])

        self.rating_map = {value: i for i, value in enumerate(self.dratings)}

        self.discount_table = pd.DataFrame((1+self.forward_rates/100)**(-np.array(self.forward_rates.columns, dtype=float)), index = self.dratings)

        self.transition_table = pd.DataFrame(norm.ppf(((np.flip(np.cumsum(np.flip(self.probability_table.values, axis=1),axis=1), axis=1))/100), 0, 1), index = self.ratings, columns = self.dratings)


def validate_config(config):
    #probabilities sum
    assert np.allclose(config.probability_table.sum(axis=1), 100)

    #correlations
    corr = np.array(config.correlation_matrix)
    assert corr.shape[0] == corr.shape[1]
    assert np.allclose(np.diag(corr), 1.0)
    assert np.all(np.linalg.eigvals(corr) > 0)

    #simulation parameters
    assert config.simulations > 0
    assert 0 < config.VaR_level < 100