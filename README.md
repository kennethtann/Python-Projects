# Python Projects

A collection of small Python projects I built while learning: games, tools, GUI apps and simple automations.

## Games

| Project | What it does |
|---|---|
| `Blackjack.py` | Blackjack against the computer dealer |
| `Hangman.py` | Classic word-guessing game with ASCII art |
| `Higher Lower.py` | Guess which of two accounts has more followers |
| `Number Guess.py` | Guess the number, with easy and hard modes |
| `Blind Auction.py` | Secret bids; the highest bidder wins |

## Tools

| Project | What it does |
|---|---|
| `Calculator.py` | Command-line calculator that can chain operations |
| `Caesar.py` | Caesar cipher encoder and decoder |
| `Coffee Machine.py` | Simulated coffee machine with resources and coins |
| `Password Generator.py` | Random passwords from letters, numbers and symbols |

## GUI apps (tkinter)

| Project | What it does |
|---|---|
| `Password Manager.py` | Generates passwords and saves them to `data.txt` |
| `Password Manager (JSON).py` | Same idea, saving to `data.json` instead |
| `Flash Card Project/` | French–English flash cards that remember the words you still need to learn |
| `Quiz App/` | True/false trivia quiz |

## Automations

| Project | What it does |
|---|---|
| `Automated Birthday Wisher Email/` | Emails a birthday letter to people in `birthdays.csv` on their birthday |
| `Automated Monday Motivation Email/` | Sends a random motivational quote every Monday |
| `ISS Overhead Alert.py` | Emails you when the International Space Station is overhead at night |

The email projects need your own sender address and an app password filled in where the code says so. Never commit real passwords.

## Running

Most scripts run with `python "<file>.py"`. Some games import `replit` (for clearing the screen) and the GUI apps use `tkinter`, `pandas` and `pyperclip`:

```bash
pip install replit pandas pyperclip requests
```
