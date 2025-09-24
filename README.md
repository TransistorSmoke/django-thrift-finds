# Thrift Finds

Thrift Finds is a Django web application designed to showcase and manage thrift products. This project allows users to view and add products, providing a simple and user-friendly interface.

## Project Structure

```
thriftfinds
├── products
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── migrations
│   │   └── __init__.py
│   ├── models.py
│   ├── templates
│   │   └── base.html
│   ├── tests.py
│   ├── views.py
│   └── static
│       ├── css
│       │   └── custom.css
│       └── js
│           ├── bootstrap.min.js
│           └── jquery.slim.min.js
├── thriftfinds
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── db.sqlite3
├── manage.py
├── .gitignore
└── README.md
```

## Features

- **View Products**: Users can browse through a list of thrift products.
- **Add Products**: Users can add new thrift products to the database.
- **About Section**: Information about the application and its purpose.

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd thriftfinds
   ```
3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```
4. Run the migrations:
   ```
   python manage.py migrate
   ```
5. Start the development server:
   ```
   python manage.py runserver
   ```

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for details.