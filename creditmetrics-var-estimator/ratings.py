import numpy as np

def find_rating(current_rating, draws, config):
    #rating index and transition table conversion
    rating_i = np.vectorize(config.rating_map.get)(current_rating)
    TTable = (config.transition_table).to_numpy()

    rows = TTable[rating_i]

    draws = np.asarray(draws)

    mask = rows[None, :, :] > draws[:, :, None]

    col_idx = np.where(mask, np.arange(mask.shape[2]), -1)
    last_idx = col_idx.max(axis=2)

    result = np.full(last_idx.shape, "Default", dtype = object)
    valid = last_idx != -1
    result[valid] = config.dratings[last_idx[valid]]

    return result