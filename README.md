## CreditMetrics-Type Portfolio VaR Estimator

This project is an educational implementation of the CreditMetrics framework for estimating portfolio credit risk.


## Project Overview

The project estimates the value-at-risk of a portfolio composed of corporate bonds by replicating the CreditMetrics program structure. Losses are derived from bond rating migrations, which affect their discount rates and therefore their present value. Because bond credit risks are correlated, a multivariate normal distribution is used to simulate bond rating migrations.

## Methodology

- Bond values are recalculated based on simulated rating outcomes
- Rating transitions follow a given migration matrix
- Defaulted bonds are assigned a recovery rate based on bond seniority
- Portfolio VaR, expected loss, and volatility are computed from the simulated loss distribution

## Core Functions

**Bond valuation**
The function values bonds based on their face value, coupon rate, time to maturity, and rating. The forward rates corresponding to year and rating are used to discount coupons and face values. In the event of a default, a non-discounted recovery amount based on bond seniority is returned.

**Rating migration**
The simulated multivariate normal draws are compared to the bond probability transition matrix, which is converted to Z-values using a copula transformation. If simulated values cross the transition threshold, the bond's rating changes accordingly. The function returns the new bond ratings.

**Simulation**
The function simulates a predetermined number of multivariate normal draws for the rating function. The draws are based on a given bond correlation matrix. Losses are calculated with the bond valuation and rating migration functions, and aggregated into a portfolio loss distribution.

## Inputs

- Bond characteristics (face value, coupon rate, maturity, rating, seniority)
- Rating list (AAA, AA, A, ... , CCC)
- Forward rate matrix
- Bond rating transition matrix
- Bond seniority list
- VaR confidence level (e.g. 99%)
- Number of simulations

*All rates, probabilities, and VaR levels should be expressed as percentages rather than decimals.*

## Outputs

- Portfolio value-at-risk
- Expected loss
- Portfolio standard deviation

**Example output**

    Expected Loss: 2.3587
    VaR_99.9: 29.3837
    Std Dev: 7.2984

## Assumptions
- Credit rating transitions follow a first-order Markov process.
- Rating transitions and forward rates are stationary over the simulation horizon.
- Bond seniority is fixed over the simulation horizon.
- Rating migrations are modeled over a fixed one-year horizon.
- Credit risk dependence is modeled using a multivariate normal distribution with a fixed correlation matrix.

*Disclaimer: This implementation is intended for educational purposes only and does not constitute a production risk model.*