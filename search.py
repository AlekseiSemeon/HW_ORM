import sqlalchemy
from sqlalchemy.orm import sessionmaker
from models import Publisher, Shop, Book, Stock, Sale


login = input('Введите логин: ')
password = input('Введите пароль: ')

DSN = f'postgresql://{login}:{password}@localhost:5432/library'
engine = sqlalchemy.create_engine(DSN)

Session = sessionmaker(bind=engine)
session = Session()

def search(pub):
    """Функция поиска информации по издателю"""

    query = session.query(Book.title, Shop.name, Sale.price, Sale.date_sale).select_from(Shop).join(Stock).join(Book).join(Publisher).join(Sale)
    if pub.isdigit():
        query = query.filter(Publisher.id == pub).all()
    else:
        query = query.filter(Publisher.name == pub).all()
    for t, n, p, ds in query:
        print(f"{t} | {n} | {p} | {ds}")

publisher = input('Введите ID издателя или его название ')

search(publisher)
