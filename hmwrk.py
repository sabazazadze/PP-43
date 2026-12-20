from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
def root():
    return {"message": "ჩემი პირველი API მუშაობს!"}

@app.get("/about-me")
def about_me():
    return {"name": "ნინო", "city": "თბილისი", "hobbies": ["კითხვა", "ჭადრაკი", "პროგრამირება"]}

@app.get("/square/{number}")
def square(number: int):
    return {"number": number, "square": number ** 2}

@app.get("/is-even/{number}")
def is_even(number: int):
    return {"number": number, "is_even": number % 2 == 0}

GREETINGS = {"ka": "გამარჯობა", "en": "Hello", "de": "Hallo"}

@app.get("/greet")
def greet(name: str, lang: str = "ka"):
    if lang not in GREETINGS:
        raise HTTPException(status_code=400, detail=f"ენა: '{lang}'' არ არის ხელმისაწვდომი")
    return {"greeting": f"{GREETINGS[lang]}, {name}"}
