import json
import sqlalchemy
from sqlalchemy.orm import sessionmaker
from models import create_tables, Publisher, Shop, Book, Stock, Sale

login = input('Введите логин: ')
password = input('Введите пароль: ')

DSN = f'postgresql://{login}:{password}@localhost:5432/library'
engine = sqlalchemy.create_engine(DSN)
create_tables(engine)

Session = sessionmaker(bind=engine)
session = Session()


with open('fixtures/tests_data.json', 'r', encoding="utf-8") as fd:
    data = json.load(fd)

for r in data:
    model = {
        'publisher': Publisher,
        'shop': Shop,
        'book': Book,
        'stock': Stock,
        'sale': Sale,
    }[r.get('model')]
    session.add(model(id=r.get('pk'), **r.get('fields')))

session.commit()
