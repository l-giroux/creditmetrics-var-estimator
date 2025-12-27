import numpy as np

def metric_function(losses, percentile):
    return {
        "Expected Loss": losses.mean(),
        f"VaR_{percentile}": np.percentile(losses, percentile),
        "Std Dev": losses.std()
    }