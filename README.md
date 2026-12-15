# Приложение для учёта личных финансов

Десктопное приложение для учёта и планирования личных финансов. Позволяет вести список расходов, добавлять банковские карты и записывать планируемые доходы.

## Скриншоты

### План расходов

<img src="screenshots/plan.png" width="600">

### Добавление расхода

![Добавление расхода](screenshots/add_expense.png)

### Учёт финансов

![Учёт финансов](screenshots/finance.png)

## Возможности

- Регистрация и авторизация пользователей.
- Просмотр и редактирование личных данных.
- Добавление банковских карт.
- Создание, редактирование и удаление планируемых расходов.
- Выбор категорий расходов.
- Добавление финансовых операций.
- Учёт запланированных доходов.

## Технологии

- Python
- Kivy и KivyMD
- PostgreSQL
- Peewee ORM
- Argon2

## Структура проекта

| Папка или файл | Назначение |
|---|---|
| `main.py` | Запуск приложения и подключение экранов |
| `main.kv` | Основная разметка интерфейса и ScreenManager |
| `menu.kv` | Нижнее меню навигации |
| `database/models.py` | Модели и подключение к базе данных |
| `user/` | Регистрация, вход, аккаунт и банковские карты |
| `plan/` | Просмотр, добавление и редактирование планируемых расходов |
| `finance/` | Учёт расходов и планируемых доходов |
| `notification.py` | Всплывающие уведомления |
| `images/` | Изображения и иконки интерфейса |
| `screenshots/` | Скриншоты приложения |

personal-finance-app/                   
│                           
├── database/                   
│   └── models.py                       
│                   
├── finance/                    
│   ├── finance.py                  
│   ├── finance.kv                      
│   ├── finance_add.py                      
│   ├── finance_add.kv                  
│   ├── plan_income_add.py                      
│   └── plan_income_add.kv                      
│                       
├── plan/                       
│   ├── plan.py                     
│   ├── plan.kv                     
│   ├── plan_add_expense.py                     
│   ├── plan_add_expense.kv                     
│   ├── plan_edit_expense.py                        
│   └── plan_edit_expense.kv                        
│                       
├── user/                       
│   ├── login.py                        
│   ├── registration.py                     
│   ├── registration.kv                     
│   ├── account.py                      
│   ├── account.kv                      
│   ├── card_add.py                     
│   └── card_add.kv                     
│                       
├── images/                     
├── screenshots/                        
│                       
├── main.py                     
├── main.kv                     
├── menu.kv                     
├── notification.py                     
└── README.md                       

Файлы `.py` отвечают за логику приложения, а файлы `.kv` — за расположение и оформление элементов интерфейса.

## Запуск

Для работы приложения необходимы Python и PostgreSQL.

Установить используемые библиотеки:

```bash
pip install kivy kivymd peewee psycopg2-binary argon2-cffi
```

Перед запуском нужно настроить подключение к PostgreSQL и подготовить базу данных с необходимыми таблицами.

Запустить приложение:

```bash
python main.py
```