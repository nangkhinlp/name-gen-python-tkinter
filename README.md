# Random Name Generator

A small desktop app that makes up a random name each time you click a button. It mixes first and last names from a list of puns, so you get results like "Stan Major" or "Crystal Nap".

Built with Python and Tkinter.

![Random Name Generator window](Screenshot.png)

## Requirements

- Python 3
- Tkinter

## Run it

Download or clone this repository, open a terminal in the project folder, and run:

```
python app.py
```

## How it works

1. `name_gen.py` reads `name_data_raw.txt` and splits each line into a first name and a last name.
2. When you click **Generate Name**, it picks one first name and one last name at random.
3. `app.py` shows the result, replacing the previous name.

The included list has 20 names, which gives 400 possible combinations.

## Files

| File | Purpose |
| --- | --- |
| `app.py` | The window, button and name label |
| `name_gen.py` | Loads the names and generates a random one |
| `name_data_raw.txt` | The list of names |
