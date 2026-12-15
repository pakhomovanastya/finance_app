from peewee import *

# учётные данные лучше загружать из переменных окружения,а не хранить в исходном коде.
database = PostgresqlDatabase('app_finance', **{'host': 'localhost', 'port': 5432, 'user': 'user_app_finance', 'password': '0127'})

class UnknownField(object):
    def __init__(self, *_, **__): pass

class BaseModel(Model):
    """Базовая модель, связывающая остальные модели с базой данных"""
    class Meta:
        database = database

class UserApp(BaseModel):
    """Модель пользователя приложения"""
    email = CharField(unique=True)
    first_name = CharField()
    last_name = CharField()
    password = CharField()
    phone_number = CharField(max_length=55, null=True)

    class Meta:
        table_name = 'user_app'

class Category(BaseModel):
    """Категория, используемая для классификации расходов"""
    name = CharField(max_length=100)
    priority = IntegerField()

    class Meta:
        table_name = 'categories'

class Card(BaseModel):
    """Банковская карта, принадлежащая конкретному пользователю"""
    card_name = CharField(max_length=100)

    # связь с пользователем, которому принадлежит карта
    user = ForeignKeyField(column_name='user_id', field='id', model=UserApp)

    class Meta:
        table_name = 'cards'

class Expense(BaseModel):
    """Планируемые расходы"""
    category = ForeignKeyField(column_name='category_id', field='id', model=Category)
    month = SmallIntegerField()
    name = CharField()
    story = IntegerField(constraints=[SQL("DEFAULT 0")])
    summa = DecimalField(decimal_places=2, max_digits=12)
    user = ForeignKeyField(column_name='user_id', field='id', model=UserApp)
    year = SmallIntegerField()

    class Meta:
        table_name = 'expenses'

class Finance(BaseModel):
    """Фактические расходы"""
    # какая сумма когда потрачена и с какой карты
    card = ForeignKeyField(column_name='card_id', field='id', model=Card)
    created_at = DateTimeField(constraints=[SQL("DEFAULT CURRENT_TIMESTAMP")])
    category = ForeignKeyField(column_name='category_id', field='id', model=Category)
    summa = DecimalField(decimal_places=2, max_digits=12)

    class Meta:
        table_name = 'finance'

class PlanIncome(BaseModel):
    """Зарплата"""
    # план на доход сколько зарплаты
    month = SmallIntegerField()
    summa = DecimalField(decimal_places=2, max_digits=12)
    user = ForeignKeyField(column_name='user_id', field='id', model=UserApp)
    year = SmallIntegerField()

    class Meta:
        table_name = 'plan_income'
