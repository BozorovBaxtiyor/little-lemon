LITTLE LEMON - Back-end developer capstone project
===================================================

SETUP
-----
1. python3 -m venv .venv && source .venv/bin/activate
2. pip install -r requirements.txt
3. Create the MySQL database:
       mysql -u root -p -e "CREATE DATABASE littlelemon;"
4. Database credentials are read from environment variables (defaults in brackets):
       DB_NAME [littlelemon], DB_USER [root], DB_PASSWORD [empty],
       DB_HOST [127.0.0.1], DB_PORT [3306]
   Example:  export DB_PASSWORD=yourpassword
5. python manage.py migrate
6. python manage.py runserver

STATIC HTML
-----------
GET  /                                  Little Lemon home page (Django template + static CSS)

AUTHENTICATION / REGISTRATION
-----------------------------
POST /api/registration/                 Register a user  {"username", "email", "password"}
POST /api/api-token-auth/               Get a token      {"username", "password"}
POST /auth/users/                       Register (Djoser)
POST /auth/token/login/                 Get a token (Djoser)
GET  /auth/users/me/                    Current user (token required)

Send the token in the header:   Authorization: Token <your_token>

MENU API
--------
GET    /api/menu/                       List menu items (public)
POST   /api/menu/                       Create item  {"title", "price", "inventory"}  (token)
GET    /api/menu/<id>/                  Single item (public)
PUT    /api/menu/<id>/                  Update item (token)
PATCH  /api/menu/<id>/                  Partial update (token)
DELETE /api/menu/<id>/                  Delete item (token)

BOOKING API (token required for all)
------------------------------------
GET    /api/bookings/                   List bookings
POST   /api/bookings/                   Create  {"name", "no_of_guests", "booking_date": "2026-12-24T19:00:00Z"}
GET    /api/bookings/<id>/              Single booking
PUT    /api/bookings/<id>/              Update booking
PATCH  /api/bookings/<id>/              Partial update
DELETE /api/bookings/<id>/              Delete booking

UNIT TESTS
----------
python manage.py test restaurant
(tests are in restaurant/tests/test_models.py and restaurant/tests/test_views.py)

INSOMNIA
--------
Import insomnia_collection.json into Insomnia (Application > Import) to get
ready-made requests for every endpoint above. Base URL: http://127.0.0.1:8000
