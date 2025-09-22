from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User, auth
from django.contrib import messages
from .models import Feature


# Create your views here.


def index(request):
    # pass
    # return HttpResponse('<h1> Hi , das ist erste COde')

    # name1 = 'yassin'
    # return render(request, 'index.html', {'name': name1})
    """ context = {
        'name': 'Ahmasd',
        'age': 23,
        'na': 'DE'
    }
    return render(request, 'index.html', context) """

    """ 
    # nach erstellen admin und database , jetzt brauchen wir diese Code nicht
    feature1 = Feature()
    feature1.id = 1
    feature1.details = "das ist neue Beschreibung1 "
    feature1.name = "Test1"
    feature1.is_true = True

    feature2 = Feature()
    feature2.id = 2
    feature2.details = "das ist neue Beschreibung2 "
    feature2.name = "Test2"
    feature2.is_true = False

    feature3 = Feature()
    feature3.id = 3
    feature3.details = "das ist neue Beschreibung3 "
    feature3.name = "Test3"
    feature3.is_true = True

    feature4 = Feature()
    feature4.id = 4
    feature4.details = "das ist neue Beschreibung4 "
    feature4.name = "Test4"
    feature4.is_true = False

    feature5 = Feature()
    feature5.id = 5
    feature5.details = "das ist neue Beschreibung5 "
    feature5.name = "Test5"
    feature5.is_true = True
    # return render(request, 'index.html', {'feature1': feature1, 'feature2': feature2, 'feature3': feature3, 'feature4': feature4, 'feature5': feature5})

    # list statt einzige elmente
    features = [feature1, feature2, feature3, feature4, feature5]
    return render(request, 'index.html', {'features': features}) """

    features = Feature.objects.all()  # bringt alle feature Objekt von admin-seite
    return render(request, 'index.html', {'features': features})


def register(request):

    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']

        if password == password2:

            if User.objects.filter(email=email).exists():
                print('email existiert schon')
                messages.info(request, 'Email alerady exist')
                return redirect('register')
            elif User.objects.filter(username=username).exists():
                print('username existiert schon')
                messages.info(request, 'Username alerady exist')
                return redirect('register')
            else:
                print('passwort stimmt')
                user = User.objects.create_user(
                    username=username, email=email, password=password)
                user.save()
                messages.info(request, 'regester ok')
                return redirect('login')
        else:
            messages.info(request, 'Password ist not seam')
            return redirect('register')

    else:
        return render(request, 'register.html')


def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username=username, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('/')
        else:
            messages.info(request, ' ist Invalid')
            return redirect('login')
    else:
        return render(request, 'login.html')


def logout(request):
    auth.logout(request)
    return redirect('/')


def counter(request):

    posts = [1, 2, 3, 4, 5, 'tim', 'tom', 'john']
    return render(request, 'counter.html', {'posts': posts})


def post(request, pk):
    return render(request, 'post.html', {'pk': pk})
