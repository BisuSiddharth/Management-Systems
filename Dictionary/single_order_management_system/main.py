# Basic Single Order Managament System using Hash Based Data Structures

import random

orders = { # orders with item ids
    101: 8012, 
    102: 7112, 
    103: 8901, 
    104: 8901, 
    105: 9012
}

order_status = {
    101: 'Queued',
    102: 'Done',
    103: 'Queued',
    104: 'Cancelled',
    105: 'Queued'
}

inventory = {
    8012: 10,
    9013: 5,
    7112: 8,
    8901: 3,
    9012: 6
}

items = { # items_ids and item_names
    8012 : "Samosa",
    9013 : "Aloo Chop",
    7112 : "Veg Patty",
    8901 : "Kachori",
    9012 : "Paneer Patty"
    }

item_ids = { # reverse lookup
    "Samosa" : 8012,
    "Aloo Chop" : 9013,
    "Veg Patty" : 7112,
    "Kachori" : 8901,
    "Paneer Patty" : 9012 
}

def addOrder(Order):

    if Order not in item_ids or inventory[item_ids[Order]] <= 0:
        print("Not Available")
        return None
    
    token = 100 + random.randint(10000, 99999)
    while token in orders:
        token = 100 + random.randint(10000, 99999) 

    orders[token] = item_ids[Order]
    order_status[token] = 'Queued'
    inventory[item_ids[Order]] -= 1 # Item in the inventory already reserved.

    return token


def completeOrder(preparedItem): # not need to check inventory as during addOrder only we checked inventory
    
    detkey = None

    for token in orders:
        if items[orders[token]].lower() == preparedItem.lower() and order_status[token] == 'Queued':
            detkey = token
            break
 
    if detkey is not None:
        order_status[detkey] = 'Done'
        return detkey
    else:
        print("Not required now!")
        return None


def searchOrder(customerToken):

    if customerToken in orders:
        print(f"Your Order[Token:{customerToken}], ItemName:{items[orders[customerToken]]}] is {order_status[customerToken]}!")
        return True

    else:
        print(f"Token[{customerToken}] not exists")
        return False


def cancelOrder(customerToken):

    if customerToken in orders:
        if order_status[customerToken] == 'Queued':
            inventory[orders[customerToken]] += 1
            order_status[customerToken] = 'Cancelled'
            print("Your Order is Cancelled!")
            return True

        elif order_status[customerToken] == 'Done':
            print("Already Delievered!")
            return False

        else:
            print('Already Cancelled')
            return False
    
    else:
        print(f"Token[{customerToken}] not exists")
        return False    


def displayOrder(token):

    if token in orders:
        item_name = items[orders[token]]
        print(f"Token: {token}, ItemName: {item_name}, Status: {order_status[token]}")
        return {'Token':token, 'Item_name':item_name, 'Status':order_status[token]}
    else:
        print("Token not exists!")
        return None


def displayAllOrders():
    if not orders:
        return None

    all_orders = []
    for token, item_id in orders.items():
        print(f"Token: {token}, Itemname: {items[item_id]}, Status: {order_status[token]}")
        all_orders.append({'Token': token, 'Item_name' : items[item_id], 'Status' : order_status[token]})
    return all_orders

def getOrderSummary():

    total_orders = len(orders)
    done = 0
    queued = 0

    for key in order_status:
        if order_status[key] == 'Queued':
            queued += 1
        elif order_status[key] == 'Done':
            done += 1
        else:
            continue
    cancelled = total_orders - queued - done

    print('''------ORDER SUMMARY------\n-------------------------''')
    print(f"Total Orders : {total_orders}")
    print(f"Completed Orders : {done}")
    print(f"Queued Orders : {queued}")
    print(f"Cancelled Orders : {cancelled}")
    print("-------------------------\n-------------------------\n")

getOrderSummary()
