import hashlib
import datetime

class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = str(datetime.datetime.now())
        self.data = data   # product details
        self.previous_hash = previous_hash
        self.hash = self.compute_hash()

    def compute_hash(self):
        block_string = str(self.index) + self.timestamp + str(self.data) + self.previous_hash
        return hashlib.sha256(block_string.encode()).hexdigest()


class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "Genesis Block - Manufacturer Ledger Start", "0")

    def get_last_block(self):
        return self.chain[-1]

    def add_product(self, product_id, serial_no, warranty_period):
        data = {
            "Product ID": product_id,
            "Serial No": serial_no,
            "Warranty": warranty_period
        }
        new_block = Block(len(self.chain), data, self.get_last_block().hash)
        self.chain.append(new_block)
        print("\n✔ Product Added to Blockchain (Genuine Product Registered)")

    def verify_product(self, product_id, serial_no):
        for block in self.chain:
            if block.index != 0:
                if block.data["Product ID"] == product_id and block.data["Serial No"] == serial_no:
                    print("\n🟢 Original Product Found in Blockchain")
                    print("Warranty:", block.data["Warranty"])
                    return True
        print("\n🔴 Product NOT Found — FAKE / NOT REGISTERED")
        return False


# Application
blockchain = Blockchain()

while True:
    print("\n===== Product Warranty Blockchain System =====")
    print("1. Add Product (Manufacturer)")
    print("2. Verify Product (Customer)")
    print("3. Show Blockchain")
    print("4. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        product_id = input("Enter Product ID: ")
        serial_no = input("Enter Serial Number: ")
        warranty = input("Enter Warranty Period (e.g., 2 years): ")
        blockchain.add_product(product_id, serial_no, warranty)

    elif choice == 2:
        product_id = input("Enter Product ID: ")
        serial_no = input("Enter Serial Number: ")
        blockchain.verify_product(product_id, serial_no)

    elif choice == 3:
        for block in blockchain.chain:
            print("\nIndex:", block.index)
            print("Timestamp:", block.timestamp)
            print("Data:", block.data)
            print("Hash:", block.hash)
            print("Previous Hash:", block.previous_hash)

    elif choice == 4:
        break

