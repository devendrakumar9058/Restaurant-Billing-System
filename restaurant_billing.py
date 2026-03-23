"""
Restaurant Billing Management System
A comprehensive billing system for restaurant orders with 10 item categories
"""

from datetime import datetime
import os

# Menu Structure with 10 Categories
MENU = {
    1: {
        "category": "Burger",
        "items": {
            1: {"name": "Classic Burger", "price": 150},
            2: {"name": "Cheese Burger", "price": 180},
            3: {"name": "Chicken Burger", "price": 200},
            4: {"name": "Veggie Burger", "price": 160},
            5: {"name": "Double Patty Burger", "price": 250}
        }
    },
    2: {
        "category": "Pizza",
        "items": {
            1: {"name": "Margherita Pizza", "price": 300},
            2: {"name": "Pepperoni Pizza", "price": 350},
            3: {"name": "Veggie Supreme Pizza", "price": 320},
            4: {"name": "Chicken Delight Pizza", "price": 380},
            5: {"name": "BBQ Chicken Pizza", "price": 400}
        }
    },
    3: {
        "category": "Subway",
        "items": {
            1: {"name": "Italian BMT Sub", "price": 250},
            2: {"name": "Chicken Teriyaki Sub", "price": 270},
            3: {"name": "Veggie Delite Sub", "price": 200},
            4: {"name": "Turkey Breast Sub", "price": 280},
            5: {"name": "Steak & Cheese Sub", "price": 300}
        }
    },
    4: {
        "category": "Cold Beverages",
        "items": {
            1: {"name": "Coke", "price": 50},
            2: {"name": "Pepsi", "price": 50},
            3: {"name": "Mountain Dew", "price": 50},
            4: {"name": "Sprite", "price": 50},
            5: {"name": "Orange Juice", "price": 80},
            6: {"name": "Apple Juice", "price": 80},
            7: {"name": "Lemonade", "price": 60}
        }
    },
    5: {
        "category": "Hot Beverages",
        "items": {
            1: {"name": "Hot Chocolate", "price": 100},
            2: {"name": "Hot Coffee", "price": 80},
            3: {"name": "Cappuccino", "price": 120},
            4: {"name": "Latte", "price": 130},
            5: {"name": "Espresso", "price": 90},
            6: {"name": "Hot Tea", "price": 60},
            7: {"name": "Green Tea", "price": 70}
        }
    },
    6: {
        "category": "Fries",
        "items": {
            1: {"name": "Regular Fries", "price": 80},
            2: {"name": "Cheese Fries", "price": 120},
            3: {"name": "Spicy Fries", "price": 100},
            4: {"name": "Loaded Fries", "price": 150},
            5: {"name": "Sweet Potato Fries", "price": 110}
        }
    },
    7: {
        "category": "Pasta - White Sauce",
        "items": {
            1: {"name": "Alfredo Pasta", "price": 280},
            2: {"name": "Creamy Mushroom Pasta", "price": 300},
            3: {"name": "Chicken Alfredo Pasta", "price": 320},
            4: {"name": "Carbonara Pasta", "price": 310},
            5: {"name": "White Sauce Veggie Pasta", "price": 270}
        }
    },
    8: {
        "category": "Garlic Bread",
        "items": {
            1: {"name": "Classic Garlic Bread", "price": 120},
            2: {"name": "Cheese Garlic Bread", "price": 150},
            3: {"name": "Herb Garlic Bread", "price": 130},
            4: {"name": "Stuffed Garlic Bread", "price": 180}
        }
    },
    9: {
        "category": "Desserts",
        "items": {
            1: {"name": "Cheesecake", "price": 200},
            2: {"name": "Chocolate Cheesecake", "price": 220},
            3: {"name": "Strawberry Cheesecake", "price": 230},
            4: {"name": "Ice Cream Sundae", "price": 150},
            5: {"name": "Brownie with Ice Cream", "price": 180},
            6: {"name": "Chocolate Cake", "price": 190},
            7: {"name": "Tiramisu", "price": 240}
        }
    },
    10: {
        "category": "Add-ons",
        "items": {
            1: {"name": "Extra Sauce", "price": 20},
            2: {"name": "Chili Flakes", "price": 10},
            3: {"name": "Oregano", "price": 10},
            4: {"name": "Cheese", "price": 30},
            5: {"name": "Extra Toppings", "price": 40},
            6: {"name": "Mayonnaise", "price": 15},
            7: {"name": "Mustard Sauce", "price": 15},
            8: {"name": "BBQ Sauce", "price": 20}
        }
    }
}


