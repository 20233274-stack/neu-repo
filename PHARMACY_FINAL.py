class Medicine:
    def __init__(self, name , price , qunatity):
        self.name = name
        self.price = price
        self.quantity = qunatity
    
    def reduce_stock(self, amount):
        self.quantity -= amount

class coustmer:
    def __init__(self,name,phone):
        self.name = name
        self.phone = phone
    

class sales:
    def __init__(self,medicine,coustmer,quantity):
        self.medicine = medicine
        self.coustmer = coustmer
        self.quantity = quantity
        self.total_price = medicine.price * quantity


class Pharmacy:
    def __init__(self):
        self.medicines = [
            Medicine("paracetamol", 5.0, 100),
            Medicine("ibuprofen", 8.0, 50),
            Medicine("amoxicillin", 12.0, 30)
        ]
        self.sales_records = []
        self.coustmers = [
            coustmer("alice", "1234567890"),
            coustmer("bob", "0987654321")
        ]
        self.stash = 0

    def showstash(self):
        print(f"Current stash amount: {self.stash}")

    def add_medicine(self, medicine):
        name = input("Enter medicine name:")
        price = float(input("Enter medicine price:"))
        quantity = int(input("Enter medicine quantity:"))
        new_medicine = Medicine(name, price , quantity)

        self.medicines.append(new_medicine)
        print(f"Medicine {name} added successfully.")

    def add_coustmer(self,coustmer):
        name = input("Enter coustmer name:")
        phone = input("Enter coustmer phone:")
        new_coustmer = coustmer(name,phone)
        self.coustmers.append(new_coustmer)
        print(f"Coustmer {name} added successfully.")


    def sell_medicine(self):
        
        coustmer_name = input("Enter coustmer name:")
        coustmer = None
        for c in self.coustmers:
            if c.name == coustmer_name:
                coustmer = c
                break
        if coustmer is None:
            print("Coustmer not found. Please add the coustmer first.")
            return
        
        med_name = input("Enter medicine name to sell:")
        medicine = None
        for med in self.medicines:
            if med.name == med_name:
                medicine = med
                break
        if medicine is None:
            print("Medicine not found in stock.")
            return
        
        quantity = int(input("Enter quantity to sell:"))
        if medicine.quantity < quantity:
            print("Insufficient stock to complete the sale.")
            return
        
        medicine.reduce_stock(quantity)
        sale_record = sales(medicine , coustmer , quantity)
        self.sales_records.append(sale_record)
        self.stash += sale_record.total_price
        print(f"Sold {quantity} of {medicine.name} to {coustmer.name}.")
                        
    
    def list_medicines(self):
        if not self.medicines:
            print("No medicines in stock.")
            return
        
        print("\n-- Medicines in Stock --")
        for med in self.medicines:
            print(f'Name: {med.name}, Price: {med.price}, Quantity: {med.quantity}')


    def list_coustmers(self):
        if not self.coustmers:
            print("No coustmers found.")
            return
        print("\n-- Coustmers --")
        for cust in self.coustmers:
            print(f'Name: {cust.name}, Phone: {cust.phone}')

    def list_sales(self):
        if not self.sales_records:
            print("No sales records found.")
            return
        
        print("\n-- Sales Records --")
        for sale in self.sales_records:
            print(f'Coustmer: {sale.coustmer.name}, Medicine: {sale.medicine.name}, Quantity: {sale.quantity}, Total Price: {sale.total_price}')

def main():
    pharmacy = Pharmacy()

    while True:
        print("\n-- Pharmacy Managment System --")
        print("1. Add Medicine")
        print("2. Add Coustmer")
        print("3. Sell Medicine")
        print("4. List Medicines")
        print("5. List Coustmers")
        print("6. List Sales Records")
        print("7. showstash")
        print("8. Exit")

        choices = int(input("Enter your Choice (1-8):"))

        if choices == 1:
            pharmacy.add_medicine(Medicine)
            continue
        
        elif choices == 2:
            pharmacy.add_coustmer(coustmer)
            continue

        elif choices == 3:
            pharmacy.sell_medicine()
            continue

        elif choices == 4:
            pharmacy.list_medicines()
            continue

        elif choices == 5:
            pharmacy.list_coustmers()
            continue

        elif choices == 6:
            pharmacy.list_sales()
            continue
        elif choices == 7:
            pharmacy.showstash()
            continue
        elif choices == 8:
            print("Exiting Pharmacy Managment system goodbye")
            break

        else:
            print('invalid operation please try again')
            continue  

if __name__ == "__main__":
    main()
