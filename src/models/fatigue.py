"""Descriptive team-game regressions with game-clustered standard errors.

Input features must already be validated and known before tipoff. This module
cannot reconstruct schedules, actual itineraries, or arena history.
"""
import math
import numpy as np

FEATURES = ('home', 'back_to_back', 'three_in_four', 'four_in_six',
            'travel_1000_miles', 'timezone_abs_hours', 'altitude_1000_m',
            'pregame_opponent_strength')


def fit_fatigue(rows):
    """Fit margin OLS and win logistic; cluster standard errors by game ID."""
    complete, missing = [], 0
    for r in rows:
        required = ('game_id', 'season', 'margin') + FEATURES
        if any(r.get(k) is None or str(r.get(k)).strip() == '' for k in required):
            missing += 1
            continue
        item = {'game_id': str(r['game_id']), 'season': str(r['season'])}
        try:
            for field in ('margin',) + FEATURES:
                item[field] = float(r[field])
        except (TypeError, ValueError):
            raise ValueError('Non-numeric fatigue field') from None
        if not all(math.isfinite(item[f]) for f in ('margin',) + FEATURES):
            raise ValueError('Non-finite fatigue field')
        if item['margin'] == 0:
            raise ValueError('Tied game margin is not valid')
        if any(item[f] not in (0, 1) for f in ('home', 'back_to_back', 'three_in_four', 'four_in_six')):
            raise ValueError('Indicators must be 0 or 1')
        if any(item[f] < 0 for f in ('travel_1000_miles', 'timezone_abs_hours')):
            raise ValueError('Travel and absolute time-zone shift cannot be negative')
        complete.append(item)
    seasons = sorted({r['season'] for r in complete})
    names = ['intercept', *FEATURES, *['season_' + s for s in seasons[1:]]]
    x = np.array([[1, *[r[f] for f in FEATURES], *[int(r['season'] == s) for s in seasons[1:]]]
                  for r in complete], dtype=float)
    if not complete or x.shape[0] <= len(names) or np.linalg.matrix_rank(x) < len(names):
        raise ValueError('Insufficient or collinear fatigue data')
    y = np.array([r['margin'] for r in complete])
    wins = (y > 0).astype(float)
    if len(set(wins)) != 2:
        raise ValueError('Logistic outcome must contain wins and losses')
    clusters = np.array([r['game_id'] for r in complete])
    unique = np.unique(clusters)
    if len(unique) <= 1:
        raise ValueError('Need multiple game clusters')

    def cluster_cov(bread, scores):
        meat = np.zeros((len(names), len(names)))
        for game in unique:
            u = scores[clusters == game].sum(axis=0)
            meat += np.outer(u, u)
        correction = (len(unique) / (len(unique)-1)) * ((len(y)-1) / (len(y)-len(names)))
        return correction * bread @ meat @ bread

    linear = np.linalg.lstsq(x, y, rcond=None)[0]
    linear_cov = cluster_cov(np.linalg.inv(x.T @ x), x * (y - x @ linear)[:, None])
    beta = np.zeros(len(names))
    converged = False
    for _ in range(100):
        p = 1 / (1 + np.exp(-np.clip(x @ beta, -35, 35)))
        w = p * (1-p)
        if np.min(w) < 1e-10:
            raise ValueError('Logistic separation or unstable probabilities')
        hessian = x.T @ (w[:, None] * x)
        try:
            step = np.linalg.solve(hessian, x.T @ (wins-p))
        except np.linalg.LinAlgError:
            raise ValueError('Singular logistic Hessian') from None
        beta += step
        if np.max(np.abs(step)) < 1e-8:
            converged = True
            break
    if not converged:
        raise ValueError('Logistic model did not converge')
    p = 1 / (1 + np.exp(-np.clip(x @ beta, -35, 35)))
    w = p * (1-p)
    logistic_cov = cluster_cov(np.linalg.inv(x.T @ (w[:, None]*x)), x * (wins-p)[:, None])

    def table(coefficients, covariance, odds=False):
        errors = np.sqrt(np.maximum(np.diag(covariance), 0))
        result = []
        for name, coef, se in zip(names, coefficients, errors):
            low, high = coef - 1.95996398454*se, coef + 1.95996398454*se
            if odds and (low > 700 or high > 700):
                raise ValueError('Logistic interval overflow; unstable fit')
            result.append({'term': name, 'estimate': float(np.exp(coef) if odds else coef),
                           'ci_low': float(np.exp(low) if odds else low),
                           'ci_high': float(np.exp(high) if odds else high)})
        return result
    return {'input_rows': len(rows), 'complete_rows': len(complete), 'missing_rows': missing,
            'game_clusters': len(unique), 'margin_points': table(linear, linear_cov),
            'win_odds_ratio': table(beta, logistic_cov, odds=True),
            'limitations': 'Observational associations; game clustering does not account for repeated team or season dependence.'}
