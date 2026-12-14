from django import forms


class BinomialForm(forms.Form):
    n = forms.IntegerField(min_value=1, max_value=500, label="n — number of trials")
    p = forms.FloatField(min_value=0, max_value=1, label="p — probability of success (0 to 1)")
    mode = forms.ChoiceField(
        choices=[
            ("eq", "Exactly (X = k)"),
            ("le", "At most (X ≤ k)"),
            ("lt", "Fewer than (X < k)"),
            ("ge", "At least (X ≥ k)"),
            ("gt", "More than (X > k)"),
            ("between", "Between k₁ and k₂"),
        ],
        label="What do you want to find?",
    )
    k = forms.IntegerField(min_value=0, required=False, label="k — number of successes")
    k2 = forms.IntegerField(min_value=0, required=False, label="k₂ (only for 'between')")

    def clean(self):
        data = super().clean()
        mode = data.get("mode")
        k = data.get("k")
        k2 = data.get("k2")
        n = data.get("n")
        if mode == "between":
            if k is None or k2 is None:
                raise forms.ValidationError("For 'between', enter both k₁ and k₂.")
            if k > k2:
                raise forms.ValidationError("k₁ must be ≤ k₂.")
            if k2 > n:
                raise forms.ValidationError("k₂ cannot exceed n.")
        else:
            if k is None:
                raise forms.ValidationError("Enter k.")
            if k > n:
                raise forms.ValidationError("k cannot exceed n.")
        return data


class GeometricForm(forms.Form):
    p = forms.FloatField(min_value=0.0001, max_value=1, label="p — probability of success (0 to 1)")
    mode = forms.ChoiceField(
        choices=[("eq", "Exactly (X = k)"), ("le", "At most (X ≤ k)"), ("ge", "At least (X ≥ k)")],
        label="What do you want to find?",
    )
    k = forms.IntegerField(min_value=1, label="k — trial number")


class PoissonForm(forms.Form):
    lam = forms.FloatField(min_value=0.0001, label="λ — mean number of occurrences")
    mode = forms.ChoiceField(
        choices=[("eq", "Exactly (X = k)"), ("le", "At most (X ≤ k)"), ("ge", "At least (X ≥ k)"), ("between", "Between k₁ and k₂")],
        label="What do you want to find?",
    )
    k = forms.IntegerField(min_value=0, required=False, label="k")
    k2 = forms.IntegerField(min_value=0, required=False, label="k₂ (only for 'between')")

    def clean(self):
        data = super().clean()
        mode = data.get("mode")
        if mode == "between":
            if data.get("k") is None or data.get("k2") is None:
                raise forms.ValidationError("For 'between', enter both k₁ and k₂.")
            if data["k"] > data["k2"]:
                raise forms.ValidationError("k₁ must be ≤ k₂.")
        else:
            if data.get("k") is None:
                raise forms.ValidationError("Enter k.")
        return data


class NormalForm(forms.Form):
    mu = forms.FloatField(label="μ — mean")
    sigma = forms.FloatField(min_value=0.0001, label="σ — standard deviation")
    mode = forms.ChoiceField(
        choices=[("le", "P(X ≤ a)"), ("ge", "P(X ≥ a)"), ("between", "P(a ≤ X ≤ b)")],
        label="What do you want to find?",
    )
    a = forms.FloatField(label="a")
    b = forms.FloatField(required=False, label="b (only for 'between')")

    def clean(self):
        data = super().clean()
        if data.get("mode") == "between":
            if data.get("b") is None:
                raise forms.ValidationError("For 'between', enter both a and b.")
            if data["a"] > data["b"]:
                raise forms.ValidationError("a must be ≤ b.")
        return data
