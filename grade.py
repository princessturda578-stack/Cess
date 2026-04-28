file_path = "C:\\Prelim_Turda\\File_Read.txt"
with open(file_path, "r") as file:
    content = file.read()
    print(content)

    save_product_record(product_name, price, category, stock, stock_status)
    print("Record saved successfully!\n")

    choice = input("Do you want to add another product? (yes/no): ").lower()
    if choice != "yes":
        print("Exiting the program. Goodbye!")
        break
