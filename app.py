"""
Restaurant Billing Management System
A comprehensive Streamlit-based dashboard for restaurant billing with analytics
"""

import streamlit as st
import pandas as pd
import random
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set page config
st.set_page_config(
    page_title="Restaurant Billing System",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Set style for seaborn
sns.set_style("whitegrid")

# Menu Structure with 10 Categories and realistic Indian prices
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

# Payment modes
PAYMENT_MODES = ["Cash", "Debit Card", "Credit Card", "UPI", "Net Banking", "Wallet"]


def generate_customer_id():
    """Generate a random customer ID"""
    return f"CUST{random.randint(10000, 99999)}"


# Initialize session state
if 'transactions' not in st.session_state:
    st.session_state.transactions = []
if 'current_order' not in st.session_state:
    st.session_state.current_order = []
if 'customer_id' not in st.session_state:
    st.session_state.customer_id = generate_customer_id()


def calculate_order_total(order):
    """Calculate total amount for current order"""
    return sum(item['price'] * item['quantity'] for item in order)


def save_transaction(customer_name, customer_id, order_items, total_amount, payment_mode):
    """Save transaction to session state"""
    transaction = {
        "Transaction_ID": len(st.session_state.transactions) + 1,
        "Customer_ID": customer_id,
        "Customer_Name": customer_name,
        "Date": datetime.now().strftime("%Y-%m-%d"),
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Items": ", ".join([f"{item['name']} (x{item['quantity']})" for item in order_items]),
        "Total_Amount": total_amount,
        "Payment_Mode": payment_mode
    }
    st.session_state.transactions.append(transaction)
    return transaction


def export_to_excel():
    """Export all transactions to Excel"""
    if not st.session_state.transactions:
        return None
    
    df = pd.DataFrame(st.session_state.transactions)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"restaurant_transactions_{timestamp}.xlsx"
    
    # Create detailed transaction breakdown
    detailed_records = []
    for trans in st.session_state.transactions:
        items = trans['Items'].split(", ")
        for item in items:
            detailed_records.append({
                "Transaction_ID": trans['Transaction_ID'],
                "Customer_ID": trans['Customer_ID'],
                "Customer_Name": trans['Customer_Name'],
                "Date": trans['Date'],
                "Time": trans['Time'],
                "Item": item,
                "Total_Amount": trans['Total_Amount'],
                "Payment_Mode": trans['Payment_Mode']
            })
    
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Transactions', index=False)
        pd.DataFrame(detailed_records).to_excel(writer, sheet_name='Detailed_Items', index=False)
    
    return filename


def export_to_csv():
    """Export all transactions to CSV"""
    if not st.session_state.transactions:
        return None
    
    df = pd.DataFrame(st.session_state.transactions)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"restaurant_transactions_{timestamp}.csv"
    df.to_csv(filename, index=False)
    return filename


def main():
    """Main Streamlit Application"""
    
    st.title("🍽️ Restaurant Billing Management System")
    st.markdown("---")
    
    # Sidebar navigation
    page = st.sidebar.selectbox(
        "Navigate",
        ["📝 New Order", "📊 Dashboard & Reports", "📋 Transaction History", "📥 Export Data"]
    )
    
    # New Order Page
    if page == "📝 New Order":
        st.header("Create New Order")
        
        col1, col2 = st.columns(2)
        
        with col1:
            customer_name = st.text_input("Customer Name", placeholder="Enter customer name")
            customer_id = st.text_input("Customer ID", value=st.session_state.customer_id, disabled=True)
            
            # Generate new ID button
            if st.button("🔄 Generate New Customer ID"):
                st.session_state.customer_id = generate_customer_id()
                st.rerun()
        
        with col2:
            if st.session_state.current_order:
                st.subheader("Current Order")
                order_df = pd.DataFrame(st.session_state.current_order)
                order_df['Subtotal'] = order_df['price'] * order_df['quantity']
                st.dataframe(order_df[['name', 'quantity', 'price', 'Subtotal']], use_container_width=True)
                
                total = calculate_order_total(st.session_state.current_order)
                st.metric("Total Amount", f"₹{total:,.2f}")
        
        st.markdown("---")
        
        # Product selection
        st.subheader("Select Products")
        
        selected_category = st.selectbox(
            "Select Category",
            options=[(k, v["category"]) for k, v in MENU.items()],
            format_func=lambda x: x[1]
        )
        
        if selected_category:
            category_num = selected_category[0]
            category_items = MENU[category_num]["items"]
            
            # Create a grid layout for items
            items_list = list(category_items.items())
            num_cols = 3
            num_rows = (len(items_list) + num_cols - 1) // num_cols
            
            for row in range(num_rows):
                cols = st.columns(num_cols)
                for col_idx in range(num_cols):
                    item_idx = row * num_cols + col_idx
                    if item_idx < len(items_list):
                        item_num, item_data = items_list[item_idx]
                        with cols[col_idx]:
                            with st.container():
                                st.markdown(f"**{item_data['name']}**")
                                st.markdown(f"₹{item_data['price']}")
                                
                                # Use a form-like approach for better UX
                                qty_key = f"{category_num}_{item_num}_qty"
                                btn_key = f"btn_{category_num}_{item_num}"
                                
                                quantity = st.number_input(
                                    "Quantity",
                                    min_value=0,
                                    max_value=10,
                                    value=0,
                                    key=qty_key,
                                    label_visibility="collapsed"
                                )
                                
                                if st.button(f"➕ Add", key=btn_key, use_container_width=True):
                                    if quantity > 0:
                                        # Check if item already exists
                                        existing_idx = None
                                        for idx, order_item in enumerate(st.session_state.current_order):
                                            if order_item['name'] == item_data['name']:
                                                existing_idx = idx
                                                break
                                        
                                        if existing_idx is not None:
                                            st.session_state.current_order[existing_idx]['quantity'] += quantity
                                        else:
                                            st.session_state.current_order.append({
                                                'name': item_data['name'],
                                                'category': MENU[category_num]['category'],
                                                'price': item_data['price'],
                                                'quantity': quantity
                                            })
                                        st.rerun()
        
        st.markdown("---")
        
        # Order summary and checkout
        if st.session_state.current_order:
            col1, col2, col3 = st.columns(3)
            
            total = calculate_order_total(st.session_state.current_order)
            
            with col1:
                st.subheader("Order Summary")
                for item in st.session_state.current_order:
                    st.write(f"• {item['name']} x{item['quantity']} = ₹{item['price'] * item['quantity']}")
            
            with col2:
                payment_mode = st.selectbox("Payment Mode", PAYMENT_MODES)
                gst = total * 0.05  # 5% GST
                final_total = total + gst
                
                st.write(f"**Subtotal:** ₹{total:,.2f}")
                st.write(f"**GST (5%):** ₹{gst:,.2f}")
                st.write(f"**Total:** ₹{final_total:,.2f}")
            
            with col3:
                st.subheader("Checkout")
                if customer_name:
                    if st.button("✅ Complete Order", type="primary", use_container_width=True):
                        # Save transaction
                        transaction = save_transaction(
                            customer_name,
                            st.session_state.customer_id,
                            st.session_state.current_order,
                            final_total,
                            payment_mode
                        )
                        
                        st.success(f"✅ Order completed! Transaction ID: {transaction['Transaction_ID']}")
                        st.balloons()
                        
                        # Clear current order and generate new customer ID
                        st.session_state.current_order = []
                        st.session_state.customer_id = generate_customer_id()
                        st.rerun()
                else:
                    st.warning("Please enter customer name to complete order")
                
                if st.button("🗑️ Clear Order", use_container_width=True):
                    st.session_state.current_order = []
                    st.rerun()
    
    # Dashboard & Reports Page
    elif page == "📊 Dashboard & Reports":
        st.header("📊 Sales Dashboard & Analytics")
        
        if not st.session_state.transactions:
            st.info("No transactions yet. Start creating orders to see analytics!")
        else:
            df = pd.DataFrame(st.session_state.transactions)
            
            # Key Metrics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Transactions", len(df))
            with col2:
                st.metric("Total Revenue", f"₹{df['Total_Amount'].sum():,.2f}")
            with col3:
                st.metric("Average Order Value", f"₹{df['Total_Amount'].mean():,.2f}")
            with col4:
                st.metric("Highest Order", f"₹{df['Total_Amount'].max():,.2f}")
            
            st.markdown("---")
            
            # Charts
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("📈 Revenue Over Time")
                df['Date_Time'] = pd.to_datetime(df['Date'] + ' ' + df['Time'])
                daily_revenue = df.groupby('Date')['Total_Amount'].sum().reset_index()
                
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.lineplot(data=daily_revenue, x='Date', y='Total_Amount', marker='o', ax=ax)
                ax.set_title('Daily Revenue Trend', fontsize=14, fontweight='bold')
                ax.set_xlabel('Date', fontsize=12)
                ax.set_ylabel('Revenue (₹)', fontsize=12)
                ax.tick_params(axis='x', rotation=45)
                plt.tight_layout()
                st.pyplot(fig)
            
            with col2:
                st.subheader("💳 Payment Mode Distribution")
                payment_counts = df['Payment_Mode'].value_counts()
                
                fig, ax = plt.subplots(figsize=(10, 6))
                colors = sns.color_palette("Set2", len(payment_counts))
                ax.pie(payment_counts.values, labels=payment_counts.index, autopct='%1.1f%%',
                      colors=colors, startangle=90)
                ax.set_title('Payment Methods Usage', fontsize=14, fontweight='bold')
                plt.tight_layout()
                st.pyplot(fig)
            
            # Additional charts
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("📊 Transaction Amount Distribution")
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.histplot(data=df, x='Total_Amount', bins=20, kde=True, ax=ax)
                ax.set_title('Distribution of Transaction Amounts', fontsize=14, fontweight='bold')
                ax.set_xlabel('Amount (₹)', fontsize=12)
                ax.set_ylabel('Frequency', fontsize=12)
                plt.tight_layout()
                st.pyplot(fig)
            
            with col2:
                st.subheader("📅 Transactions by Date")
                transaction_counts = df.groupby('Date').size().reset_index(name='Count')
                
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.barplot(data=transaction_counts, x='Date', y='Count', ax=ax, palette='viridis')
                ax.set_title('Number of Transactions by Date', fontsize=14, fontweight='bold')
                ax.set_xlabel('Date', fontsize=12)
                ax.set_ylabel('Number of Transactions', fontsize=12)
                ax.tick_params(axis='x', rotation=45)
                plt.tight_layout()
                st.pyplot(fig)
            
            # Top customers
            st.subheader("👥 Top Customers by Revenue")
            customer_revenue = df.groupby('Customer_Name')['Total_Amount'].sum().sort_values(ascending=False).head(10)
            
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.barplot(x=customer_revenue.values, y=customer_revenue.index, ax=ax, palette='muted')
            ax.set_title('Top 10 Customers by Total Revenue', fontsize=14, fontweight='bold')
            ax.set_xlabel('Total Revenue (₹)', fontsize=12)
            ax.set_ylabel('Customer Name', fontsize=12)
            plt.tight_layout()
            st.pyplot(fig)
    
    # Transaction History Page
    elif page == "📋 Transaction History":
        st.header("📋 Transaction History")
        
        if not st.session_state.transactions:
            st.info("No transactions recorded yet.")
        else:
            df = pd.DataFrame(st.session_state.transactions)
            st.dataframe(df, use_container_width=True, height=400)
            
            # Search and filter options
            st.subheader("🔍 Filter Transactions")
            col1, col2 = st.columns(2)
            
            with col1:
                filter_date = st.date_input("Filter by Date", value=None)
                filter_payment = st.selectbox("Filter by Payment Mode", ["All"] + list(df['Payment_Mode'].unique()))
            
            with col2:
                search_customer = st.text_input("Search by Customer Name")
                min_amount = st.number_input("Minimum Amount", min_value=0.0, value=0.0)
            
            # Apply filters
            filtered_df = df.copy()
            
            if filter_date:
                filtered_df = filtered_df[filtered_df['Date'] == filter_date.strftime("%Y-%m-%d")]
            
            if filter_payment != "All":
                filtered_df = filtered_df[filtered_df['Payment_Mode'] == filter_payment]
            
            if search_customer:
                filtered_df = filtered_df[filtered_df['Customer_Name'].str.contains(search_customer, case=False)]
            
            if min_amount > 0:
                filtered_df = filtered_df[filtered_df['Total_Amount'] >= min_amount]
            
            if len(filtered_df) != len(df):
                st.subheader("Filtered Results")
                st.dataframe(filtered_df, use_container_width=True)
            
            st.write(f"**Total Records:** {len(filtered_df)}")
    
    # Export Data Page
    elif page == "📥 Export Data":
        st.header("📥 Export Transaction Data")
        
        if not st.session_state.transactions:
            st.warning("No transactions to export. Please create some orders first.")
        else:
            df = pd.DataFrame(st.session_state.transactions)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Export to Excel")
                st.write("Export all transactions to an Excel file with detailed breakdown")
                
                if st.button("📊 Export to Excel", type="primary", use_container_width=True):
                    filename = export_to_excel()
                    if filename:
                        with open(filename, 'rb') as f:
                            st.download_button(
                                label="⬇️ Download Excel File",
                                data=f,
                                file_name=filename,
                                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                            )
                        st.success(f"✅ Excel file '{filename}' created successfully!")
            
            with col2:
                st.subheader("Export to CSV")
                st.write("Export all transactions to a CSV file")
                
                if st.button("📄 Export to CSV", type="primary", use_container_width=True):
                    filename = export_to_csv()
                    if filename:
                        with open(filename, 'rb') as f:
                            st.download_button(
                                label="⬇️ Download CSV File",
                                data=f,
                                file_name=filename,
                                mime="text/csv"
                            )
                        st.success(f"✅ CSV file '{filename}' created successfully!")
            
            st.markdown("---")
            
            # Display sample data
            st.subheader("Preview Data to Export")
            st.dataframe(df, use_container_width=True)
            
            st.info(f"**Total Transactions:** {len(df)} | **Total Revenue:** ₹{df['Total_Amount'].sum():,.2f}")


if __name__ == "__main__":
    main()
