# Meme Generator

Avtor: Teodor Rožej

Preprosta aplikacija za ustvarjanje meme-ov.
Dovoli samo zapis Top in Bottom text, na podano sliko od uporabnika.


## Zahteve

-Docker

## Lokalni zagon brez dockerja:

1. `python -m venv venv`
2. `source venv/bin/activate` (Linux/macOS) ali `venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. `python app.py`  # aplikacija na http://localhost:5000

## Zagon z Dockerjem 
1. `docker build -t meme-generator .`
2. `docker run -p 5000:5000 meme-generator`
3. Odpri http://localhost:5000