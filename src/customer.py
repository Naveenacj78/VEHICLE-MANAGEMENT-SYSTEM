# src/customer.py

class Customer:
    def __init__(self, customers, vehicles):
        self.customers = customers
        self.vehicles = vehicles

    def add_customer(self, customer_id, name):
        self.customers[customer_id] = {
            "name": name,
            "rented_vehicle": None
        }
        print(f"✅ Customer {name} added successfully!")

    def view_available_vehicles(self):
        print("\n--- Available Vehicles ---")
        available = False
        for vid, details in self.vehicles.items():
            if details["available"]:
                print(f"ID: {vid}, Type: {details['type']}, Brand: {details['brand']}, Rent: {details['rent_price']}")
                available = True
        if not available:
            print("❌ No vehicles available.")

    def rent_vehicle(self, customer_id, vehicle_id):
        if customer_id not in self.customers:
            print("❌ Customer does not exist!")
            return

        if vehicle_id not in self.vehicles:
            print("❌ Vehicle ID not found!")
            return

        if not self.vehicles[vehicle_id]["available"]:
            print("❌ Vehicle already rented!")
            return

        # Assign vehicle
        self.vehicles[vehicle_id]["available"] = False
        self.customers[customer_id]["rented_vehicle"] = vehicle_id
        print(f"✅ {self.customers[customer_id]['name']} rented {self.vehicles[vehicle_id]['brand']} ({self.vehicles[vehicle_id]['type']})")

    def return_vehicle(self, customer_id):
        if customer_id not in self.customers:
            print("❌ Customer does not exist!")
            return

        rented = self.customers[customer_id]["rented_vehicle"]
        if not rented:
            print("⚠️ No vehicle rented by this customer.")
            return

        self.vehicles[rented]["available"] = True
        print(f"✅ {self.customers[customer_id]['name']} returned {self.vehicles[rented]['brand']} ({self.vehicles[rented]['type']})")
        self.customers[customer_id]["rented_vehicle"] = None