class RestaurantBillingSystem:
    def __init__(self):
        self.current_order = []
        self.order_number = 1
    
    def display_menu(self):
        """Display the complete menu with all categories"""
        print("\n" + "="*70)
        print(" " * 20 + "RESTAURANT MENU")
        print("="*70)
        
        for cat_num, category_data in MENU.items():
            print(f"\n[{cat_num}] {category_data['category'].upper()}")
            print("-" * 70)
            for item_num, item_data in category_data['items'].items():
                print(f"  {item_num}. {item_data['name']:<40} ₹{item_data['price']:>6}")
        print("="*70)
    
    def get_category_items(self, category_num):
        """Get items from a specific category"""
        if category_num in MENU:
            return MENU[category_num]['items']
        return None
    
    def add_item_to_order(self, category_num, item_num, quantity=1):
        """Add an item to the current order"""
        if category_num not in MENU:
            print("Invalid category number!")
            return False
        
        category = MENU[category_num]
        if item_num not in category['items']:
            print("Invalid item number!")
            return False
        
        item = category['items'][item_num]
        order_item = {
            'category': category['category'],
            'name': item['name'],
            'price': item['price'],
            'quantity': quantity,
            'total': item['price'] * quantity
        }
        
        # Check if item already exists in order
        existing_item = None
        for i, order_item_check in enumerate(self.current_order):
            if (order_item_check['name'] == order_item['name'] and 
                order_item_check['category'] == order_item['category']):
                existing_item = i
                break
        
        if existing_item is not None:
            # Update existing item quantity
            self.current_order[existing_item]['quantity'] += quantity
            self.current_order[existing_item]['total'] = (
                self.current_order[existing_item]['price'] * 
                self.current_order[existing_item]['quantity']
            )
        else:
            # Add new item
            self.current_order.append(order_item)
        
        print(f"\n✓ Added {quantity}x {item['name']} - ₹{order_item['total']}")
        return True
    
    def display_current_order(self):
        """Display items in the current order"""
        if not self.current_order:
            print("\nNo items in the current order.")
            return
        
        print("\n" + "="*70)
        print(" " * 25 + "CURRENT ORDER")
        print("="*70)
        print(f"{'S.No':<5} {'Category':<15} {'Item':<30} {'Qty':<5} {'Price':<10}")
        print("-"*70)
        
        total = 0
        for idx, item in enumerate(self.current_order, 1):
            print(f"{idx:<5} {item['category']:<15} {item['name']:<30} "
                  f"{item['quantity']:<5} ₹{item['total']:<9}")
            total += item['total']
        
        print("-"*70)
        print(f"{'TOTAL':>65} ₹{total}")
        print("="*70)
        return total
    
    def remove_item_from_order(self, item_index):
        """Remove an item from the current order"""
        if 1 <= item_index <= len(self.current_order):
            removed_item = self.current_order.pop(item_index - 1)
            print(f"\n✓ Removed {removed_item['name']} from order")
            return True
        print("Invalid item number!")
        return False
    
    def calculate_total(self):
        """Calculate total bill amount"""
        return sum(item['total'] for item in self.current_order)
    
    def generate_bill(self, customer_name="", gst_rate=5):
        """Generate a formatted bill/invoice"""
        if not self.current_order:
            print("\nNo items to generate bill!")
            return
        
        total = self.calculate_total()
        gst_amount = (total * gst_rate) / 100
        final_total = total + gst_amount
        
        # Clear screen and display bill
        os.system('cls' if os.name == 'nt' else 'clear')
        
        print("\n" + "="*70)
        print(" " * 15 + "RESTAURANT BILLING SYSTEM")
        print(" " * 20 + "INVOICE / BILL")
        print("="*70)
        print(f"Order Number: #{self.order_number:04d}")
        print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        if customer_name:
            print(f"Customer Name: {customer_name}")
        print("="*70)
        print(f"{'S.No':<5} {'Item':<35} {'Qty':<5} {'Price':<10} {'Total':<10}")
        print("-"*70)
        
        for idx, item in enumerate(self.current_order, 1):
            print(f"{idx:<5} {item['name']:<35} {item['quantity']:<5} "
                  f"₹{item['price']:<9} ₹{item['total']:<9}")
        
        print("-"*70)
        print(f"{'Subtotal':>65} ₹{total:.2f}")
        print(f"{'GST ({gst_rate}%)':>65} ₹{gst_amount:.2f}")
        print("-"*70)
        print(f"{'TOTAL AMOUNT':>65} ₹{final_total:.2f}")
        print("="*70)
        print(" " * 20 + "Thank you for your order!")
        print("="*70)
        
        # Save bill to file
        self.save_bill_to_file(customer_name, total, gst_amount, final_total)
        
        return final_total
    
    def save_bill_to_file(self, customer_name, subtotal, gst_amount, final_total):
        """Save the bill to a text file"""
        filename = f"Bill_Order_{self.order_number:04d}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("="*70 + "\n")
                f.write(" " * 15 + "RESTAURANT BILLING SYSTEM\n")
                f.write(" " * 20 + "INVOICE / BILL\n")
                f.write("="*70 + "\n")
                f.write(f"Order Number: #{self.order_number:04d}\n")
                f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                if customer_name:
                    f.write(f"Customer Name: {customer_name}\n")
                f.write("="*70 + "\n")
                f.write(f"{'S.No':<5} {'Item':<35} {'Qty':<5} {'Price':<10} {'Total':<10}\n")
                f.write("-"*70 + "\n")
                
                for idx, item in enumerate(self.current_order, 1):
                    f.write(f"{idx:<5} {item['name']:<35} {item['quantity']:<5} "
                           f"₹{item['price']:<9} ₹{item['total']:<9}\n")
                
                f.write("-"*70 + "\n")
                f.write(f"{'Subtotal':>65} ₹{subtotal:.2f}\n")
                f.write(f"{'GST (5%)':>65} ₹{gst_amount:.2f}\n")
                f.write("-"*70 + "\n")
                f.write(f"{'TOTAL AMOUNT':>65} ₹{final_total:.2f}\n")
                f.write("="*70 + "\n")
                f.write(" " * 20 + "Thank you for your order!\n")
                f.write("="*70 + "\n")
            
            print(f"\n✓ Bill saved to: {filename}")
        except Exception as e:
            print(f"\nError saving bill: {e}")
    
    def clear_order(self):
        """Clear the current order"""
        self.current_order = []
        print("\n✓ Order cleared")
    
    def start_new_order(self):
        """Start a new order"""
        if self.current_order:
            print("\nWarning: Current order will be cleared!")
            confirm = input("Do you want to continue? (yes/no): ").lower()
            if confirm == 'yes':
                self.current_order = []
                self.order_number += 1
                print("\n✓ New order started")
                return True
            return False
        else:
            self.order_number += 1
            print("\n✓ New order started")
            return True


