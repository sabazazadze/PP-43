# Books API

## გაშვება
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

createdb -U postgres -E UTF8 -T template0 books_db
```
თუ თქვენი მომხმარებელი/პაროლი არ არის postgres/postgres, შეცვალეთ
`database.py`-ში ან მიუთითეთ `DATABASE_URL` გარემოს ცვლადი.

```bash
alembic upgrade head
uvicorn main:app --reload
python seed.py                    
```

## შემოწმება: http://127.0.0.1:8000/docs
| მოთხოვნა | მოსალოდნელი |
|---|---|
| POST /books | 201 |
| GET /books | 200, სია |
| GET /books/1 | 200 |
| PUT /books/1 (ყველა ველი) | 200 |
| PATCH /books/1 `{"price": 27}` | 200, იცვლება მხოლოდ ფასი |
| DELETE /books/1 | 204 |
| GET /books/1 (წაშლის შემდეგ) | 404 |
| GET /books?price_from=20&price_to=25&page=1&size=3 | პირველი 3 წიგნი ამ შუალედში |
| POST /books ცარიელი title-ით | 422 |
