from django.shortcuts import render
from .form import LoginForm  # Correct import from forms.py in the same app

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            # Password is validated by the form already
            return render(request, 'thank_you.html', {'email': email})
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})