def main():
    """Main application function"""
    system = RestaurantBillingSystem()
    
    while True:
        print("\n" + "="*70)
        print(" " * 15 + "RESTAURANT BILLING MANAGEMENT SYSTEM")
        print("="*70)
        print("\n1. View Menu")
        print("2. Add Item to Order")
        print("3. View Current Order")
        print("4. Remove Item from Order")
        print("5. Generate Bill")
        print("6. Clear Order")
        print("7. Start New Order")
        print("8. Exit")
        print("-"*70)
        
        choice = input("\nEnter your choice (1-8): ").strip()
        
        if choice == '1':
            system.display_menu()
        
        elif choice == '2':
            system.display_menu()
            try:
                category_num = int(input("\nEnter category number: "))
                if category_num in MENU:
                    items = system.get_category_items(category_num)
                    print(f"\n{MENU[category_num]['category']} Items:")
                    for item_num, item_data in items.items():
                        print(f"  {item_num}. {item_data['name']:<40} ₹{item_data['price']}")
                    
                    item_num = int(input("Enter item number: "))
                    quantity = int(input("Enter quantity (default 1): ") or "1")
                    system.add_item_to_order(category_num, item_num, quantity)
                else:
                    print("Invalid category number!")
            except ValueError:
                print("Invalid input! Please enter numbers only.")
        
        elif choice == '3':
            system.display_current_order()
        
        elif choice == '4':
            total = system.display_current_order()
            if total:
                try:
                    item_index = int(input("\nEnter item number to remove: "))
                    system.remove_item_from_order(item_index)
                except ValueError:
                    print("Invalid input! Please enter a number.")
        
        elif choice == '5':
            total = system.display_current_order()
            if total:
                customer_name = input("\nEnter customer name (optional): ").strip()
                system.generate_bill(customer_name)
                # Clear order after generating bill
                input("\nPress Enter to continue...")
                system.current_order = []
                system.order_number += 1
        
        elif choice == '6':
            if system.current_order:
                confirm = input("Are you sure you want to clear the order? (yes/no): ").lower()
                if confirm == 'yes':
                    system.clear_order()
            else:
                print("\nNo items in the current order.")
        
        elif choice == '7':
            system.start_new_order()
        
        elif choice == '8':
            if system.current_order:
                confirm = input("\nYou have items in your order. Are you sure you want to exit? (yes/no): ").lower()
                if confirm == 'yes':
                    print("\nThank you for using Restaurant Billing System!")
                    break
            else:
                print("\nThank you for using Restaurant Billing System!")
                break
        
        else:
            print("\nInvalid choice! Please enter a number between 1-8.")


if __name__ == "__main__":
    main()
