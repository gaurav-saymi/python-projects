inventory = {
    1001: {'product': 'Laptop', 'quantity': 15, 'price': 999.99},
    1002: {'product': 'Wireless Mouse', 'quantity': 50, 'price': 19.99},
    1003: {'product': 'Monitor', 'quantity': 12, 'price': 249.99},
}

order_history = [
    {
        'order_id': 1,
        'products': [
            {'product_id': 1001, 'quantity': 1},
            {'product_id': 1002, 'quantity': 2},
        ],
        'discount_code': 'fCC2026',
        'status': 'queued',
    },
    {
        'order_id': 2,
        'products': [
            {'product_id': 1002, 'quantity': 1},
            {'product_id': 1003, 'quantity': 20},
        ],
        'discount_code': 'WELCOME5',
        'status': 'queued',
    },
    {
        'order_id': 3,
        'products': [
            {'product_id': 1003, 'quantity': 1},
            {'product_id': 1002, 'quantity': 1},
        ],
        'discount_code': 'SAVE15',
        'status': 'queued',
    },
    {
        'order_id': 4,
        'products': [
            {'product_id': 1001, 'quantity': 1},
            {'product_id': 9999, 'quantity': 1},
        ],
        'discount_code': None,
        'status': 'queued',
    },
    {
        'order_id': 5,
        'products': [
            {'product_id': 1002, 'quantity': 1},
            {'product_id': 1003, 'quantity': 1},
        ],
        'discount_code': 'fCC2026',
        'status': 'queued',
    },
]

discount_codes = {
    'fCC2026': 0.10,
    'WELCOME5': 0.05,
    'SAVE15': 0.15,
    'SUMMER20': 0.20,
}

def find_order(order_id, order_history):
    for index, item in enumerate(order_history): # using a loop with enumerate to get the index and value at the index
        if order_id == order_history[index]['order_id']: # using if statement to check if the given order_id is equal to the value at current index with key order_id in the list.
            return item
    else: # raising value error if the order is not found
        raise ValueError(f'Order ID {order_id} not found in order history.')
        
print(find_order(3, order_history))

# order is a dictionary. Given in the data description for lab in freeCodeCamp
def verify_availability(order, inventory):
    # for item in order.keys():
    #     print('Printing keys of Order dictionary:', item)
    #     if item == 'products':
    #         print(f'Printing value of order["products"] if item is equal to products:{order[item]}')  
    #         print(f'Printing the product id: {order[item][0]['product_id']}')  

    # making the above loop into a list comprehension to get the product id
    # product_id = [order[item][0]['product_id'] for item in order.keys() if item == 'products']
    # print(product_id)
    # product_ordered = [order[item][0]['quantity'] for item in order.keys() if item == 'products']
    # print(product_ordered)   

    # for item in product_id:
    #     if item not in inventory.keys():
    #         raise ValueError(f'Product ID {item} is not in the inventory.')

    # # creating a loop to get the quantity of item in inventory
    # # for item in product_id:
    # #     if item in inventory.keys():
    # #         print(inventory[item])
    # #         print(inventory[item]['quantity'])

    # # turning the above loop into a list comprehension to return the quantity of the item in order
    # available_quantity = [inventory[item]['quantity'] for item in product_id if item in inventory.keys()]
    # print(available_quantity)

    # if product_ordered > available_quantity:
    #     raise ValueError(f'Insufficient stock for product ID {item}: requested {product_ordered}, available {available_quantity}.')

    # looping through the products inside order dictionary
    for item in order['products']:
        print(item)
        if item['product_id'] not in inventory: # checking if the product id exists in the inventory dictionary
            raise ValueError(f"Product ID {item['product_id']} is not in the inventory.")

        # checking if the quantity ordered is greater than what we have
        # we can also assign the item['product_id'] to a variable if needed to make it easier to understand.
        if item['quantity'] > inventory[item['product_id']]['quantity']: 
            raise ValueError (f"Insufficient stock for product ID {item['product_id']}: requested {item['quantity']}, available {inventory[item['product_id']]['quantity']}.")
   
        


order1 = {
    'order_id':1,
    'products':[
        {'product_id':1001, 'quantity':50},
    ],
    'discount_code':'fCC2026',
    'status':'queued',
}

verify_availability(order1, inventory)

# creating a function to check if the discount code is valid, exists in discount code dictionary or if it is None
def get_discount_rate(order, discount_code):
    if order['discount_code'] is None:
        return 0.0
    if order['discount_code'] not in discount_code.keys():
        raise ValueError(f"Invalid discount code: {order['discount_code']}.")
    else:
        return discount_code[order['discount_code']]
