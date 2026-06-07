# Register Form App

A simple desktop registration form built with Python and Tkinter that stores user data in a local SQLite database and supports CSV export.

## Features

- Register users with National Code, Name, and Lastname
- Select field of expertise (Web, Network, Programming)
- Select age group via radio buttons
- Store records in a local SQLite database
- Delete existing records by National Code
- Export individual records to CSV

## Requirements

- Python 3.x
- Tkinter (included with standard Python installation)
- No additional packages required

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/register-form-app.git
   cd register-form-app
   ```

2. Run the application:
   ```bash
   python main.py
   ```

> **Note:** On some Linux systems, Tkinter may need to be installed separately:
> ```bash
> sudo apt-get install python3-tk
> ```

## Usage

| Button | Description |
|--------|-------------|
| **Import** | Save the form data into the SQLite database |
| **Delete** | Remove a record by National Code |
| **Register** | Export the current form data to a CSV file |

## Database

The app automatically creates a `form.db` SQLite file in the same directory as `main.py`. The database contains a single `user` table with the following columns:

| Column | Type | Description |
|--------|------|-------------|
| code | TEXT (PK) | National Code |
| name | TEXT | First Name |
| family | TEXT | Last Name |
| web | TEXT | Web field selection |
| network | TEXT | Network field selection |
| programming | TEXT | Programming field selection |
| age | TEXT | Age group |

## Project Structure

```
register-form-app/
├── main.py        # Main application
├── README.md      # This file
├── .gitignore     # Git ignore rules
└── requirements.txt
```

## License

This project is open source and available under the [MIT License](LICENSE).
