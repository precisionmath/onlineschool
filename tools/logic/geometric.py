from scipy import stats


def _fmt(x, dp=4):
    if x == int(x):
        return str(int(x))
    return f"{x:.{dp}f}".rstrip("0").rstrip(".")


def geometric_calc(p, k, mode):
    """
    X ~ Geometric(p): number of trials until the first success (support 1, 2, 3, ...).
    mode: 'eq' | 'le' | 'ge'
    """
    steps = []
    steps.append({
        "title": "Identify the parameters",
        "detail": f"p = {_fmt(p)} (probability of success on each trial), k = {k}",
    })

    if mode == "eq":
        result = stats.geom.pmf(k, p)
        steps.append({
            "title": "Write the formula",
            "detail": "P(X = k) = (1−p)^(k−1) × p",
        })
        steps.append({
            "title": "Substitute",
            "detail": f"P(X = {k}) = ({_fmt(1-p)})^{k-1} × {_fmt(p)}",
        })
        steps.append({
            "title": "Calculate",
            "detail": f"({_fmt(1-p)})^{k-1} = {_fmt((1-p)**(k-1))}, so P(X = {k}) = {_fmt(result)}",
        })

    elif mode == "le":
        result = stats.geom.cdf(k, p)
        steps.append({
            "title": "Write the formula",
            "detail": f"P(X ≤ {k}) = 1 − (1−p)^{k}",
        })
        steps.append({
            "title": "Substitute and calculate",
            "detail": f"1 − ({_fmt(1-p)})^{k} = 1 − {_fmt((1-p)**k)} = {_fmt(result)}",
        })

    else:  # 'ge'
        result = 1 - stats.geom.cdf(k - 1, p)
        steps.append({
            "title": "Write the formula",
            "detail": f"P(X ≥ {k}) = (1−p)^{k-1}",
        })
        steps.append({
            "title": "Substitute and calculate",
            "detail": f"({_fmt(1-p)})^{k-1} = {_fmt(result)}",
        })

    # Chart: show PMF up to max(k + 5, 10), capped at 25 for readability
    max_x = min(25, max(k + 5, 10))
    chart_xs = list(range(1, max_x + 1))
    chart_ys = [round(float(stats.geom.pmf(i, p)), 6) for i in chart_xs]
    if mode == "eq":
        highlight = [i == k for i in chart_xs]
    elif mode == "le":
        highlight = [i <= k for i in chart_xs]
    else:
        highlight = [i >= k for i in chart_xs]

    return {
        "result": float(result),
        "steps": steps,
        "chart": {"labels": chart_xs, "values": chart_ys, "highlight": highlight},
    }
