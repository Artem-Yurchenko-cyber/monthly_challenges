from django.shortcuts import render
from django.http import Http404, HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse
from django.template.loader import render_to_string

monthly_challenges = {
    "january": "Eat to meat for the entire month!",
    "february": "Walked for at least 20 minutes every day!",
    "march": "Learn Django for at least 20 minutes every day!",
    "april": "Eat to meat for the entire month!",
    "may": "Walked for at least 20 minutes every day!",
    "june": "Learn Django for at least 20 minutes every day!",
    "july": "Eat to meat for the entire month!",
    "august": "Walked for at least 20 minutes every day!",
    "september": "Learn Django for at least 20 minutes every day!",
    "october": "Eat to meat for the entire month!",
    "november": "Walked for at least 20 minutes every day!",
    "december": None
    }

# Create your views here.
def index(request):
    list_items = ""
    months = list(monthly_challenges.keys())

    return render(request, "challenges/index.html", {
        "months": months
    })

def monthly_challenge_by_number(request, month):
    months = list(monthly_challenges.keys())

    if month > len(months):
        return HttpResponseNotFound("Invalid month")

    redirect_month = months[month - 1]
    redirect_path = reverse("month-challenge", args=[redirect_month]) # /challenge/<month>
    return HttpResponseRedirect(redirect_path)


# def monthly_challenge(request, month):
#     try:
#         challenge_text = monthly_challenges[month]
#         return render(request, "challenges/challenge.html", {
#             "text": challenge_text,
#             "month_name": month
#         })
#     except:
#         raise Http404()


def monthly_challenge(request, month):
    month_lower = month.lower()
    
    if month_lower in monthly_challenges:
        challenge_text = monthly_challenges[month_lower]
        return render(request, "challenges/challenge.html", {
            "text": challenge_text,
            "month_name": month_lower
        })
    else:
        raise Http404()