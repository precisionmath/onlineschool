import math
from scipy import stats


def _fmt(x, dp=4):
    """Format a number with up to dp decimal places, trimming trailing zeros."""
    if x == int(x):
        return str(int(x))
    return f"{x:.{dp}f}".rstrip("0").rstrip(".")


def _comb_explain(n, k):
    """Return both value and step text for C(n,k)."""
    value = math.comb(n, k)
    # Show full factorial only for small n — beyond n=12 it's unreadable
    if n <= 12:
        num = " × ".join(str(i) for i in range(n, n - k, -1)) or "1"
        den = " × ".join(str(i) for i in range(k, 0, -1)) or "1"
        return value, f"C({n},{k}) = {n}! / ({k}! × {n-k}!) = ({num}) / ({den}) = {value}"
    return value, f"C({n},{k}) = {value}"


def binomial_calc(n, p, k, mode):
    """
    Compute P(X ? k) for X ~ Bin(n, p) and generate step-by-step working.

    mode: 'eq' | 'le' | 'ge' | 'between'
    k: int (for 'between', k is a tuple (k1, k2))
    Returns dict with: result, steps (list of {title, detail}), chart data.
    """
    steps = []

    # Step 1: state parameters
    steps.append({
        "title": "Identify the parameters",
        "detail": f"n = {n} trials, p = {_fmt(p)} (probability of success), "
                  + (f"k = {k} successes" if mode != "between" else f"k between {k[0]} and {k[1]}"),
    })

    # Compute the answer + mode-specific formula explanation
    if mode == "eq":
        result = stats.binom.pmf(k, n, p)
        steps.append({
            "title": "Write the formula",
            "detail": "P(X = k) = C(n,k) × p^k × (1−p)^(n−k)",
        })
        steps.append({
            "title": "Substitute the values",
            "detail": f"P(X = {k}) = C({n},{k}) × {_fmt(p)}^{k} × {_fmt(1-p)}^{n-k}",
        })
        cval, ctext = _comb_explain(n, k)
        steps.append({"title": f"Calculate C({n},{k})", "detail": ctext})
        steps.append({
            "title": "Calculate the powers",
            "detail": f"{_fmt(p)}^{k} = {_fmt(p**k)},  {_fmt(1-p)}^{n-k} = {_fmt((1-p)**(n-k))}",
        })
        steps.append({
            "title": "Multiply",
            "detail": f"P(X = {k}) = {cval} × {_fmt(p**k)} × {_fmt((1-p)**(n-k))} = {_fmt(result)}",
        })

    elif mode == "le":
        result = stats.binom.cdf(k, n, p)
        steps.append({
            "title": "Write the formula",
            "detail": f"P(X ≤ {k}) = Σ P(X = i) for i = 0 to {k}",
        })
        # Show individual terms for small k, otherwise just state the sum
        if k <= 8:
            terms = []
            for i in range(k + 1):
                terms.append(f"P(X={i}) = {_fmt(stats.binom.pmf(i, n, p))}")
            steps.append({"title": "Sum the individual probabilities", "detail": "  |  ".join(terms)})
        else:
            steps.append({
                "title": "Sum the individual probabilities",
                "detail": f"P(X ≤ {k}) = P(X=0) + P(X=1) + … + P(X={k})",
            })
        steps.append({
            "title": "Add them",
            "detail": f"P(X ≤ {k}) = {_fmt(result)}",
        })

    elif mode == "ge":
        result = 1 - stats.binom.cdf(k - 1, n, p)
        steps.append({
            "title": "Write the formula",
            "detail": f"P(X ≥ {k}) = 1 − P(X ≤ {k-1})",
        })
        steps.append({
            "title": "Calculate the complement",
            "detail": f"P(X ≤ {k-1}) = {_fmt(stats.binom.cdf(k-1, n, p))}",
        })
        steps.append({
            "title": "Subtract from 1",
            "detail": f"P(X ≥ {k}) = 1 − {_fmt(stats.binom.cdf(k-1, n, p))} = {_fmt(result)}",
        })

    elif mode == "lt":
        # P(X < k) = P(X ≤ k-1)
        if k == 0:
            result = 0.0
            steps.append({
                "title": "Write the formula",
                "detail": "P(X < 0) = 0 — X cannot be negative.",
            })
        else:
            result = stats.binom.cdf(k - 1, n, p)
            steps.append({
                "title": "Rewrite the strict inequality",
                "detail": f"P(X < {k}) = P(X ≤ {k-1}) because X is an integer.",
            })
            steps.append({
                "title": "Write the formula",
                "detail": f"P(X ≤ {k-1}) = Σ P(X = i) for i = 0 to {k-1}",
            })
            if k - 1 <= 8:
                terms = [f"P(X={i}) = {_fmt(stats.binom.pmf(i, n, p))}" for i in range(k)]
                steps.append({"title": "Sum the individual probabilities", "detail": "  |  ".join(terms)})
            else:
                steps.append({
                    "title": "Sum the individual probabilities",
                    "detail": f"P(X ≤ {k-1}) = P(X=0) + P(X=1) + … + P(X={k-1})",
                })
            steps.append({
                "title": "Total",
                "detail": f"P(X < {k}) = P(X ≤ {k-1}) = {_fmt(result)}",
            })

    elif mode == "gt":
        # P(X > k) = 1 - P(X ≤ k)
        result = 1 - stats.binom.cdf(k, n, p)
        steps.append({
            "title": "Rewrite the strict inequality",
            "detail": f"P(X > {k}) = 1 − P(X ≤ {k}) because X is an integer.",
        })
        steps.append({
            "title": "Calculate the complement",
            "detail": f"P(X ≤ {k}) = {_fmt(stats.binom.cdf(k, n, p))}",
        })
        steps.append({
            "title": "Subtract from 1",
            "detail": f"P(X > {k}) = 1 − {_fmt(stats.binom.cdf(k, n, p))} = {_fmt(result)}",
        })

    elif mode == "between":
        k1, k2 = k
        result = stats.binom.cdf(k2, n, p) - stats.binom.cdf(k1 - 1, n, p)
        steps.append({
            "title": "Write the formula",
            "detail": f"P({k1} ≤ X ≤ {k2}) = P(X ≤ {k2}) − P(X ≤ {k1-1})",
        })
        steps.append({
            "title": "Substitute the cumulative values",
            "detail": f"= {_fmt(stats.binom.cdf(k2, n, p))} − {_fmt(stats.binom.cdf(k1-1, n, p))}",
        })
        steps.append({
            "title": "Subtract",
            "detail": f"P({k1} ≤ X ≤ {k2}) = {_fmt(result)}",
        })

    # Chart data: PMF for all values 0..n, with highlight for the region
    chart_xs = list(range(n + 1))
    chart_ys = [round(float(stats.binom.pmf(i, n, p)), 6) for i in chart_xs]
    if mode == "eq":
        highlight = [i == k for i in chart_xs]
    elif mode == "le":
        highlight = [i <= k for i in chart_xs]
    elif mode == "lt":
        highlight = [i < k for i in chart_xs]
    elif mode == "ge":
        highlight = [i >= k for i in chart_xs]
    elif mode == "gt":
        highlight = [i > k for i in chart_xs]
    else:  # between
        highlight = [k1 <= i <= k2 for i in chart_xs]

    return {
        "result": float(result),
        "steps": steps,
        "chart": {
            "labels": chart_xs,
            "values": chart_ys,
            "highlight": highlight,
        },
    }
