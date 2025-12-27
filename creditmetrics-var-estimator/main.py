from creditmetrics.config import CreditMetricsConfig, validate_config
from creditmetrics.simulation import loss_simulation
from creditmetrics.metrics import metric_function
from creditmetrics.plot import plot_loss
import numpy as np


def main(face, coupon_rate, t, rating, seniority, config:CreditMetricsConfig):
    #input assertions
    if config.assert_inputs == True:
        corr = np.array(config.correlation_matrix)
        assert len(face) == len(coupon_rate) == len(t) == len(rating) == len(corr) == corr.shape[1]
        assert np.all(np.array(face) > 0)
        assert np.all((np.array(coupon_rate) > 0) & (np.array(coupon_rate) < 100))
        assert np.all(len(config.forward_rates) > np.array(t))
        assert np.all(np.isin(np.array(rating), config.ratings))
        assert np.all(np.isin(np.array(seniority), list(config.bond_seniorities.keys())))

    #config assertions
    validate_config(config)

    losses = loss_simulation(face, coupon_rate, t, rating, seniority, config)

    metrics = metric_function(losses, config.VaR_level)

    for name, value in metrics.items():
        print(f"{name}: {value:.4f}")

    plot_loss(losses, config.VaR_level)