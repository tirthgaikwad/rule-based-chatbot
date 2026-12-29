print("=" * 45)
print("       🛒 SMART SHOPPING ASSISTANT")
print("=" * 45)

print("Hello! Welcome to ShopEasy Online Store.")
print("Your shopping assistant is ready!")

while True:

    print("\n----------- MAIN MENU -----------")
    print("1. Explore Products")
    print("2. Product Price Checker")
    print("3. Track My Order")
    print("4. Payment Methods")
    print("5. Delivery Information")
    print("6. Return & Refund")
    print("7. Talk to Customer Support")
    print("8. Exit Store")

    choice = input("\nSelect an option: ")

    match choice:

        case "1":
            print("\n--- OUR COLLECTION ---")
            print("1. Mobile      - Electronics")
            print("2. Laptop      - Computers")
            print("3. Headphones  - Accessories")
            print("4. Shoes       - Fashion")
            print("5. Smart Watch - Gadgets")
            print("Explore our collection and find your favourite!")

        case "2":
            print("\n--- PRICE CHECKER ---")
            product = input("Enter product name: ").lower()

            match product:
                case "mobile":
                    print("Price: Rs. 12,999")
                case "laptop":
                    print("Price: Rs. 45,999")
                case "headphones":
                    print("Price: Rs. 1,499")
                case "shoes":
                    print("Price: Rs. 999")
                case "watch":
                    print("Price: Rs. 2,499")
                case _:
                    print("Product not found in our store.")

        case "3":
            print("\n--- ORDER TRACKING ---")
            order_id = input("Enter your Order ID: ")

            if order_id == "12345":
                print("Order Status: Shipped")
                print("Expected Delivery: Within 2 days")
            else:
                print("Order ID not found. Please check again.")

        case "4":
            print("\n--- PAYMENT OPTIONS ---")
            print("UPI             : Available")
            print("Debit Card      : Available")
            print("Credit Card     : Available")
            print("Cash on Delivery: Available")
            print("Choose your preferred payment method!")

        case "5":
            print("\n--- DELIVERY DETAILS ---")
            print("Standard Delivery : 3-7 Days")
            print("Express Delivery  : 1-2 Days")
            print("Free Shipping     : On orders above Rs. 999")

        case "6":
            print("\n--- RETURN & REFUND ---")
            print("Return Period: 7 Days")
            print("Refund Time  : 5-7 Business Days")
            print("Keep your original invoice for easy returns.")

        case "7":
            print("\n--- CUSTOMER SUPPORT ---")
            print("Email   : support@shopeasy.com")
            print("Phone   : 1800-123-4567")
            print("We are happy to help you!")

        case "8":
            print("\nThank you for shopping with ShopEasy!")
            print("Your happiness is our priority.")
            print("Visit Again! Have a wonderful day.")
            print("=" * 45)
            break

        case _:
            print("\nInvalid selection!")
            print("Please choose an option between 1 and 8.")
