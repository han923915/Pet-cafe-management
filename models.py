import csv

#menustorage for manage products
class MenuStorage():
    def get_all_records(self):
        items = []
        with open('MENU.csv','r',newline='') as file:
            menu_data = csv.reader(file)

#skip the header row of the csv file.
#reference: https://evanhahn.com/python-skip-header-csv-reader/
            next(menu_data)
#add each menu item to the list
            for row in menu_data:
                items.append(row)
        return items

    def get_record(self,item_id):
        items = self.get_all_records()
#find the item with matching item id
        for row in items:
            if row[0] == item_id:
                return row

    def save_record(self,record):
        items = self.get_all_records()
        item_id = record[0]
#add a new item id if id does not already exist
        if self.get_record(item_id) == None:
            items.append(record)

        else:
            for row in items:
                if row[0] == item_id:
                    row[1] = record[1]
                    row[2] = record[2]
                    row[3] = record[3]
                    row[4] = record[4]
                    row[5] = record[5]
#write the updated menu back to the csv file
        with open('MENU.csv','w',newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Item ID","Name","Category","Allergens","Price","Available"])
            writer.writerows(items)

    def delete_record(self,item_id):
        items = self.get_all_records()
        remain_items = []

        for row in items:
            if row[0]!= item_id:
                remain_items.append(row)

        with open('MENU.csv','w',newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Item ID","Name","Category","Allergens","Price","Available"])
            writer.writerows(remain_items) 

#read menu items from another csv file
    def import_csv(self,filename):
        with open(filename,'r',newline='')as file:
            menu_data = csv.reader(file)
            next(menu_data)

            for row in menu_data:
                if self.get_record(row[0]) == None:
                    self.save_record(row)

#orderstorage for manage the save orders
class OrderStorage():

    def get_all_records(self):
        orders = []
        with open('ORDERS.csv','r',newline='') as file:
            order_data = csv.reader(file)
#skip the header because it is not order data
            next(order_data)
            for row in order_data:
                orders.append(row)
        return orders

#similar to menustorage, but one order could have multiple items
    def get_record(self,order_id):
        orders = self.get_all_records()
        result = []
#find all items that belong to this order
        for row in orders:
            if row[0] == order_id:
                result.append(row)

        return result

    def save_record(self,record):
        orders = self.get_all_records()
        first_row = record[0]
        order_id = first_row[0]

        new_orders = []
        for row in orders:
            if row[0]!=order_id:
                new_orders.append(row)

        for row in record:
            new_orders.append(row)

        orders = new_orders

#save all orders back to the csv file
        with open('ORDERS.csv','w',newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Order ID","Item ID","Name","Quantity","Price","Subtotal","Status"])
            writer.writerows(orders)

    def delete_record(self,order_id):
        orders = self.get_all_records()
        remain_orders = []

        for row in orders:
            if row[0]!=order_id:
                remain_orders.append(row)

#save the remaining orders back to the file
        with open('ORDERS.csv','w',newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Order ID","Item ID","Name","Quantity","Price","Subtotal","Status"])
            writer.writerows(remain_orders)
            