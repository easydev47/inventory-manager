import json

products = []


# 1st
def add_product():
    name = input('Enter product name: ').title().strip()
    if name.strip() == '' :
         return False
   
    for product in products:
        if product['name'].lower() == name.lower():
             return None
    try:
        price = int(input('Enter product price: '))
        
        quantity = int(input('Enter product quantity: '))
    except ValueError:
        return False
    if price <= 0 or quantity < 0:
        return False
        
    products.append({'name': name, 'price': price, 'quantity': quantity})
    return True
 


def save_products():
    with open('Inventory.json', 'w') as f:
        json.dump(products, f)


def view_products():
            if not products:
                print('Inventory is empty')
                return
            for product in products:
                print(f"Name:{product['name']}\nQuantity: {product['quantity']}\nPrice:{product['price']}")



def search_product():
    name = input('Enter product name: ').strip().title()
    for product in products:
        if product['name'] == name:
            print(product['name'], '–', product['price'], '–', product['quantity'])
            return True
    print('product not found')


def update_stock():
    name = input('Enter product name: ').title()
    for product in products:
        if product['name'] == name:
            print('1. recieving stock\n2. Items sold')
            try:
                choice = int(input('choose: '))
            except ValueError:
                print('invalid number')
                return
            if choice == 1:
                try:
                    added_quantity = int(input('Enter quantity to add: '))
                except ValueError:
                    print('please enter a number')
                    return
                if added_quantity <= 0:
                    print('Invalid number')
                    return

                product['quantity'] += added_quantity
                print('added!')
                return True

            elif choice == 2:
                try:
                    sold_quantity = int(input('Enter quantity sold: '))
                except ValueError:
                    print('Invalid number')
                    return
                if sold_quantity <= 0:
                    print('Invalid number')
                    return
                if sold_quantity > product['quantity']:
                    print('Not enough stock')
                    return
                product['quantity'] -= sold_quantity
                print('sealed')
                return True

            print('Invalid number')
            return

    print('product not found')
    return False


def low_stock():
    found = False
    for product in products:
        if product['quantity'] < 5:
            print(product['name'],':',product['quantity'])
            found = True 
            
    if not found:
        print('There are no low-stock products')


def total_stock():
    total = 0
    for product in products:
        total_inventor = product['price'] * product['quantity']
        total += total_inventor
        print(product['name'], '–', total_inventor)
    print('Total:', total)


def load_products():
    try:
        with open('Inventory.json', 'r') as f:
            products.clear()
            products.extend(json.load(f))

    except FileNotFoundError:
        with open('Inventory.json','w') as f:
            json.dump([] , f)
    except json.JSONDecodeError:
        print('Invalid JSON Data')


load_products()

while True:
    print(
        '1. Add a product\n2. View inventory\n3. Search for a product\n4. Update stock\n5. Low-stock alerts\n6. Calculate inventory value\n7. Exit'
    )
    try:
        choice = int(input('Choose a number: '))
    except ValueError:
        print('invalid number')
        continue
    if choice == 1:
        added = add_product()
        if added:
            save_products()
        elif added == None:
            print('Duplicate name')
        else:
            print('Invalid input')
            
    elif choice == 2:
        view_products()
    elif choice == 3:
        search_product()
    elif choice == 4:
        updated = update_stock()
        if updated:
            save_products()
    elif choice == 5:
        low_stock()
        
    elif choice == 6:
        total_stock()
    elif choice == 7:
        break
    else:
        print('Invalid number')
        

        