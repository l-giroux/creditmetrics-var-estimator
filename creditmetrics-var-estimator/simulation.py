import numpy as np
from tqdm import tqdm
from creditmetrics.valuation import bond_value
from creditmetrics.ratings import find_rating

def loss_simulation(face, coupon_rate, t, rating, seniority, config):
    #set seed
    np.random.seed(config.seed)

    #current bond value
    bond_val = bond_value(face, coupon_rate, t, rating, seniority, config)

    #portfolio weights
    face = np.array(face)
    w = face/face.sum()

    #convert corr matrix to np.array
    corr_matrix = np.array(config.correlation_matrix)
    losses = np.zeros(config.simulations)

    #pulls
    L = np.linalg.cholesky(corr_matrix)
    Z = np.random.randn(config.simulations, len(face))
    draws = Z @ L.T

    #new simulated rating based on random pulls
    new_rating = find_rating(rating, draws, config)

    #new bond value based on new rating (linear)
    for i in tqdm(range(config.simulations), desc="Simulating..."):
        new_bond_val = bond_value(face, coupon_rate, t, new_rating[i], seniority, config)
        losses[i] = ((bond_val - new_bond_val) * w).sum()
    
    return losses