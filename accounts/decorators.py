from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        # User login hona chahiye
        if not request.user.is_authenticated:
            return redirect("login")

        # Sirf superuser/admin ko access
        if request.user.is_superuser:
            return view_func(request, *args, **kwargs)

        messages.error(
            request,
            "You don't have permission to access this page."
        )

        return redirect("dashboard")

    return wrapper