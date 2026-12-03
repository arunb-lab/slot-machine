import random

MAX_LINES = 3
MAX_BATE = 100
MIN_BATE = 1
WITHDRAW_MIN = 50

ROWS = 3
COLS = 3

symbol_count = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}

symbol_value = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2
}

def check_winnings(columns, lines, bet, values):
    winnings = 0
    winnings_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winnings_lines.append(line + 1)
            
            
            
    return winnings, winnings_lines

            

def get_machine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, count in symbols.items():
        for _ in range(count):
            all_symbols.append(symbol)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)
    return columns

def print_slot_machine(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end=" | ")
            else:
                print(column[row])
                

def deposit():
    while True:
        amount = input("What amount would you like to deposit ? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Amount must be greater then 0")
        else:
            print("Please enter a number")    
    return amount

def number_of_lines():
    while True:
        lines = input("Enter the number of lines to bet on.(1-" + str(MAX_LINES) + ")? ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <=   MAX_LINES:
                break
            else:
                print("Enter a valid number of lines.")
        else:
            print("Please enter a number")    
    return lines

def get_bet():
    while True:
        amount = input("What amount would you like to bet on each line? $")
        if amount.isdigit():
            amount = int(amount)
            if MIN_BATE <= amount <= MAX_BATE:
                break
            else:
                print(f"Amount must be between ${MIN_BATE} - ${MAX_BATE}")
        else:
            print("Please enter a number")    
    return amount

def ask_to_add_balance():
    while True:
        ans = input("Do you want to add balance? (y/n) ").strip().lower()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        print("Please enter y or n")


def withdraw(balance):
    while True:
        amount = input(f"How much would you like to withdraw? (max ${balance}) $")
        if amount.isdigit():
            amount = int(amount)
            if amount <= 0:
                print("Amount must be greater then 0")
            elif amount > balance:
                print(f"You can't withdraw more than your balance of ${balance}")
            else:
                return amount
        else:
            print("Please enter a number")


def spin(balance):
    while True:
        lines = number_of_lines()
        if MIN_BATE * lines > balance:
            print(f"You need at least ${MIN_BATE * lines} to bet on {lines} lines. Your balance is ${balance}.")
        else:
            break

    while True:
        bet = get_bet()
        total_bet = bet * lines
        if total_bet > balance:
            print(f"You don't have enough balance to bet that amount, Your current balance is ${balance}")
        else:
            break

    print(f"You are betting ${bet} on {lines} lines. Total bet is equal to ${total_bet}")

    slots = get_machine_spin(ROWS, COLS, symbol_count)
    print_slot_machine(slots)
    winnings, winning_lines = check_winnings(slots, lines, bet, symbol_value)
    print(f"You won ${winnings}.")
    if winning_lines:
        print("YOU WON ON LINES:", *winning_lines)
    return winnings - total_bet


def main():
    balance = deposit()
    withdrawn = 0
    while True:
        if balance < MIN_BATE:
            print(f"You are out of balance. You need at least ${MIN_BATE} to play.")
            if ask_to_add_balance():
                balance += deposit()
                continue
            else:
                break

        print(f"Current Balance is ${balance}")
        can_withdraw = balance > WITHDRAW_MIN
        if can_withdraw:
            ans = input("Press Enter to Play (w to withdraw, q to quit).")
        else:
            ans = input("Press Enter to Play (q to quit).")
        ans = ans.strip().lower()

        if ans == "q":
            break

        if ans == "w":
            if can_withdraw:
                amount = withdraw(balance)
                balance -= amount
                withdrawn += amount
                print(f"You withdrew ${amount}. Total withdrawn so far is ${withdrawn}")
            else:
                print(f"You need more than ${WITHDRAW_MIN} to withdraw. Your balance is ${balance}.")
            continue

        balance += spin(balance)

    if withdrawn:
        print(f"You Withdrew ${withdrawn} In Total")
    print(f"You Left With ${balance}")


main()
