import uuid

class Product:
    def __init__(self, product_id, name, price, stock):
        if price < 0:
            raise ValueError("Price cannot be negative")

        if stock < 0:
            raise ValueError("Stock cannot be negative")

        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def display_info(self):
        print(f"Product ID: {self.product_id}")
        print(f"Product Name: {self.name}")
        print(f"Price: {self.price}")
        print(f"Stock: {self.stock}")

    def reduce_stock(self, quantity):
        if quantity > self.stock:
            raise ValueError("The Stock is insufficient")

        if quantity <= 0:
            raise ValueError("Quantity cannot be 0 or less than")
        

        self.stock -= quantity

class ElectronicProduct(Product):
    def __init__(self,product_id,  name, price, stock, warranty_years):
        super().__init__(product_id, name, price, stock)
        self.warranty_years = warranty_years

    def display_info(self):
        print(f"Product ID: {self.product_id}")
        print(f"Product Name: {self.name}")
        print(f"Price: {self.price}")
        print(f"Stock: {self.stock}")
        print(f"Warranty Years: {self.warranty_years}")

class ClothingProduct(Product):
    def __init__(self, product_id, name, price, stock, size, color):
            super().__init__(product_id, name, price, stock)
            self.size = size
            self.color = color
            

    def display_info(self):
            print(f"Product ID: {self.product_id}")
            print(f"Product Name: {self.name}")
            print(f"Price: {self.price}")
            print(f"Stock: {self.stock}")
            print(f"Size: {self.size}")
            print(f"Color: {self.color}")

class ShoppingCart:
    def __init__(self):
        self.cart_id = str(uuid.uuid4())[:8].upper()
        self.items = {}
    def add_product(self, product, quantity):
        product.reduce_stock(quantity)

        if product in self.items:
            self.items[product] += quantity
            return

        self.items[product] = quantity
        

    def remove_product(self, product):
        if product not in self.items:
            raise Exception("Product does not exist")

        product.stock += self.items[product]

        del self.items[product]

    def calculate_total(self):
        total = 0

        for product, quantity in self.items.items():
            total += product.price * quantity

        return total

    def display_cart(self):
        if not self.items:
            print("Cart is empty")
            return

        for product, quantity in self.items.items():
            print(f"{product.name} - {quantity}")

        print(f"Total - {self.calculate_total()}")


products = {}
carts = {}

while True:
    print("===== SHOPPING SYSTEM =====\n")
    print()
    print("1. Add Electronic Product")
    print("2. Add Clothing Product")
    print("3. View Products")
    print("4. Add Product To Cart")
    print("5. Remove Product From Cart")
    print("6. View Cart")
    print("7. View Cart Total")
    print("8. Exit")

    try:
        choice = int(input("Choose an option: "))

        print(f"DEBUG: choice = {choice}")
                                

        if choice == 1:
            product_id = input("Enter Product ID:").upper()
            if product_id in products:
                raise ValueError("Product ID already exists")
            name = input("Enter Name:") 
            price = int(input("Enter Price:"))
            stock = int(input("Enter STock:"))
            warranty_years = int(input("Enter Warranty Years:"))
            if warranty_years < 0:
                raise ValueError("Warranty years cannot be negative")

            product = ElectronicProduct(product_id, name, price, stock, warranty_years)
            products[product_id] = product

        elif choice == 2:
            product_id = input("Enter Product ID:").upper()
            if product_id in products:
                raise ValueError("Product ID already exists")
            name = input("Enter Name:") 
            price = int(input("Enter Price:"))
            stock = int(input("Enter STock:"))
            size = input("Enter Size of Clothing Product")
            color = input("Enter Color Of Clothing Product")

            product = ClothingProduct(product_id, name, price, stock, size, color)

            products[product_id] = product

        elif choice == 3:
            if not products:
                raise Exception("No Products are Available")
            
            print("Products Available Are:")
            for index, product_ in enumerate(products.values(), 1):
                print(f"\nProduct {index}")
                product_.display_info()

        elif choice == 4:
            while True:
                print("===== ADD PRODUCT TO CART =====")
                print()
                print("1. Create a New Cart")
                print("2. Add to Existing Cart")
                print("3. Go Back to Main Menu")

                task = int(input("Choose an option: "))

                if task == 1:
                    cart = ShoppingCart()
                    
                    print("Products Available Are: ")
                    for key, product in products.items():
                        print(f"{product.name} : {product.stock} - {key} ")
                    
                    productID = input("Enter Product ID").upper()
                    if productID not in products:
                        raise Exception("Product not found")


                    product = products[productID]

                    quantity = int(input("Enter Quantity you want to Purchase: "))

                    cart.add_product(product, quantity)
                    carts[cart.cart_id] = cart

                elif task == 2:
                    print("Available Carts:")
                    for cart_id, cart in carts.items():
                        print(f"Cart ID: {cart_id}")

                        for product, quantity in cart.items.items():
                            print(f"{product.name} - {quantity}")

                    cart_id_ = input("Enter Cart ID: ").upper()

                    if cart_id_ not in carts:
                        raise Exception("No Such Cart Exist")

                    cart_ = carts[cart_id_]

                    print("Products Available Are: ")
                    for key, product in products.items():
                        print(f"{product.name} : {product.stock} - {key} ")
                                        
                    productID = input("Enter Product ID").upper()
                    if productID not in products:
                        raise Exception("Product not found")

                    product = products[productID]

                    quantity = int(input("Enter Quantity you want to Purchase: "))
                    
                    if quantity > product.stock:
                        raise Exception("Quantity cannot be more than the availabe stock")

                    cart_.add_product(product, quantity)

                elif task == 3:
                    break

                else:
                    print("Invalid option")

        elif choice == 5:
            if not carts:
                raise Exception("No cart exist")

            print("Available Carts:")
            for cart_id, cart in carts.items():
                print(f"Cart ID: {cart_id}")

                for product, quantity in cart.items.items():
                    print(f"{product.name} : {product.product_id} - {quantity}")
                
            cart_id_ = input("Enter Cart ID: ").upper()
                
            if cart_id_ not in carts:
                raise Exception("No Such Cart Exist")
                
            cart_ = carts[cart_id_]

            productID = input("Enter Product ID").upper()
            if productID not in products:
                raise Exception("Product not found")
            
            product = products[productID]

            cart_.remove_product(product)

        elif choice == 6:
            if not carts:
                raise Exception("No cart exist")
            
            print("Available Carts:")
            for cart_id, cart in carts.items():
                print(f"Cart ID: {cart_id}")
            
                for product, quantity in cart.items.items():
                    print(f"{product.name} : {product.product_id} - {quantity}")

        elif choice == 7:
            if not carts:
                raise Exception("No cart exist")

            print("Available Carts:")
            for cart_id, cart in carts.items():
                print(f"Cart ID: {cart_id}")
   
            cart_id_ = input("Enter Cart ID: ").upper()
                            
            if cart_id_ not in carts:
                raise Exception("No Such Cart Exist")
                            
            cart_ = carts[cart_id_]

            cart_.display_cart()

        elif choice == 8:
            break

        else:
            print("Invalid Option")
                            

    except ValueError as e:
        print(f"Error: {e}")

    except Exception as e:
        print(f"Something went wrong: {e}")