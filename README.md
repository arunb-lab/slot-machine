# slot-machine
# Python Slot Machine

A simple slot machine game built with Python as a fun December project.

The game runs in the terminal and lets you deposit money, place bets, spin the reels, and withdraw your winnings. You can bet on up to three horizontal lines and try your luck at matching symbols.

## Features

- 3x3 slot machine
- Random symbol generation
- Betting on up to three lines
- Custom bet amounts
- Deposit and withdraw balance
- Automatic calculation of winnings
- Input validation
- Option to add more balance when you run out

## How It Works

The game starts by asking you to deposit an initial balance. You can then choose how many lines you want to bet on and how much you want to bet per line.

After placing your bet, the slot machine generates random symbols. If all three symbols in a selected horizontal line match, you win based on the symbol's multiplier.

You can continue playing, withdraw your balance when eligible, or quit the game whenever you want.

## Symbol Values

| Symbol | Count | Multiplier |
|:---:|---:|---:|
| A | 2 | 5x |
| B | 4 | 4x |
| C | 6 | 3x |
| D | 8 | 2x |

## Requirements

- Python 3.x

No external libraries are required.

## Installation

Clone the repository:

```bash
git clone https://github.com/arunb-lab/python-slot-machine.git
```

Navigate to the project directory:

```bash
cd python-slot-machine
```

Run the game:

```bash
python main.py
```

## Project Structure

```text
python-slot-machine/
│
├── main.py
└── README.md
```

## About

This project was built as a small December coding project to practice Python fundamentals, including functions, loops, dictionaries, randomization, and input validation.

Feel free to explore the code, try the game, or suggest improvements.

## Author

Arun Baral

GitHub: https://github.com/arunb-lab
