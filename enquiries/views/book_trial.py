from django.shortcuts import render, redirect
from django.urls import reverse
from ..forms import TrialEnquiryForm


def book_trial(request):
    if request.method == "POST":
        form = TrialEnquiryForm(request.POST)
        if form.is_valid():
            enquiry = form.save()
            request.session["last_enquiry_name"] = enquiry.parent_name
            return redirect(reverse("enquiries:thanks"))
    else:
        form = TrialEnquiryForm()

    return render(request, "enquiries/book_trial.html", {"form": form})


def thanks(request):
    name = request.session.pop("last_enquiry_name", None)
    return render(request, "enquiries/thanks.html", {"name": name})