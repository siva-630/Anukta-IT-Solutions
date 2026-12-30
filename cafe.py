menu ={
    'pizza':50,
    'burger':100,
    'drink':20,
    'chicken puff':50
    
}

print('welcome to cafe')

print('pizza:50\nburger:100\ndrink:20\nchicken puff:50')

order_item = input('Enter your item: ')

order_total=0

if order_item in menu:
    order_total += menu[order_item]
    order = input('Do you want anything else (Yes/No):')
    if order == 'Yes':
        order_item2 = input('Enter you second item:')
        if order_item2 in menu:
            order_total += menu[order_item2]
    
    
            print(f'Your order value: {order_total}')
            
    else:
        print(f'Your order value: {order_total}')
else:
    print('You enter a wrong item')