import json
from urllib.request import Request, urlopen

BOOKS = [
    ("ვეფხისტყაოსანი", "შოთა რუსთაველი", 1712, 25),
    ("დიდოსტატის მარჯვენა", "კონსტანტინე გამსახურდია", 1939, 22.5),
    ("ჯაყოს ხიზნები", "მიხეილ ჯავახიშვილი", 1924, 18),
    ("დათა თუთაშხია", "ჭაბუა ამირეჯიბი", 1975, 30),
    ("მე, ბებია, ილიკო და ილარიონი", "ნოდარ დუმბაძე", 1960, 20),
    ("კაცია-ადამიანი?!", "ილია ჭავჭავაძე", 1863, 15),
    ("სამანიშვილის დედინაცვალი", "დავით კლდიაშვილი", 1897, 21),
]

for title, author, year, price in BOOKS:
    body = {"title": title, "author": author, "year": year, "price": price}
    request = Request(
        "http://127.0.0.1:8000/books",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urlopen(request) as response:
        print(response.status, response.read().decode())
