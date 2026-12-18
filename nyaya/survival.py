"""Weibull AFT survival model for case duration, implemented with NumPy/SciPy.

Why survival analysis? Many cases in court data are still pending (right-censored). Ordinary
regression would treat them as finished and badly underestimate durations.

Model:  T ~ Weibull(shape k, scale lambda),  log(lambda) = x . beta
        survival  S(t) = exp(-(t / lambda)^k)
Likelihood handles censoring exactly. Gradients are analytic; L2 penalty on beta.
"""
import joblib
import numpy as np
import pandas as pd
from scipy.optimize import minimize

from .synth_data import CATEGORIES, STATES, TIERS, VALUE_BANDS


def design_matrix(df: pd.DataFrame) -> np.ndarray:
    """Fixed one-hot encoding (reference levels dropped for tier, value band, state)."""
    cols = []
    cols += [(df["case_type"] == c).astype(float).values for c in CATEGORIES]          # acts as intercept
    cols += [(df["forum_tier"] == TIERS[1]).astype(float).values]
    cols += [(df["claim_value"] == b).astype(float).values for b in VALUE_BANDS[1:]]
    cols += [(df["state"] == s).astype(float).values for s in STATES[1:]]
    return np.column_stack(cols)


def concordance_index(pred_time, duration, event, max_n=1500, seed=0):
    """Harrell's C-index (subsampled for speed). 0.5 = random, 1.0 = perfect ordering."""
    rng = np.random.default_rng(seed)
    n = len(duration)
    if n > max_n:
        idx = rng.choice(n, max_n, replace=False)
        pred_time, duration, event = pred_time[idx], duration[idx], event[idx]
    d_i, d_j = duration[:, None], duration[None, :]
    comparable = (d_i < d_j) & (event[:, None] == 1)
    concordant = comparable & (pred_time[:, None] < pred_time[None, :])
    tied = comparable & (pred_time[:, None] == pred_time[None, :])
    return float((concordant.sum() + 0.5 * tied.sum()) / max(comparable.sum(), 1))


class WeibullAFT:
    def __init__(self, l2=1e-3):
        self.l2 = l2
        self.beta = None
        self.log_k = 0.0

    # negative log-likelihood and gradient
    def _nll(self, params, X, t, d):
        beta, log_k = params[:-1], params[-1]
        k = np.exp(log_k)
        eta = X @ beta
        z = np.log(t) - eta
        ekz = np.exp(np.clip(k * z, -50, 50))
        ll = d * (log_k - eta + (k - 1) * z) - ekz
        pen = self.l2 * np.sum(beta ** 2)
        nll = -ll.sum() + pen
        g_beta = -X.T @ (k * (ekz - d)) + 2 * self.l2 * beta
        g_logk = -np.sum(d * (1 + k * z) - k * z * ekz)
        return nll, np.append(g_beta, g_logk)

    def fit(self, df: pd.DataFrame):
        X = design_matrix(df)
        t = np.maximum(df["duration_months"].values.astype(float), 1e-3)
        d = df["resolved"].values.astype(float)
        x0 = np.zeros(X.shape[1] + 1)
        x0[: len(CATEGORIES)] = np.log(np.median(t) + 1)
        res = minimize(self._nll, x0, args=(X, t, d), jac=True, method="L-BFGS-B")
        self.beta, self.log_k = res.x[:-1], res.x[-1]
        self.converged_ = bool(res.success)
        return self

    # prediction helpers
    @property
    def shape(self):
        return float(np.exp(self.log_k))

    def _lambda(self, df):
        return np.exp(design_matrix(df) @ self.beta)

    def median(self, df):
        return self._lambda(df) * np.log(2) ** (1 / self.shape)

    def survival(self, df, times):
        lam = self._lambda(df)[:, None]
        return np.exp(-((np.asarray(times)[None, :] / lam) ** self.shape))

    def quantile(self, df, q_resolved):
        """Months by which a fraction q_resolved of similar cases is expected to be resolved."""
        lam = self._lambda(df)
        return lam * (-np.log(1 - q_resolved)) ** (1 / self.shape)

    def forecast(self, case_type, state, forum_tier="Trial / first forum", claim_value="Medium"):
        df = pd.DataFrame([{"case_type": case_type, "state": state, "forum_tier": forum_tier,
                            "claim_value": claim_value}])
        times = np.arange(0, 121)
        surv = self.survival(df, times)[0]
        return {
            "median_months": float(self.median(df)[0]),
            "p25_months": float(self.quantile(df, 0.25)[0]),
            "p75_months": float(self.quantile(df, 0.75)[0]),
            "p90_months": float(self.quantile(df, 0.90)[0]),
            "resolved_within": {m: float(1 - surv[m]) for m in (6, 12, 24, 36, 60)},
            "times": times, "survival": surv,
        }

    def save(self, path):
        joblib.dump(self, path)

    @staticmethod
    def load(path):
        return joblib.load(path)


def kaplan_meier(duration, event):
    """Non-parametric survival curve (used to sanity-check the parametric model)."""
    order = np.argsort(duration)
    d, e = np.asarray(duration)[order], np.asarray(event)[order]
    n_at_risk = len(d)
    s, curve_t, curve_s = 1.0, [0.0], [1.0]
    i = 0
    while i < len(d):
        t = d[i]
        j = i
        events = 0
        while j < len(d) and d[j] == t:
            events += e[j]
            j += 1
        if events:
            s *= 1 - events / n_at_risk
            curve_t.append(float(t))
            curve_s.append(s)
        n_at_risk -= (j - i)
        i = j
    return np.array(curve_t), np.array(curve_s)


def km_median(duration, event):
    t, s = kaplan_meier(duration, event)
    below = np.where(s <= 0.5)[0]
    return float(t[below[0]]) if len(below) else float("nan")
