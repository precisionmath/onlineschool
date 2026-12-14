from scipy import stats


def _fmt(x, dp=4):
    if x == int(x):
        return str(int(x))
    return f"{x:.{dp}f}".rstrip("0").rstrip(".")


def normal_calc(mu, sigma, mode, a, b=None):
    """
    X ~ Normal(μ, σ²).
    mode: 'le' (P(X < a)), 'ge' (P(X > a)), 'between' (P(a < X < b))
    Returns: result, steps, chart data.
    For the chart we generate a smooth curve and shade the region.
    """
    steps = []
    if mode == "le":
        label = f"P(X ≤ {_fmt(a)})"
    elif mode == "ge":
        label = f"P(X ≥ {_fmt(a)})"
    else:
        label = f"P({_fmt(a)} ≤ X ≤ {_fmt(b)})"

    steps.append({
        "title": "Identify the parameters",
        "detail": f"X ~ N(μ = {_fmt(mu)}, σ² = {_fmt(sigma**2)}), σ = {_fmt(sigma)}",
    })
    steps.append({
        "title": "Standardise",
        "detail": f"Z = (X − μ) / σ",
    })

    if mode == "le":
        z = (a - mu) / sigma
        result = stats.norm.cdf(z)
        steps.append({"title": "Convert to Z", "detail": f"z = ({_fmt(a)} − {_fmt(mu)}) / {_fmt(sigma)} = {_fmt(z)}"})
        steps.append({"title": "Use the normal table", "detail": f"P(Z ≤ {_fmt(z)}) = {_fmt(result)}"})
    elif mode == "ge":
        z = (a - mu) / sigma
        result = 1 - stats.norm.cdf(z)
        steps.append({"title": "Convert to Z", "detail": f"z = ({_fmt(a)} − {_fmt(mu)}) / {_fmt(sigma)} = {_fmt(z)}"})
        steps.append({"title": "Use the complement", "detail": f"P(Z ≥ {_fmt(z)}) = 1 − P(Z ≤ {_fmt(z)}) = 1 − {_fmt(stats.norm.cdf(z))} = {_fmt(result)}"})
    else:
        z1 = (a - mu) / sigma
        z2 = (b - mu) / sigma
        result = stats.norm.cdf(z2) - stats.norm.cdf(z1)
        steps.append({"title": "Convert to Z", "detail": f"z₁ = {_fmt(z1)},  z₂ = {_fmt(z2)}"})
        steps.append({
            "title": "Use the normal table",
            "detail": f"P({_fmt(z1)} ≤ Z ≤ {_fmt(z2)}) = {_fmt(stats.norm.cdf(z2))} − {_fmt(stats.norm.cdf(z1))} = {_fmt(result)}",
        })

    steps.append({
        "title": "Answer",
        "detail": f"{label} = {_fmt(result)}",
    })

    # Chart: sample the curve from μ−4σ to μ+4σ
    lo, hi = mu - 4 * sigma, mu + 4 * sigma
    N = 200
    xs = [lo + (hi - lo) * i / N for i in range(N + 1)]
    ys = [float(stats.norm.pdf(x, mu, sigma)) for x in xs]
    # Region flags (which samples to shade)
    if mode == "le":
        shade = [x <= a for x in xs]
    elif mode == "ge":
        shade = [x >= a for x in xs]
    else:
        shade = [a <= x <= b for x in xs]

    return {
        "result": float(result),
        "steps": steps,
        "chart": {
            "xs": [round(x, 4) for x in xs],
            "ys": [round(y, 6) for y in ys],
            "shade": shade,
            "mu": mu,
            "sigma": sigma,
            "mode": mode,
            "a": a,
            "b": b,
        },
    }
