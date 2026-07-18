from django.contrib.auth.decorators import user_passes_test

def admin_required(view_func):
    decorated_view = user_passes_test(
        lambda u: u.is_authenticated and u.is_superuser,
        login_url="login"
    )(view_func)

    return decorated_view