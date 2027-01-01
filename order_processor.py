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
        
print(find_order(1, order_history))