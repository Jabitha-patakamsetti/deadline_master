from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

def admin_only(view_func):
    @login_required
    def wrapper(request, *args, **kwargs):
        if request.user.is_superuser:
            return view_func(request, *args, **kwargs)
        return redirect('deadline_list')
    return wrapper