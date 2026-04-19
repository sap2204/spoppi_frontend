"""Подробная документация проекта spoppi_frontend в формате .docx"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import os

doc = Document()

for section in doc.sections:
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(2)
    section.right_margin = Cm(2)

title = doc.add_heading('ПРОЕКТ SPOPPI FRONTEND', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph()
subtitle.add_run('Подробная техническая документация').italic = True
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()
doc.add_paragraph('Версия документа: 1.0')
doc.add_paragraph('Дата создания: 2026')
doc.add_paragraph()

doc.add_heading('ОГЛАВЛЕНИЕ', level=1)
toc = [
    ('1.', 'Введение'),
    ('2.', 'Общая архитектура проекта'),
    ('3.', 'Технологический стек'),
    ('4.', 'Структура проекта и описание файлов'),
    ('5.', 'Процесс запуска приложения'),
    ('6.', 'Конфигурация приложения'),
    ('7.', 'Маршрутизация и эндпоинты'),
    ('8.', 'Процесс аутентификации и авторизации'),
    ('9.', 'Управление сессиями'),
    ('10.', 'Взаимодействие с внешними сервисами'),
    ('11.', 'HTML-шаблоны и передача данных'),
    ('12.', 'Поток данных в приложении'),
    ('13.', 'Services (сервисы для работы с данными)'),
]

for num, name in toc:
    doc.add_paragraph(f'{num} {name}')

doc.add_page_break()

doc.add_heading('1. ВВЕДЕНИЕ', level=1)

doc.add_paragraph(
    'Проект spoppi_frontend представляет собой веб-приложение на языке программирования Python, '
    'разработанное с использованием фреймворка FastAPI. Приложение выполняет функции '
    'фронтенд-системы (интерфейса взаимодействия с пользователем) и обеспечивает '
    'связь между пользователем и внешними backend-сервисами.'
)

doc.add_paragraph(
    'Основная задача приложения заключается в следующем:'
)

tasks = [
    'Приём запросов от пользователей через веб-интерфейс',
    'Аутентификация и авторизация пользователей',
    'Получение данных от внешних API-сервисов (продукты, статьи, дубликаты, пользователи)',
    'Обработка и фильтрация полученных данных',
    'Рендеринг HTML-страниц на стороне сервера (Server-Side Rendering, SSR)',
    'Отображение данных пользователю в удобном табличном виде',
    'Предоставление возможности добавлять записи в журнал базы данных',
]

for task in tasks:
    doc.add_paragraph(task, style='List Number')

doc.add_heading('2. ОБЩАЯ АРХИТЕКТУРА ПРОЕКТА', level=1)

doc.add_paragraph(
    'Проект построен на принципах клиент-серверной архитектуры. Ниже представлена схема взаимодействия '
    'компонентов системы:'
)

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('┌─────────────────────────────────────────────────────────────────────────────┐\n').bold = True
p.add_run('│                        БРАУЗЕР ПОЛЬЗОВАТЕЛЯ                                   │\n')
p.add_run('│                  (HTML-страницы, CSS, JavaScript)                            │\n')
p.add_run('└────────────────────────────────┬────────────────────────────────────────────┘\n')
p.add_run('                                 │ HTTP/HTTPS\n')
p.add_run('                                 ▼\n')
p.add_run('┌─────────────────────────────────────────────────────────────────────────────┐\n')
p.add_run('│                   SPOPPI FRONTEND                                 │\n')
p.add_run('│              (FastAPI приложение, порт 7000)                  │\n')
p.add_run('├─────────────────────────────────────────────────────────────────────────────┤\n')
p.add_run('│  ┌──────────────┐  ┌──────────┐  ┌─────────┐  ┌──────────┐  │\n')
p.add_run('│  │   ROUTERS  │  │  VIEWS   │  │SERVICES │  │ MIDDLEWARE│ │\n')
p.add_run('│  │ (Эндпоинты)│  │(Шаблоны) │  │(Данные)  │  │(Сессии)   │ │\n')
p.add_run('│  └──────┬─────┘  └────┬────┘  └───┬────┘  └────┬─────┘  │\n')
p.add_run('└─────────┼─────────────┼───────────┼────────────┼───────────────┘\n')
p.add_run('           │             │           │            │\n')
p.add_run('           │             │           │            │\n')
p.add_run('           ▼             ▼           ▼            ▼\n')
p.add_run('    ┌─────────────────────────────────────────────────────────────────┐\n')
p.add_run('    │              ВНЕШНИЕ BACKEND-API СЕРВИСЫ                     │\n')
p.add_run('    │                  (http://localhost:8001)                        │\n')
p.add_run('    ├──────────────┬──────────────┬──────────────┬────────────────┤\n')
p.add_run('    │ /api/products │/api/articles │/api/duplicate│ /api/users     │\n')
p.add_run('    └──────────────┴──────────────┴──────────────┴────────────────┘\n')

doc.add_heading('3. ТЕХНОЛОГИЧЕСКИЙ СТЕК', level=1)

doc.add_paragraph(
    'В проекте используются следующие технологии и библио��еки:'
)

tech_table = doc.add_table(rows=7, cols=2)
tech_table.style = 'Table Grid'
hdr_cells = tech_table.rows[0].cells
hdr_cells[0].text = 'Технология'
hdr_cells[1].text = 'Описание'

tech_data = [
    ('Python', 'Основной язык программирования'),
    ('FastAPI', 'Веб-фреймворк для создания REST API'),
    ('Uvicorn', 'ASGI-сервер для запуска приложения'),
    ('Jinja2', 'Шаблонизатор для генерации HTML-страниц'),
    ('Starlette', 'Библиотека для работы с HTTP-запросами и ответами'),
    ('Requests', 'Библиотека для выполнения HTTP-запросов к внешним сервисам'),
]

for i, (tech, desc) in enumerate(tech_data, 1):
    row = tech_table.rows[i].cells
    row[0].text = tech
    row[1].text = desc

doc.add_heading('4. СТРУКТУРА ПРОЕКТА И ОПИСАНИЕ ФАЙЛОВ', level=1)

doc.add_paragraph(
    'Ниже представлено дерево проекта с описанием каждого файла и директории:'
)

doc.add_paragraph()
doc.add_paragraph('spoppi_frontend/').bold = True
doc.add_paragraph('├── main.py                           # Точка входа. Запуск приложения')
doc.add_paragraph('├── config.json                       # Конфигурация приложения (JSON)')
doc.add_paragraph('├── requirements.txt                  # Зависимости Python')
doc.add_paragraph('├── cert.pem                          # SSL-сертификат')
doc.add_paragraph('├── key.pem                          # SSL-ключ')
doc.add_paragraph('│')
doc.add_paragraph('├── core/                           # Базовая конфигурация приложения')
doc.add_paragraph('│   ├── __init__.py')
doc.add_paragraph('│   ├── core.py                      # Создание FastAPI приложения, настройка middleware')
doc.add_paragraph('│   ├── settings.py                   # Загрузка конфигурации из config.json')
doc.add_paragraph('│   ├──')
doc.add_paragraph('│   ├── middlewares/                  # Middleware (промежуточное ПО)')
doc.add_paragraph('│   │   ├── __init__.py')
doc.add_paragraph('│   │   └── token_validation.py      # Валидация токенов (не используется)')
doc.add_paragraph('│   │')
doc.add_paragraph('│   ├── routers/                    # Базовые роутеры')
doc.add_paragraph('│   │   ├── __init__.py')
doc.add_paragraph('│   │   ├── api_router.py           # Функция создания API роутера с scope')
doc.add_paragraph('│   │   ├── schemas/                 # Схемы данных')
doc.add_paragraph('│   │   │   ├── __init__.py')
doc.add_paragraph('│   │   │   └── base.py')
doc.add_paragraph('│   │   └── utils/                    # Утилиты')
doc.add_paragraph('│   │       ├── __init__.py')
doc.add_paragraph('│   │       ├── request.py            # get_request_dict() - сбор параметров запроса')
doc.add_paragraph('│   │       ├── route.py             # TimedRoute - замер времени выполнения')
doc.add_paragraph('│   │       └── url.py               # add_params() - добавление параметров к URL')
doc.add_paragraph('│')
doc.add_paragraph('├── api/                            # Основные роутеры и представления')
doc.add_paragraph('│   ├── __init__.py')
doc.add_paragraph('│   ├──')
doc.add_paragraph('│   ├── routers/                      # Эндпоинты (маршруты)')
doc.add_paragraph('│   │   ├── __init__.py              # Объединение всех роутеров')
doc.add_paragraph('│   │   ├── product.py               # Эндпоинты для работы с продуктами')
doc.add_paragraph('│   │   ├── articles.py             # Эндпоинты для работы со статьями')
doc.add_paragraph('│   │   ├── duplicates.py            # Эндпоинты для работы с дубликатами')
doc.add_paragraph('│   │   ├── users.py                # Эндпоинты для пользователей')
doc.add_paragraph('│   │   ├── login.py               # Эндпоинт авторизации')
doc.add_paragraph('│   │   ├── logout.py               # Эндпоинт выхода из системы')
doc.add_paragraph('│   │   ├── code.py                  # Обработка кода авторизации')
doc.add_paragraph('│   │   ├── index.py                # Главная страница')
doc.add_paragraph('│   │   ├── hierarchy.py           # Иерархия объектов')
doc.add_paragraph('│   │   ├── alternatives.py')
doc.add_paragraph('│   │   └── schemas/               # Схемы входных данных')
doc.add_paragraph('│   │       ├── __init__.py')
doc.add_paragraph('│   │       ├── product.py')
doc.add_paragraph('│   │       ├── article.py')
doc.add_paragraph('│   │       └── user.py')
doc.add_paragraph('│   │')
doc.add_paragraph('│   └── views/                       # Функции представления (рендеринг)')
doc.add_paragraph('│   │   ├── __init__.py')
doc.add_paragraph('│   │   ├── product.py')
doc.add_paragraph('│   │   ├── article.py')
doc.add_paragraph('│   │   ├── duplicates.py')
doc.add_paragraph('│   │   ├── user.py')
doc.add_paragraph('│   │   ├── index.py')
doc.add_paragraph('│   │   ├── login.py')
doc.add_paragraph('│   │   └── stuff.py')
doc.add_paragraph('│')
doc.add_paragraph('├── templates/                      # HTML-шаблоны Jinja2')
doc.add_paragraph('│   ├── base.html                  # Базовый шаблон')
doc.add_paragraph('│   ├── index.html                 # Главная страница')
doc.add_paragraph('│   ├── product.html              # Список продуктов')
doc.add_paragraph('│   ├── article.html           # Список статей')
doc.add_paragraph('│   ├── search_article.html   # Поиск статьи')
doc.add_paragraph('│   ├── article_versions.html # Версии статьи')
doc.add_paragraph('│   ├── article_journal.html # Журнал статей')
doc.add_paragraph('│   ├── duplicates.html      # Дубликаты')
doc.add_paragraph('│   ├── users.html           # Пользователи')
doc.add_paragraph('│   ├── add_user.html       # Добавление пользователя')
doc.add_paragraph('│   ├── auth_success.html   # Успешная авторизация')
doc.add_paragraph('│   └── render_auth_form.html # Форма авторизации')
doc.add_paragraph('│')
doc.add_paragraph('├── static/                          # Статические файлы')
doc.add_paragraph('│   ├── css/')
doc.add_paragraph('│   │   ├── base.css')
doc.add_paragraph('│   │   └── index.css')
doc.add_paragraph('│   └── js/')
doc.add_paragraph('│       └── menu.js')
doc.add_paragraph('│')
doc.add_paragraph('├── services/                       # Сервисы для работы с данными')
doc.add_paragraph('│   ├── __init__.py')
doc.add_paragraph('│   ├── services.py              # ParentsChildrenService')
doc.add_paragraph('│   └── mapping_config.py           # Конфигурация типов объектов')
doc.add_paragraph('│')
doc.add_paragraph('└── utils/                         # Утилиты')
doc.add_paragraph('    └── __init__.py')

doc.add_heading('5. ПРОЦЕСС ЗАПУСКА ПРИЛОЖЕНИЯ', level=1)

doc.add_paragraph(
    'Приложение запускается с помощью файла main.py. Ниже представлен подробный процесс запуска:'
)

doc.add_heading('5.1 Точка входа (main.py)', level=2)

doc.add_paragraph(
    'Файл main.py является точкой входа в приложение. Его содержимое:'
)

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('import uvicorn\n').bold = True
p.add_run('from core import app\n')
p.add_run('from core.settings import APP_HOST, APP_PORT\n')
p.add_run('\n')
p.add_run('if __name__ == \'__main__\':\n')
p.add_run('    uvicorn.run(app, host=APP_HOST,\n')
p.add_run('                port=APP_PORT)')

doc.add_paragraph()
doc.add_paragraph(
    'Процесс запуска:'
)

launch_steps = [
    'Импорт модуля uvicorn для запуска ASGI-приложения',
    'Импорт объекта app из пакета core',
    'Импорт настроек APP_HOST и APP_PORT из core.settings',
    'Запуск uvicorn.run() с переданным app и параметрами хоста и порта',
]

for i, step in enumerate(launch_steps, 1):
    p = doc.add_paragraph()
    p.add_run(f'{i}. ').bold = True
    p.add_run(step)

doc.add_heading('5.2 Инициализация приложения (core/core.py)', level=2)

doc.add_paragraph(
    'Файл core/core.py выполняет инициализацию FastAPI-приложения. Его задачи:'
)

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('1. Создание объекта FastAPI').bold = True
doc.add_paragraph('   app = FastAPI()')
doc.add_paragraph()

doc.add_paragraph('2. Настройка CORS (Cross-Origin Resource Sharing)')
p = doc.add_paragraph()
p.add_run('   app.add_middleware(CORSMiddleware, allow_origins=[...])')
doc.add_paragraph()

doc.add_paragraph('3. Настройка сессий (для хранения данных пользователя)')
p = doc.add_paragraph()
p.add_run('   app.add_middleware(SessionMiddleware, secret_key=SECRET_KEY_FOR_SESSION)')
doc.add_paragraph()

doc.add_paragraph('4. Подключение статических файлов (CSS, JS)')
p = doc.add_paragraph()
p.add_run('   app.mount("/static", StaticFiles(directory="static"))')
doc.add_paragraph()

doc.add_paragraph('5. Подключение роутеров')
p = doc.add_paragraph()
p.add_run('   app.include_router(product_router)')

doc.add_heading('6. КОНФИГУРАЦИЯ ПРИЛОЖЕНИЯ', level=1)

doc.add_paragraph(
    'Все настройки приложения хранятся в файле config.json. Этот файл загружается '
    'при старте приложения в core/settings.py.'
)

doc.add_paragraph()
config_table = doc.add_table(rows=15, cols=3)
config_table.style = 'Table Grid'
hdr = config_table.rows[0].cells
hdr[0].text = 'Секция'
hdr[1].text = 'Параметр'
hdr[2].text = 'Описание'

config_data = [
    ('app', 'APP_HOST', 'Хост для запуска (10.97.0.13)'),
    ('app', 'APP_PORT', 'Порт для запуска (7000)'),
    ('app', 'APP_NAME', 'Название приложения'),
    ('app', 'SECRET_KEY_FOR_SESSION', 'Ключ для шифрования сессий'),
    ('urls', 'products', 'URL внешнего API продуктов'),
    ('urls', 'articles', 'URL внешнего API статей'),
    ('urls', 'duplicates', 'URL внешнего API дубликатов'),
    ('urls', 'users', 'URL внешнего API пользователей'),
    ('oauth', 'SECRET_KEY', 'Client Secret (1c87b37a40ff490fb84c6b360ece7269)'),
    ('oauth', 'AUDIENCE', 'Client ID (851e145aa8ac4cecb648dad11342e9c6)'),
    ('oauth', 'ISSUER', 'KNID'),
    ('oauth', 'PROVIDER', 'https://id.kn.loc'),
    ('oauth', 'MIDDLEWARE_ACCESS_ENABLED', 'Включена ли проверка токенов'),
]

for i, (section, param, desc) in enumerate(config_data, 1):
    row = config_table.rows[i].cells
    row[0].text = section
    row[1].text = param
    row[2].text = desc

doc.add_heading('7. МАРШРУТИЗАЦИЯ И ЭНДПОИНТЫ', level=1)

doc.add_paragraph(
    'Все эндпоинты определены в директории api/routers/. Главный файл - __init__.py - '
    'объединяет все роутеры и назначает им префиксы.'
)

doc.add_paragraph()

router_details_table = doc.add_table(rows=15, cols=4)
router_details_table.style = 'Table Grid'
hdr = router_details_table.rows[0].cells
hdr[0].text = 'Префикс'
hdr[1].text = 'Файл'
hdr[2].text = 'Эндпоинт'
hdr[3].text = 'Описание'

router_details = [
    ('/product', 'product.py', 'GET /', 'Список номенклатуры изделий'),
    ('/article', 'articles.py', 'GET /', 'Список статей/объектов'),
    ('/article', 'articles.py', 'GET /search_article', 'Форма поиска'),
    ('/article', 'articles.py', 'GET /versions?art_id=<id>', 'Версии объекта'),
    ('/article', 'articles.py', 'GET /show_template/journal', 'Журнал БД'),
    ('/article', 'articles.py', 'POST /journal', 'Добавить в журнал'),
    ('/duplicate', 'duplicates.py', 'GET /', 'Список дубликатов'),
    ('/user', 'users.py', 'GET /user', 'Управление пользователями'),
    ('/login', 'login.py', 'POST /', 'Авто��из��ция'),
    ('/api/code', 'code.py', 'POST /', 'Обработка авторизации'),
    ('/logout', 'logout.py', 'GET /', 'Выход из системы'),
    ('/hierarchy', 'hierarchy.py', 'GET /<object_id>', 'Иерархия объекта'),
]

for i, row_data in enumerate(router_details, 1):
    row = router_details_table.rows[i].cells
    for j, text in enumerate(row_data):
        row[j].text = text

doc.add_heading('7.1 Детальное описание каждого эндпоинта', level=2)

doc.add_paragraph()

doc.add_paragraph('GET / (Главная страница)').bold = True
doc.add_paragraph('   Файл: api/routers/index.py')
doc.add_paragraph('   Описание: Отображает главную страницу с кнопкой входа. Если пользователь '
                 'уже аутентифицирован (есть user_id в сессии), перенаправляет на страницу успешной авторизации.')
doc.add_paragraph()

doc.add_paragraph('GET /product').bold = True
doc.add_paragraph('   Файл: api/routers/product.py')
doc.add_paragraph('   Описание: Получает параметры фильтрации из запроса, отправляет '
                 'GET-запрос к внешнему API продуктов, возвращает HTML-шаблон product.html '
                 'с таблицей изделий и формой фильтрации.')
doc.add_paragraph()

doc.add_paragraph('GET /article').bold = True
doc.add_paragraph('   Файл: api/routers/articles.py')
doc.add_paragraph('   Описание: Получает параметры фильтрации, запрашивает данные из '
                 'API статей, отображает таблицу статей с возможностью добавления в журнал.')
doc.add_paragraph()

doc.add_paragraph('GET /article/search_article').bold = True
doc.add_paragraph('   Файл: api/routers/articles.py')
doc.add_paragraph('   Описание: Отображает форму для поиска объекта по полю art_id.')
doc.add_paragraph()

doc.add_paragraph('GET /article/versions').bold = True
doc.add_paragraph('   Файл: api/routers/articles.py')
doc.add_paragraph('   Описание: Принимает параметр art_id, валидирует его, запрашивает '
                 'данные об объекте и его версиях, отображает карточку объекта.')
doc.add_paragraph()

doc.add_paragraph('GET /article/show_template/journal').bold = True
doc.add_paragraph('   Файл: api/routers/articles.py')
doc.add_paragraph('   Описание: Отображает форму для добавления записи в журнал БД.')
doc.add_paragraph()

doc.add_paragraph('POST /article/journal').bold = True
doc.add_paragraph('   Файл: api/routers/articles.py')
doc.add_paragraph('   Описание: Принимает art_id в теле запроса (JSON), добавляет '
                 'запись в журнал через внешнее API.')
doc.add_paragraph()

doc.add_paragraph('GET /duplicate').bold = True
doc.add_paragraph('   Файл: api/routers/duplicates.py')
doc.add_paragraph('   Описание: Отображает список дубликатов изделий с фильтрацией.')
doc.add_paragraph()

doc.add_paragraph('GET /user/user').bold = True
doc.add_paragraph('   Файл: api/routers/users.py')
doc.add_paragraph('   Описание: Интерфейс управления пользователями. Доступен только '
                 'для пользователей с именем admin, barankevich_aa, migunov_an, kozlova_ev.')
doc.add_paragraph()

doc.add_paragraph('POST /login').bold = True
doc.add_paragraph('   Файл: api/routers/login.py')
doc.add_paragraph('   Описание: Перенаправляет пользователя на форму авторизации '
                 '(OpenID Provider).')
doc.add_paragraph()

doc.add_paragraph('POST /api/code').bold = True
doc.add_paragraph('   Файл: api/routers/code.py')
doc.add_paragraph('   Описание: Обрабатывает данные авторизации от OpenID Provider, '
                 'создаёт сессию сuser_id и user_name, перенаправляет на страницу успешной авторизации.')
doc.add_paragraph()

doc.add_paragraph('GET /logout').bold = True
doc.add_paragraph('   Файл: api/routers/logout.py')
doc.add_paragraph('   Описание: Очищает сессию пользователя и перенаправляет на главную страницу.')
doc.add_paragraph()

doc.add_paragraph('GET /hierarchy/<object_id>').bold = True
doc.add_paragraph('   Файл: api/routers/hierarchy.py')
doc.add_paragraph('   Описание: Возвращает JSON с предками и потомками указанного объекта.')

doc.add_heading('8. ПРОЦЕСС АУТЕНТИФИКАЦИИ И АВТОРИЗАЦИИ', level=1)

doc.add_paragraph(
    'Проект использует OpenID Connect (OIDC) для аутентификации пользователей. '
    'Ниже представлена пошаговая схема процесса:'
)

doc.add_paragraph()

auth_steps_table = doc.add_table(rows=10, cols=2)
auth_steps_table.style = 'Table Grid'
auth_hdr = auth_steps_table.rows[0].cells
auth_hdr[0].text = 'Шаг'
auth_hdr[1].text = 'Описание'

auth_steps = [
    ('1', 'Пользователь открывает главную страницу (/)'),
    ('2', 'Нажимает кнопку "Войти", форма отправляется на POST /login'),
    ('3', 'Эндпоинт /login возвращает шаблон render_auth_form.html'),
    ('4', 'Шаблона содержит JavaScript, который автоматически отправляет форму '
         'на OpenID Provider (https://id.kn.loc/oidf/e1cib/oid2op?)'),
    ('5', 'Пользователь вводит логин/пароль на сайте провайдера'),
    ('6', 'Провайдер перенаправляет обратно на POST /api/code с данными авторизации'),
    ('7', 'Эндпоинт /api/code извлекает user_id и user_name, сохраняет в сессию'),
    ('8', 'Перенаправление на /auth_success, пользователь попадает в главное меню'),
]

for i, (step, desc) in enumerate(auth_steps, 1):
    row = auth_steps_table.rows[i].cells
    row[0].text = step
    row[1].text = desc

doc.add_heading('9. УПРАВЛЕНИЕ СЕССИЯМИ', level=1)

doc.add_paragraph(
    'Для хранения данных о пользователе используется SessionMiddleware из Starlette. '
    'Сессия хранится в cookies браузера и шифруется с помощью SECRET_KEY_FOR_SESSION.'
)

doc.add_heading('9.1 Данные, хранимые в сессии', level=2)

doc.add_paragraph('После успешной авторизации в сессии сохраняются следующие данные:')

session_table = doc.add_table(rows=3, cols=2)
session_table.style = 'Table Grid'
sess_hdr = session_table.rows[0].cells
sess_hdr[0].text = 'Ключ'
sess_hdr[1].text = 'Описание'

session_data = [
    ('user_id', 'Идентификатор пользователя (из openid.assoc_handle)'),
    ('user_name', 'Имя пользователя (из openid.claimed_id)'),
]

for i, (key, desc) in enumerate(session_data, 1):
    row = session_table.rows[i].cells
    row[0].text = key
    row[1].text = desc

doc.add_heading('9.2 Проверка авторизации', level=2)

doc.add_paragraph(
    'Большинство эндпоинтов содержат проверку наличия user_id в сессии. '
    'Если пользователь не аутентифицирован, происходит перенаправление на главную страницу.'
)

doc.add_paragraph()
code = doc.add_paragraph()
code.add_run('if not request.session.get(\'user_id\'):\n')
code.add_run('    return RedirectResponse(url="/")')

doc.add_heading('10. ВЗАИМОДЕЙСТВИЕ С ВНЕШНИМИ СЕРВИСАМИ', level=1)

doc.add_paragraph(
    'Приложение взаимодействует с backend-сервисами, размещёнными по адресу http://localhost:8001 '
    '(или http://10.97.0.13:8001). Для получения данных используется библиотека Requests.'
)

doc.add_heading('10.1 Внешние API и их эндпоинты', level=2)

api_table = doc.add_table(rows=10, cols=3)
api_table.style = 'Table Grid'
api_hdr = api_table.rows[0].cells
api_hdr[0].text = 'Внешний API'
api_hdr[1].text = 'Эндпоинт'
api_hdr[2].text = 'Назначение'

api_data = [
    ('Продукты', '/api/ips_products', 'Номенклатура изделий'),
    ('Статьи', '/api/ips_articles', 'Статьи/объекты'),
    ('Версии', '/api/ips_v_articles', 'Версии объектов'),
    ('Дубликаты', '/api/duplicate', 'Дубликаты изделий'),
    ('Пользователи', '/api/users', 'Список пользователей'),
    ('Журнал', '/api/ips_articles_journal', 'Журнал БД'),
    ('Техпроцессы', '/api/technical_processes_compound', 'Связи между объектами'),
]

for i, (service, endpoint, desc) in enumerate(api_data, 1):
    row = api_table.rows[i].cells
    row[0].text = service
    row[1].text = endpoint
    row[2].text = desc

doc.add_heading('10.2 Пример запроса к внешнему API', level=2)

doc.add_paragraph(
    'Ниже представлен пример кода, который выполняет запрос к внешнему API:'
)

doc.add_paragraph()
req_code = doc.add_paragraph()
req_code.add_run('import requests\n')
req_code.add_run('from core.utils.url import add_params\n')
req_code.add_run('from core.settings import URL_FOR_PRODUCTS\n')
req_code.add_run('\n')
req_code.add_run('# URL продукты из config.json\n')
req_code.add_run('url = URL_FOR_PRODUCTS\n')
req_code.add_run('\n')
req_code.add_run('# Параметры запроса\n')
req_code.add_run('params = {\n')
req_code.add_run("    'id_prod': '',\n")
req_code.add_run("    'name': 'test',\n")
req_code.add_run("    'limit': 100,\n")
req_code.add_run("    'offset': 0\n")
req_code.add_run('}\n')
req_code.add_run('\n')
req_code.add_run('# Добавление параметров к URL\n')
req_code.add_run('d_url = add_params(url=url, params=params, unique=True)\n')
req_code.add_run('\n')
req_code.add_run('# Выполнение GET-запроса\n')
req_code.add_run('response = requests.get(url=d_url)\n')
req_code.add_run('\n')
req_code.add_run('# Получение JSON-данных\n')
req_code.add_run('data = response.json()\n')
req_code.add_run('results = data.get("results", [])')

doc.add_heading('11. HTML-ШАБЛОНЫ И ПЕРЕДАЧА ДАННЫХ', level=1)

doc.add_paragraph(
    'Проект использует шаблонизатор Jinja2 для генерации HTML-страниц на стороне сервера (SSR).'
)

doc.add_heading('11.1 Структура шаблонов', level=2)

doc.add_paragraph(
    'Шаблоны организованы по принципу наследования. Базовый шаблон base.html содержит '
    'общую структуру страницы, а дочерние шаблоны расширяют его с помощью тега {% extend %}.'
)

template_structure_table = doc.add_table(rows=14, cols=2)
template_structure_table.style = 'Table Grid'
ts_hdr = template_structure_table.rows[0].cells
ts_hdr[0].text = 'Шаблон'
ts_hdr[1].text = 'Описание'

template_structure_data = [
    ('base.html', 'Базовый шаблон: меню, блок контента, блок ошибок'),
    ('index.html', 'Главная страница с формой входа'),
    ('render_auth_form.html', 'Форма авторизации (авто-submit)'),
    ('auth_success.html', 'Страница успешной авторизации'),
    ('product.html', 'Таблица изделий с фильтрами'),
    ('article.html', 'Таблица статей/объектов'),
    ('search_article.html', 'Форма поиска объекта по art_id'),
    ('article_versions.html', 'Карточка объекта с версиями'),
    ('article_journal.html', 'Форма добавления в журнал'),
    ('duplicates.html', 'Список дубликатов'),
    ('users.html', 'Список пользователей'),
    ('add_user.html', 'Интерфейс добавления пользователя'),
]

for i, (name, desc) in enumerate(template_structure_data, 1):
    row = template_structure_table.rows[i].cells
    row[0].text = name
    row[1].text = desc

doc.add_heading('11.2 Процесс рендеринга шаблона', level=2)

doc.add_paragraph(
    'Процесс передачи данных в шаблон включает следующие этапы:'
)

render_flow = [
    '1. Эндпоинт (например, /product) получает HTTP-запрос',
    '2. Выполняется валидация параметров запроса через схему (pydantic)',
    '3. Параметры извлекаются с помощью get_request_dict()',
    '4. Выполняется запрос к внешнему API (requests.get)',
    '5. Данные сохраняются в словарь kwargs',
    '6. Вызывается функция представления (view)',
    '7. Функция представления создаёт TemplateResponse с kwargs',
    '8. Jinja2 рендерит HTML с переданными данными',
    '9. Браузер получает готовый HTML',
]

for step in render_flow:
    doc.add_paragraph(step)

doc.add_heading('11.3 Пример функции представления', level=2)

doc.add_paragraph(
    'Ниже представлен пример функции представления для продуктов (api/views/product.py):'
)

doc.add_paragraph()
view_code = doc.add_paragraph()
view_code.add_run('from fastapi import Request\n')
view_code.add_run('from starlette.templating import Jinja2Templates\n')
view_code.add_run('\n')
view_code.add_run('templates = Jinja2Templates(directory="templates")\n')
view_code.add_run('\n')
view_code.add_run('def product_view(request: Request, params: dict, url: str, results: list,\n')
view_code.add_run('                 next: str, previous: str, count: int, dd: dict = {}):\n')
view_code.add_run('    kwargs = {\n')
view_code.add_run("        'request': request,      # Объект запроса\n")
view_code.add_run("        'params': params,       # Параметры запроса\n")
view_code.add_run("        'url': url,           # URL запроса к API\n")
view_code.add_run("        'results': results,      # Данные из API\n")
view_code.add_run("        'next': next,          # URL для след. страницы\n")
view_code.add_run("        'previous': previous,    # URL для пред. страницы\n")
view_code.add_run("        'count': count,        # Общее кол-во записей\n")
view_code.add_run("        'dd': dd,            # Значения фильтров\n")
view_code.add_run("        'active_page': 'product'  # Активная страница меню\n")
view_code.add_run('    }\n')
view_code.add_run('    response = templates.TemplateResponse("product.html", kwargs, status_code=200)\n')
view_code.add_run('    return response')

doc.add_heading('11.4 Теги Jinja2, используемые в шаблонах', level=2)

doc.add_paragraph(
    'В шаблонах используются следующие теги Jinja2:'
)

jinja_tags = [
    '{% extends "base.html" %} — наследование от базового шаблона',
    '{% block content %}...{% endblock %} — определение блока контента',
    '{% block error %}...{% endblock %} — блок для отображения ошибок',
    '{% for item in results %}...{% endfor %} — цикл по данным',
    '{% if condition %}...{% endif %} — условный оператор',
    '{{ variable }} — вывод переменной',
    '{{ dd.get("key") }} — получение значения из словаря',
]

for tag in jinja_tags:
    doc.add_paragraph(tag, style='List Bullet')

doc.add_heading('12. ПОТОК ДАННЫХ В ПРИЛОЖЕНИИ', level=1)

doc.add_paragraph(
    'Ниже представлен подробный поток данных в приложении на примере запроса списка продуктов:'
)

doc.add_paragraph()

data_flow_table = doc.add_table(rows=20, cols=2)
data_flow_table.style = 'Table Grid'
df_hdr = data_flow_table.rows[0].cells
df_hdr[0].text = 'Этап'
df_hdr[1].text = 'Описание'

data_flow = [
    ('1', 'Пользователь открывает в браузере URL http://10.97.0.13:7000/product'),
    ('2', 'Браузер отправляет HTTP GET-запрос на сервер'),
    ('3', 'Uvicorn принимает запрос и передаёт в FastAPI'),
    ('4', 'FastAPI ищет匹配的 роутер в router.product (файл product.py)'),
    ('5', 'Вызывается функция get_products()'),
    ('6', 'Проверяется сессия: если нет user_id — редирект на /'),
    ('7', 'Извлекаются параметры запроса (query params)'),
    ('8', 'Создаётся словарь параметров для внешнего API'),
    ('9', 'Вызов add_params() для формирования URL с параметрами'),
    ('10', 'requests.get() отправляет запрос к http://localhost:8001/api/ips_products'),
    ('11', 'Внешний API возвращает JSON с данными'),
    ('12', 'Извлекается поле "results" из ответа'),
    ('13', 'Вызывается функция product_view() с данными'),
    ('14', 'product_view() вызывает TemplateResponse с шаблоном product.html'),
    ('15', 'Jinja2 рендерит HTML, браузер получает страницу'),
]

for i, (step, desc) in enumerate(data_flow, 1):
    row = data_flow_table.rows[i].cells
    row[0].text = step
    row[1].text = desc

doc.add_heading('13. SERVICES (СЕРВИСЫ ДЛЯ РАБОТЫ С ДАННЫМИ)', level=1)

doc.add_paragraph(
    'В директории services находится класс ParentsChildrenService для получения '
    'иерархии об��ек��ов (предков и потомков).'
)

doc.add_heading('13.1 ParentsChildrenService', level=2)

doc.add_paragraph(
    'Сервис использует внешнее API technical_processes_compound для определения связей между объектами.'
)

doc.add_paragraph()
doc.add_paragraph('Основные методы:').bold = True

service_methods = [
    'get_hierarchy(object_id) — получение полной иерархии (предки + потомки)',
    'get_children(object_id) — получение потомков (идём вниз по дереву)',
    'get_parents(object_id) — получение предков (идём вверх по дереву)',
    '__get_object_description(object, object_type) — получение детального описания объекта',
]

for method in service_methods:
    doc.add_paragraph(method, style='List Bullet')

doc.add_heading('13.2 Конфигурация типов объектов', level=2)

doc.add_paragraph(
    'В файле services/mapping_config.py определены типы объектов и их маппинг:'
)

doc.add_paragraph()
map_code = doc.add_paragraph()
map_code.add_run('TYPE_META = {\n')
map_code.add_run("    'search/articles': {\n")
map_code.add_run("        'label': 'Статья',\n")
map_code.add_run("        'endpoint': '/ips_articles',\n")
map_code.add_run("        'fields': ['name', 'designatio']\n")
map_code.add_run('    },\n')
map_code.add_run("    'technical/product': {\n")
map_code.add_run("        'label': 'Техпроцесс',\n")
map_code.add_run("        'endpoint': '/technical_processes',\n")
map_code.add_run("        'fields': ['name', 'life_cycle_step_id']\n")
map_code.add_run('    },\n')
map_code.add_run('}\n')
map_code.add_run('\n')
map_code.add_run('LIFE_CYCLE_STEP_ID = {\n')
map_code.add_run("    1: 'В разработке',\n")
map_code.add_run("    2: 'Утверждён',\n")
map_code.add_run("    3: 'В производстве',\n")
map_code.add_run('}')

doc.add_heading('14. УТИЛИТЫ', level=1)

doc.add_paragraph(
    'В проекте есть несколько утилит для работы с данными:'
)

doc.add_heading('14.1 get_request_dict (core/utils/request.py)', level=2)

doc.add_paragraph(
    'Функция извлекает все параметры запроса в словарь. Если параметр повторяется, '
    'его значения собираются в список.'
)

doc.add_paragraph()
req_code = doc.add_paragraph()
req_code.add_run('def get_request_dict(request) -> dict:\n')
req_code.add_run('    result_dict = {}\n')
req_code.add_run('    for param in request.query_params._list:\n')
req_code.add_run('        # обработка параметров...\n')
req_code.add_run('    return result_dict')

doc.add_heading('14.2 add_params (core/utils/url.py)', level=2)

doc.add_paragraph(
    'Функция добавляет параметры к URL. Если unique=True, новые параметры заменяют старые.'
)

doc.add_paragraph()
url_code = doc.add_paragraph()
url_code.add_run('def add_params(url: Union[str, URL], params: dict, unique: bool) -> str:\n')
url_code.add_run('    # url — исходный URL\n')
url_code.add_run('    # params — словарь параметров для добавления\n')
url_code.add_run('    # unique — True: заменить, False: добавить\n')
url_code.add_run('    ...\n')
url_code.add_run('    return urlunparse(url_parts)')

doc.add_heading('14.3 TimedRoute (core/utils/route.py)', level=2)

doc.add_paragraph(
    'Класс для замера времени выполнения з��проса и логирования.'
)

doc.add_paragraph()
route_code = doc.add_paragraph()
route_code.add_run('class TimedRoute(APIRoute):\n')
route_code.add_run('    def get_route_handler(self) -> Callable:\n')
route_code.add_run('        # замер времени до и после выполнения\n')
route_code.add_run('        response.headers["X-Response-Time"] = str(duration)\n')
route_code.add_run('        # логирование в консоль')

doc.add_paragraph()

doc.add_paragraph('=== КОНЕЦ ДОКУМЕНТАЦИИ ===').bold = True
doc.add_paragraph()

doc.add_paragraph('Документация сгенерирована автоматически')
doc.add_paragraph('Дата: 2026')

output_path = os.path.join(os.path.dirname(__file__), 'project_documentation_detailed.docx')
doc.save(output_path)
print(f"Документация сохранена в: {output_path}")