import numpy as np

def bond_value(face, coupon_rate, t, rating, seniority, config):
    
    #convert items to numpy
    DiscountTable = config.discount_table.to_numpy()
    face = (np.array(face))[:, None]
    coupon_rate = np.array(coupon_rate)
    rating = np.array(rating)
    t = np.array(t)

    #default row + mask
    DiscountTable = np.column_stack([DiscountTable, np.full(DiscountTable.shape[0], 0)])
    default_mask = (rating.T == "Default").astype(int)
    
    #recovered amount
    default_pv = np.array(face.T * default_mask * (np.vectorize(config.bond_seniorities.get))(seniority)/100)

    #coupon array
    C = face.T * coupon_rate/100 * (1 - default_mask)

    #rating index map
    rating_i = np.vectorize(config.rating_map.get)(rating)

    #creating filtered discount rate matrix
    DiscMatrix = DiscountTable[rating_i]
    #time mask
    cols = np.arange(DiscMatrix.shape[1])
    time_mask = cols > (t-2)[:, None]
    DiscMatrix[time_mask] = 0

    #total coupons
    PV_Coupons = C * (DiscMatrix.sum(axis = 1) + 1)

    #adding pv of face value
    last_t = DiscMatrix[np.arange(DiscMatrix.shape[0]), (t-2)]

    PV = face.T * last_t * (1 - default_mask) + PV_Coupons + default_pv

    return PV