'''
PSUEDOCODE:
create list for books, basket, and sales_history in main
call menu function, pass in lists, display options.
displaying options as a while loop to continue returning to menu.
input for option will connect to function of that option, passing in required lists
after selection, continue showing menu until user enters exit option, then break.

functions:

display_books(books)
prints available books as an ordered list

add_new(books)
asks for title as input, adds title to book list

search(books)
asks for title as input, searches book list for availability

add_to_basket(books, basket)
asks for book as input, if exists, adds to basket list

remove_from_basket(basket)
removes inputted title from basket

view_basket(basket)
shows titles in basket as a list
if empty, displays message and shows empty basket

complete_purchase(basket, sales_history)
checks if basket empty, if yes message displayed
otherwise, displays list of books in basket, and total books purchases
clears basket for next customer

view_sales_report(sales_history)
checks if purchased books,
if len(sales_history) not zero, displays total books sold
user can input title to see how many number for how many copies of that title
return value for copies

start_new(basket)
checks if basket is clear,
option to clear if not
prints, ready for next customer


during purchase, all books in basket get added to sales_history, sales history is never cleared
basket emptied with .pop() after purchase is complete.
'''

#shows all available books, prints as list
def display_books(books):
    print("AVAILABLE BOOKS")
    if len(books) == 0:
        print("There are no available books at this time. ")
    else:
        for index, book in enumerate(books):
            print(f"{index + 1}. {book}")
    print(f"Total titles: {len(books)}")

# asks for title as input, adds title to available book list
def add_new(books):
    title = input("Enter a book title: ").strip()
    if title == "" or title in books:
        print("Invalid book title. Returning to main menu.")
    else:
        books.append(title)
        print(f"{title} has been added to book list. ")


# asks for title as input, searches book list for availability
def search(books):
    title = input("Enter a book title to determine if it is available: ").strip()
    if title in books:
        print(f"{title} is in stock!")
    else:
        print(f"{title} wasn't found. Search is spelling and case-sensitive, check available books to determine availability. ")

# asks for book as input, if exists, adds to basket list
def add_to_basket(books, basket):
    book = input("What book would you like to add to your basket? ").strip()
    if book in books:
        basket.append(book)
    else:
        print("Sorry, that title doesn't exist.")
    print("YOUR SHOPPING BASKET")
    for index, title in enumerate(basket):
        print(f"{index + 1}. {title}")
 #asks for title to remove, removes inputted title
def remove_from_basket(basket):
    title= input("What title would you like to remove from your basket? ").strip()
    if title in basket:
        basket.remove(title)
    else:
        print(f"Sorry, {title} is not in your basket.")
    print("YOUR SHOPPING BASKET")
    for index, title in enumerate(basket):
        print(f"{index + 1}. {title}")


# shows titles in basket as a list
# if empty, displays message and shows empty basket
def view_basket(basket):
    if len(basket) == 0:
        print("Your shopping basket is empty. Go and browse books from our main menu!")
    else:
        print("YOUR SHOPPING BASKET")
        for index, title in enumerate(basket):
            print(f"{index + 1}. {title}")
    print(f"Total Books: {len(basket)}")
#checks if basket empty, if yes message displayed
#otherwise, displays list of books in basket, and total books purchases
#clears basket for next customer
def complete_purchase(basket, sales_history):
    if len(basket)==0:
        print("Basket is empty. Add books to complete a purchase.")
    else:
        print("Books being purchased:")
        for index, title in enumerate(basket):
            print(f"{index + 1}. {title}")
            sales_history.append(title)
        print(f"Total books purchased: {len(basket)}")
        while len(basket) >0:
            basket.pop()
        print("Thank you for your purchase!")

# checks if purchased books,
# if len(sales_history) not zero, displays total books sold
# user can input title to see how many number for how many copies of that title
# return value for copies
def view_sales_report(sales_history):
    copies = 0
    if len(sales_history)==0:
        print("There are no purchases to display")
    else:
        print(f"Total books sold: {len(sales_history)}")
        for index, title in enumerate(sales_history):
            print(f"{index + 1}. {title}")
        book = input("Enter a title to see copies sold?")
        for i in range(len(sales_history)):
            if sales_history[i] == book:
                copies +=1
        print(f"There were {copies} copies of {book} sold.")
    return copies
# checks if basket is clear,
# option to clear if not
# prints ready for next customer
def start_new(basket):
    if len(basket) > 0:
        print("Not ready for a new customer, empty basket or complete purchase first.")
        while True:
            answer = input("Would you like to empty the basket? (yes/no): ").strip().lower()
            if answer == "yes":
                while len(basket) > 0:
                    basket.pop()
                print("Ready for next customer!")
                break

            elif answer == "no":
                print("Basket saved.")
                break
            else:
                print("Enter yes or no, try again.")
                continue
    else:
        print("Ready for next customer!")


# displaying options as a while loop to continue returning to menu.
# input for option will connect to function of that option, passing in required lists
# after selection, continue showing menu until user enters exit option, then break.
def display_menu(books, basket, sales_history):
    while True:
        print("==============================")
        print("     THE LITTLE BOOKSHOP")
        print("==============================")
        print("""
1. Display available books
2. Add a new title to the shop
3. Search for a book
4. Add a book to the basket
5. Remove a book from the basket
6. View the basket
7. Complete purchase
8. View sales report
9. Start a new customer
10. Exit """)
        menu_option = input("Enter your choice: ").strip().lower()
        try:
            menu_option = int(menu_option)
            if menu_option < 1 or menu_option > 10:
                raise ValueError ("Input an integer between 1 and 10")
        except ValueError as e:
            print("Invalid input for option choice." ,e )

        else:
            if menu_option == 1:
                display_books(books)
                continue
            elif menu_option == 2:
                add_new(books)
                continue
            elif menu_option == 3:
                search(books)
                continue
            elif menu_option == 4:
                add_to_basket(books, basket)
                continue
            elif menu_option == 5:
                remove_from_basket(basket)
                continue
            elif menu_option == 6:
                view_basket(basket)
                continue
            elif menu_option == 7:
                complete_purchase(basket, sales_history)
                continue
            elif menu_option == 8:
                view_sales_report(sales_history)
                continue
            elif menu_option == 9:
                start_new(basket)
                continue
            elif menu_option == 10:
                print("Thanks for visiting the book store!")
                break


# create list for books, basket, and sales_history in main
# call menu function, pass in lists, display options.
def main():
    books = ["Moonlight Tales", "Python Puzzles", "Garden Stories"]  # titles currently available for purchase
    basket = []  # titles selected by the customer
    sales_history = []  # titles of books purchased in total by all customers
    display_menu(books, basket, sales_history)


if __name__ == '__main__':
    main()
