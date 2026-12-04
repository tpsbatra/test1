import csv


# Step 1: Open the CSV file and read every row into a list of dictionaries.
def read_orders(filename):
    with open(filename, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


# Step 2: Make a list of every warehouse name that appears in the file.
def list_warehouses(orders):
    names = []
    for order in orders:
        warehouse = order["warehouse"]
        if warehouse not in names:
            names.append(warehouse)
    return sorted(names)


# Step 3: Add up revenue for shipped orders only, kept separately for each warehouse.
def shipped_revenue_by_warehouse(orders, warehouses):
    revenue = {}
    for warehouse in warehouses:
        revenue[warehouse] = 0.0
    for order in orders:
        if order["status"] == "Shipped":
            amount = int(order["quantity"]) * float(order["unit_price"])
            revenue[order["warehouse"]] = revenue[order["warehouse"]] + amount
    return revenue


# Step 4: Count how many pending orders each warehouse has.
def pending_count_by_warehouse(orders, warehouses):
    pending = {}
    for warehouse in warehouses:
        pending[warehouse] = 0
    for order in orders:
        if order["status"] == "Pending":
            pending[order["warehouse"]] = pending[order["warehouse"]] + 1
    return pending


# Step 5: Count how many orders were cancelled in total.
def count_cancelled(orders):
    total = 0
    for order in orders:
        if order["status"] == "Cancelled":
            total += 1
    return total


# Step 6: Find the warehouse holding the largest number of pending orders.
def warehouse_with_most_pending(pending):
    best_warehouse = "None"
    best_count = 0
    for warehouse in sorted(pending):
        if pending[warehouse] > best_count:
            best_warehouse = warehouse
            best_count = pending[warehouse]
    return best_warehouse, best_count


# Step 7: Show whole rupees as plain numbers, and keep paise only when needed.
def format_money(amount):
    if amount == int(amount):
        return str(int(amount))
    return f"{amount:.2f}"


# Step 8: Build the report as a list of text lines, warehouses in alphabetical order.
def build_report(warehouses, revenue, pending, cancelled):
    lines = []
    lines.append("Shipped revenue by warehouse:")
    for warehouse in warehouses:
        lines.append(f"{warehouse}: Rs {format_money(revenue[warehouse])}")
    lines.append(f"Orders cancelled: {cancelled}")
    top_warehouse, top_count = warehouse_with_most_pending(pending)
    lines.append(f"Warehouse with most pending orders: {top_warehouse} ({top_count})")
    total = sum(revenue.values())
    lines.append(f"Total shipped revenue: Rs {format_money(total)}")
    return lines


# Step 9: Write the finished report to a text file, one line per row.
def save_report(lines, filename):
    with open(filename, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")


# Step 10: Run all the steps in order, print the report, then save it.
def main():
    orders = read_orders("orders.csv")
    warehouses = list_warehouses(orders)
    revenue = shipped_revenue_by_warehouse(orders, warehouses)
    pending = pending_count_by_warehouse(orders, warehouses)
    cancelled = count_cancelled(orders)
    report = build_report(warehouses, revenue, pending, cancelled)
    for line in report:
        print(line)
    save_report(report, "summary.txt")


# This line makes the program start when the file is run.
if __name__ == "__main__":
    main()
