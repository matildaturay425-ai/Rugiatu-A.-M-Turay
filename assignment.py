# --- FUNCTIONS (Requirement 5.2 & 6: Modularity) ---
from asyncio import run


def calculate_discount(total_amount):
    """Function 1: Applies a 10% discount if total is over 1000."""
    if total_amount > 1000:
        return total_amount * 0.10
    return 0.0


def display_receipt(items_list, total):
    """Function 2: Formats and displays the final output."""
    print("\n" + "=" * 30)
    print("      BUSINESS RECEIPT")
    print("=" * 30)
    for item, price in items_list:
        print(f"{item:<20} Le {price:>8.2f}")

    discount = calculate_discount(total)
    final_total = total - discount

    print("-" * 30)
    print(f"Subtotal:           Le {total:>8.2f}")
    print(f"Discount:          -Le {discount:>8.2f}")
    print(f"TOTAL DUE:          Le {final_total:>8.2f}")
    print("=" * 30)


# --- MAIN PROGRAM (Requirement 5.1 & 6: Iteration/Logic) ---

def main():
    print("Welcome to the Small Business Sales System")
    sales_records = []
    grand_total = 0.0

    # Requirement: Allow processing of multiple records (Loop)
    while True:
        item_name = input("\nEnter item name (or type 'done' to finish): ")
        if item_name.lower() == 'done':
            break

        try:
            # Requirement: Accept user input & use Data Types (float)
            price = float(input(f"Enter price for {item_name}: "))
            sales_records.append((item_name, price))
            grand_total += price
        except ValueError:
            print("Invalid input! Please enter a numerical value for the price.")

    # Requirement: Display formatted output
    if sales_records:
        display_receipt(sales_records, grand_total)
    else:
        print("No items recorded.")


if __name__ == "__main__":
    run(main())