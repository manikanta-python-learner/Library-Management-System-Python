print("=" * 50)
print("          LIBRARY MANAGEMENT SYSTEM")
print("=" * 50)

member_name = input("Enter Member name: ")
member_id = input("Enter Member ID: ")

books = []

while True:
    print("\nChoose Correct Option: ")
    print("1. Add Books")
    print("2. View Books")
    print("3. Search Books")
    print("4. Issue Book")
    print("5. Return Book ")
    print("6. Delete Book ")
    print("7. Exit")
    
    try:
        choice = int(input("Choose option (1-7): "))
    except ValueError:
        print("❌ Invalid input! Please enter a number between 1 and 7.")
        continue
    
    if choice == 1:
        book_name = input("Enter Book Name: ")
        author_name = input("Enter author name: ")
        book_id = input("Enter Book Id: ")
        
        book = {
            "book_name": book_name,
            "author_name": author_name,
            "book_id": book_id,
            "status": "Available"
        }
    
        books.append(book)
        print("✅ Book Added Successfully!")
        
    elif choice == 2:
        if len(books) == 0:
            print("❌ No Books Available!")
        else:
            for book in books:
                print("📖 Book Name :", book["book_name"])
                print("✍️ Author Name :", book["author_name"])
                print("🆔 Book ID :", book["book_id"])
                print("📚 Status :", book["status"])
                print("-" * 40)
                
    elif choice == 3:
        search_book = input("Enter Book name: ")
        found = False
        for book in books:
            if book["book_name"].lower() == search_book.lower():
                print("✅ Book Found")
                print("📖 Book Name :", book["book_name"])
                print("✍️ Author :", book["author_name"])
                print("🆔 Book ID :", book["book_id"])
                print("📚 Status :", book["status"])
                found = True
                
        if not found:
            print("❌ Book Not Found!")
                
    elif choice == 4:
        issue_book = input("Enter Book Name To Issue: ")
        found = False

        for book in books:
            if book["book_name"].lower() == issue_book.lower():
                found = True
                if book["status"] == "Available":
                    book["status"] = "Issued"
                    print("✅ Book Issued Successfully!")
                else:
                    print("❌ Book Already Issued!")
                break # Found the book, can stop searching

        if not found:
            print("❌ Book Not Found!")
                                        
    elif choice == 5:
        return_book = input("Enter Book Name to Return: ")
        found = False

        for book in books:
            if book["book_name"].lower() == return_book.lower():
                found = True
                if book["status"] == "Issued":
                    book["status"] = "Available"
                    print("✅ Book Returned Successfully!")
                else:
                    print("❌ Book is Already Available!")
                break

        if not found:
            print("❌ Book Not Found!")
        
    elif choice == 6:
        delete_book = input("Enter Book Name To Delete: ")
        found = False

        for book in books:
            if book["book_name"].lower() == delete_book.lower():
                books.remove(book)
                print("🗑️ Book Deleted Successfully!")
                found = True
                break

        if not found:
            print("❌ Book Not Found!")   
    
    elif choice == 7:
        print("\n===================================")
        print("📚 Thank You for Using")
        print("    LIBRARY MANAGEMENT SYSTEM")
        print("👋 Visit Again!")
        print("===================================")
        break
        
    else:
        print("❌ Invalid Option! Please choose between 1 and 7.")