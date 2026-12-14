import math
from scipy import stats


def _fmt(x, dp=4):
    if x == int(x):
        return str(int(x))
    return f"{x:.{dp}f}".rstrip("0").rstrip(".")


def poisson_calc(lam, k, mode):
    """
    X ~ Poisson(λ). mode: 'eq' | 'le' | 'ge' | 'between'
    """
    steps = []
    steps.append({
        "title": "Identify the parameter",
        "detail": f"λ = {_fmt(lam)} (mean number of occurrences), "
                  + (f"k = {k}" if mode != "between" else f"k between {k[0]} and {k[1]}"),
    })

    if mode == "eq":
        result = stats.poisson.pmf(k, lam)
        steps.append({
            "title": "Write the formula",
            "detail": "P(X = k) = (e^(−λ) × λ^k) / k!",
        })
        steps.append({
            "title": "Substitute",
            "detail": f"P(X = {k}) = (e^(−{_fmt(lam)}) × {_fmt(lam)}^{k}) / {k}!",
        })
        steps.append({
            "title": "Calculate",
            "detail": f"e^(−{_fmt(lam)}) = {_fmt(math.exp(-lam))}, "
                      f"{_fmt(lam)}^{k} = {_fmt(lam**k)}, {k}! = {math.factorial(k)}",
        })
        steps.append({
            "title": "Result",
            "detail": f"P(X = {k}) = {_fmt(result)}",
        })

    elif mode == "le":
        result = stats.poisson.cdf(k, lam)
        steps.append({
            "title": "Write the formula",
            "detail": f"P(X ≤ {k}) = Σ P(X = i) for i = 0 to {k}",
        })
        if k <= 6:
            terms = [f"P(X={i}) = {_fmt(stats.poisson.pmf(i, lam))}" for i in range(k + 1)]
            steps.append({"title": "Sum the individual probabilities", "detail": "  |  ".join(terms)})
        else:
            steps.append({
                "title": "Sum the individual probabilities",
                "detail": f"P(X ≤ {k}) = P(X=0) + P(X=1) + … + P(X={k})",
            })
        steps.append({"title": "Total", "detail": f"P(X ≤ {k}) = {_fmt(result)}"})

    elif mode == "ge":
        result = 1 - stats.poisson.cdf(k - 1, lam)
        steps.append({
            "title": "Write the formula",
            "detail": f"P(X ≥ {k}) = 1 − P(X ≤ {k-1})",
        })
        steps.append({
            "title": "Calculate",
            "detail": f"1 − {_fmt(stats.poisson.cdf(k-1, lam))} = {_fmt(result)}",
        })

    else:  # between
        k1, k2 = k
        result = stats.poisson.cdf(k2, lam) - stats.poisson.cdf(k1 - 1, lam)
        steps.append({
            "title": "Write the formula",
            "detail": f"P({k1} ≤ X ≤ {k2}) = P(X ≤ {k2}) − P(X ≤ {k1-1})",
        })
        steps.append({
            "title": "Calculate",
            "detail": f"{_fmt(stats.poisson.cdf(k2, lam))} − {_fmt(stats.poisson.cdf(k1-1, lam))} = {_fmt(result)}",
        })

    # Chart: PMF up to max(k + 5, ceil(lam) + 6)
    max_x = min(40, max(k + 5 if mode != "between" else k[1] + 5, int(lam) + 6))
    chart_xs = list(range(0, max_x + 1))
    chart_ys = [round(float(stats.poisson.pmf(i, lam)), 6) for i in chart_xs]
    if mode == "eq":
        highlight = [i == k for i in chart_xs]
    elif mode == "le":
        highlight = [i <= k for i in chart_xs]
    elif mode == "ge":
        highlight = [i >= k for i in chart_xs]
    else:
        highlight = [k1 <= i <= k2 for i in chart_xs]

    return {
        "result": float(result),
        "steps": steps,
        "chart": {"labels": chart_xs, "values": chart_ys, "highlight": highlight},
    }
