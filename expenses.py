def read_expenses():
    items=[]
    try:
        with open('market.txt', 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                parts = line.split(';')
                price = float(parts[1])
                items.append((parts[0], price))
            return items
    except FileNotFoundError:
        return items


def ask_name():
    while True:
        product_name = input('Please enter the product name: ').strip()
        if product_name == '':
            print('Please enter a product name')
        elif ';' in product_name:
            print('The name cannot contain ;')
        else:
            return product_name


def ask_price():
    while True:
        try:
            product_price = float(input('Please enter the product price: '))
            if product_price <= 0:
                print('Please enter a positive number')
            else:
                return product_price
        except ValueError:
            print('Please enter a numeric value of price')


def add_expense():
    product_name = ask_name()
    product_price = ask_price()
    with open('market.txt', 'a', encoding='utf-8') as file:
        file.write(f'{product_name};{product_price}\n')


def show_expenses():
    items = read_expenses()
    total = 0
    if not items:
        print('Market is empty')
    else:
        for number, (name, price) in enumerate(items, 1):
            total += price
            print(f'{number}. {name}: {price}')
        print(f'Total: {total}')


def get_most_expensive(items):
    best = items[0]
    for item in items:
        if item[1] > best[1]:
            best = item
    return best


def delete_expense():
    items = read_expenses()
    if not items:
        print('Market is empty')
    else:
        for number, (name, price) in enumerate(items, 1):
            print(f'{number}. {name}: {price}')
        try:
            user_delete = int(input('Delete expense: '))
            if user_delete < 1 or user_delete > len(items):
                print(f'Please enter a number from 1 to {len(items)}')
            else:
                number = user_delete - 1
                items.pop(number)
                with open('market.txt', 'w', encoding='utf-8') as file:
                    for name, price in items:
                        file.write(f'{name};{price}\n')
        except ValueError:
            print('Please enter a number')


menu = ['Add expense', 'Show all', 'Most expensive', 'Delete expense', 'Exit']
while True:
    for num, menu_item  in enumerate(menu, 1):
        print(f'{num}. {menu_item}')
    try:
        user_input = int(input('Choice: '))
        if user_input == 1:
            add_expense()
        elif user_input == 2:
            show_expenses()
        elif user_input == 3:
            items = read_expenses()
            if not items:
                print('Market is empty')
            else:
                name, price = get_most_expensive(items)
                print(f'Most expensive: {name}, {price}')

        elif user_input == 4:
            delete_expense()
        elif user_input == 5:
            break
        else:
            print(f'Please enter a number from 1 to {len(menu)}')
    except ValueError:
        print('Please enter a number')