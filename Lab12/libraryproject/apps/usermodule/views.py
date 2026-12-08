from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import render, redirect
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from django.contrib import messages


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "You have successfully registered.")
            return redirect("users.login")
        else:
            messages.error(request, "Registration failed. Check the form.")
    else:
        form = UserCreationForm()

    return render(
        request,
        "usermodule/register.html",
        {"form": form},
    )

def login_view(request):
    next_url = request.POST.get("next") or request.GET.get("next", "")

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, "Login successful.")

            if url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)

            return redirect("books.lab11.task1.list")
    else:
        form = AuthenticationForm(request)

    return render(
        request,
        "usermodule/login.html",
        {"form": form, "next": next_url},
    )

@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, "You have successfully logged out.")
    return redirect("users.login")