# Contacts Manager

A simple Python command-line application for managing contacts stored in an XML file.

## Features

- View all contacts
- Add new contacts
- Update existing contacts
- Delete contacts
- Store data in XML format
- No database required

## Project Structure

```text
.
├── app.py
├── contacts.xml
└── README.md
```

## Requirements

- Python 3.8+

Optional:

```bash
pip install pandas
```

If you use the version that displays contacts in a DataFrame.

## Running the Application

```bash
python app.py
```

## Menu

```text
1. Show contacts
2. Add contact
3. Update contact
4. Delete contact
5. Exit
```

## XML Format

Contacts are stored in `contacts.xml`:

```xml
<contacts>
    <contact>
        <id>1</id>
        <name>Eyal Gold</name>
        <phone>050-1234567</phone>
        <email>eyal@example.com</email>
    </contact>
</contacts>
```

## Example

Add a contact:

```text
ID: 3
Name: Noa Levi
Phone: 054-1112223
Email: noa@example.com
```

## Future Improvements

- Search contacts
- Sort contacts
- Import/Export CSV
- SQLite backend
- FastAPI REST API
- Tkinter GUI

## License

This project is provided for educational purposes.