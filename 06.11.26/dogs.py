import sys

import requests
from django.conf import settings
from django.core.management import execute_from_command_line
from django.shortcuts import render
from django.urls import path


API = 'https://dog.ceo/api'
TEMPLATE = '''
<!DOCTYPE html>
<html lang="ru">
<head><meta charset="UTF-8"><title>Dog API</title></head>
<body>
    <h1>Породы собак</h1>
    <ol>
        {% for breed in breeds %}<li>{{ breed }}</li>{% endfor %}
    </ol>
    <form method="get">
        <input name="breeds" placeholder="african, chow, dingo">
        <button>Показать фотографии</button>
    </form>
    {% for name, url in photos %}
        <h2>{{ name }}</h2>
        {% if url %}<img src="{{ url }}" width="300" alt="{{ name }}">
        {% else %}<p>Порода не найдена</p>{% endif %}
    {% endfor %}
    <p>{{ error }}</p>
</body>
</html>
'''


def get_breeds():
    response = requests.get(f'{API}/breeds/list/all', timeout=10)
    response.raise_for_status()
    return sorted(response.json()['message'])


def get_photo(breed):
    response = requests.get(
        f'{API}/breed/{breed}/images/random', timeout=10
    )
    if response.ok:
        return response.json()['message']
    return None


def index(request):
    breeds = []
    photos = []
    error = ''
    try:
        breeds = get_breeds()
        for name in request.GET.get('breeds', '').split(','):
            name = name.strip().lower()
            if name:
                url = get_photo(name) if name in breeds else None
                photos.append((name, url))
    except requests.RequestException:
        error = 'Ошибка подключения к Dog API.'
    return render(request, 'index.html', {
        'breeds': breeds, 'photos': photos, 'error': error,
    })


urlpatterns = [path('', index)]

if __name__ == '__main__':
    settings.configure(
        DEBUG=True,
        SECRET_KEY='local-practice',
        ROOT_URLCONF=__name__,
        ALLOWED_HOSTS=['localhost', '127.0.0.1'],
        TEMPLATES=[{
            'BACKEND': 'django.template.backends.django.DjangoTemplates',
            'OPTIONS': {
                'loaders': [(
                    'django.template.loaders.locmem.Loader',
                    {'index.html': TEMPLATE},
                )],
            },
        }],
    )
    execute_from_command_line(sys.argv)
