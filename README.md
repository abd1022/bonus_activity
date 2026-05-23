# Library Management System

This project is a fully menu-driven **Library Management System** built in Python. It runs in the terminal and lets you manage books, members, book issuing, book returns, searches, and saved data from one simple menu.

The system is designed to be easy to use, beginner-friendly, and practical for small libraries, class projects, or Python practice.

## Features

- Add new books with ISBN, title, author, publication year, and quantity.
- Register new members with an automatically generated member ID.
- View all books and all members.
- Search books by title, author, or ISBN.
- Issue books to registered members.
- Return issued books.
- View all active issued books.
- Delete books and members safely.
- Save and load all records using JSON persistence.
- Show a quick summary of the library status.

## How It Works

The system stores three kinds of records:

- **Books**: Each book has an ISBN, title, author, publication year, total copies, and available copies.
- **Members**: Each member has a generated member ID, name, phone number, and email address.
- **Loans**: Each issued book is tracked as a loan entry with the ISBN, member ID, and issue timestamp.

When a book is issued, the available copy count is reduced by one. When the book is returned, the available copy count is increased again and the loan record is removed.

All data is saved to a local file named `library_data.json` in the same folder as the Python script.

## Requirements

- Python 3.9 or later

No third-party libraries are required. The project uses only Python's built-in modules.

## Project Files

- `library_management_system.py`: Main application file.
- `library_data.json`: Automatically created data file that stores saved records.

## Running the Project

1. Open a terminal in the project folder.
2. Run the application:

```bash
python library_management_system.py
```

3. Use the menu to choose actions by entering the corresponding number.

## Menu Options

The application shows the following menu:

1. Add Book
2. Add Member
3. Show All Books
4. Show All Members
5. Search Books
6. Issue Book
7. Return Book
8. Show Issued Books
9. Delete Book
10. Delete Member
11. Save Data
12. Load Data
13. Show Summary
0. Exit

### 1. Add Book

Use this option to store a new book in the system. You will be asked for:

- ISBN
- Title
- Author
- Publication year
- Number of copies

The system automatically makes all copies available when the book is added.

### 2. Add Member

Use this option to register a new member. You will enter:

- Name
- Phone number
- Email address

The system automatically creates a member ID such as `M001`, `M002`, and so on.

### 3. Show All Books

Displays every book currently stored in the system along with total and available copies.

### 4. Show All Members

Displays all registered members and their details.

### 5. Search Books

Search books by typing part of a title, author name, or ISBN. Matching records are shown immediately.

### 6. Issue Book

Issues a book to a member. You must provide:

- ISBN of the book
- Member ID of the borrower

The book can only be issued if the book exists, the member exists, and at least one copy is available.

### 7. Return Book

Returns a book that was previously issued. You must provide:

- ISBN
- Member ID

The system finds the matching active loan and restores the book copy.

### 8. Show Issued Books

Lists all currently issued books with the related member name and issue date/time.

### 9. Delete Book

Deletes a book from the library database. A book cannot be deleted while any copy is still issued.

### 10. Delete Member

Deletes a member record. A member cannot be deleted while they still have an active issued book.

### 11. Save Data

Manually saves the current data to `library_data.json`.

### 12. Load Data

Loads saved data from `library_data.json` into the program.

### 13. Show Summary

Shows the total number of books, members, and active issues.

### 0. Exit

Saves all data automatically and closes the program.

## Example Workflow

1. Start the program.
2. Add one or more books.
3. Add one or more members.
4. Issue a book to a member.
5. Check the issued books list.
6. Return the book later.
7. Save the data or exit safely.

## Data Persistence

The program automatically saves records in JSON format. This means:

- Your data is preserved after closing the app.
- You can restart the app and load the same data again.
- The saved file is easy to inspect or back up manually.

If you want to reset the system, delete `library_data.json` and run the program again.

## Input Rules

- ISBN, title, author, phone, and email cannot be empty.
- Publication year must be a valid whole number.
- Number of copies must be at least 1.
- Menu selections must match one of the numbers shown on screen.

## Good Practices Built Into the System

- Prevents duplicate ISBN entries.
- Prevents issuing books that are not available.
- Prevents deleting books or members with active loans.
- Keeps book availability in sync with issue and return actions.

## Possible Future Improvements

- Add due dates and overdue tracking.
- Add fines for late returns.
- Export reports to CSV or PDF.
- Add a GUI using Tkinter or PyQt.
- Add administrator login and password protection.
- Add genre, shelf location, and publisher fields.

## Troubleshooting

### The program does not start

Make sure Python is installed and available in your terminal.

### Saved data is missing

Check whether `library_data.json` still exists in the same folder as the script.

### A book or member cannot be deleted

This usually means there is still an active issue record linked to that book or member.

## License

You can use and modify this project for learning, class assignments, and personal practice.