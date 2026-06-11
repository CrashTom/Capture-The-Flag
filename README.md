# hack{flag} — Piattaforma CTF
 
Piattaforma web per competizioni **Capture The Flag (CTF)** sviluppata in Python con Flask. Gli utenti possono registrarsi, accedere e risolvere quattro sfide di cybersecurity. Ogni sfida corretta assegna punti visibili in una classifica in tempo reale.
 
> Progetto realizzato come capolavoro per l'esame di qualifica — Classe 4EI, indirizzo Informatica (IeFP).
 
---
 
## Sfide disponibili
 
| # | Nome | Categoria | Difficoltà | Punti |
|---|------|-----------|------------|-------|
| 1 | inject me | Web Hacking | ⭐⭐ | 100 |
| 2 | caesar's ghost | Crittografia | ⭐ | 75 |
| 3 | invisible ink | Steganografia | ⭐⭐ | 150 |
| 4 | unreadable.py | Reverse Engineering | ⭐⭐⭐ | 200 |
 
---
 
## Tecnologie utilizzate
 
- **Python 3** — linguaggio principale
- **Flask** — framework web
- **SQLite** — database per utenti e punteggi
- **Jinja2** — template engine per le pagine HTML
- **hashlib** — hashing SHA-256 delle password
---
 
## Struttura del progetto
 
```
capolavoro/
├── app.py              # logica principale
├── database.py         # creazione del database
├── genera_testo.py     # genera il testo con caratteri invisibili
├── ctf.db              # database SQLite
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── challenge.html
│   └── scoreboard.html
└── static/
```
 
---
 
## Installazione e avvio
 
### Requisiti
- Python 3.x — [python.org](https://python.org) (spuntare "Add to PATH" durante l'installazione)
### Passaggi
 
```bash
# 1. Clona il repository
git clone https://github.com/tuo-username/capolavoro.git
cd capolavoro
 
# 2. Installa Flask
pip install flask
 
# 3. Crea il database (solo la prima volta)
py database.py
 
# 4. Avvia il server
py app.py
```
 
Apri il browser su **http://127.0.0.1:5000**
 
---
 
## Come giocare
 
1. Registrati con un nuovo account
2. Accedi con le tue credenziali
3. Scegli una sfida dalla dashboard
4. Leggi la descrizione e trova la flag
5. Inserisci la flag nel formato `flag{...}` e guadagna i punti
6. Controlla la tua posizione nella classifica
> Consiglio: inizia da **caesar's ghost** (⭐) e scala fino a **unreadable.py** (⭐⭐⭐)
