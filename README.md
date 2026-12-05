# NevyuRead: a Django library site

An online library with a book catalog, personal bookshelves, reviews and ratings, reader blogs and a real-time chat. The look is a retro, early-web "ant colony" theme inspired by Bernard Werber's novels: a starry background, pixel GIFs and glowing panels.

The site works on desktops, tablets and phones.

![Home page](docs/screenshots/home.png)

## Features

### Home
- **NevMail**: a news feed from the site admins.
- **Top book**: the book picked by an admin, in a scrolling ticker.
- **NevChat**: a shared real-time chat on WebSockets (Django Channels). Messages are sent over HTMX without reloading the page. Guests can read it and see a prompt to log in before writing.

### Catalog
- Book covers with pagination, 12 books per page. Pages switch over HTMX without reloading.
- A large catalog at `/books/` with 27 books per page.
- A **NEW!** sticker on the five most recently added books.
- A scrolling strip of authors and a "Recently added" ticker.
- Clicking a cover opens a quick-view card. It closes with Esc or a click outside.

| Catalog | Large catalog |
|---|---|
| ![Catalog](docs/screenshots/catalog.png) | ![Large catalog](docs/screenshots/books.png) |

### Book page
- Cover, title, genre, page count, date added and who added it.
- **Rating** from 1 to 5 stars. The stars preview on hover, and the average and number of ratings update instantly after a click. Guests are sent to the login page.
- **Reviews** with a category and an optional image, plus the author's own rating next to each review.
- Add the book to your shelf. Its uploader, a moderator or an admin can delete it after a confirmation.

![Book page](docs/screenshots/book_detail.png)

### Adding books and authors
- Book form: cover, title, category, genre, description and page count. If the form has errors, the entered values are kept.
- A separate form for authors: photo, genre, biography and dates of life.

![Add a book](docs/screenshots/add_book.png)

### Profile and bookshelf
- A personal profile with an avatar you can change.
- **My library**: books saved to your shelf, with search by title and a book counter. Long titles are cut with a fade and scroll sideways on hover.
- A delete mode for removing books from the shelf.
- Your own blog posts.
- Other users' profiles and shelves are public.

![Profile](docs/screenshots/profile.png)

### Blogs
- Posts about books with an image, genre and text.
- The author's avatar and nickname link to their profile.

![Blogs](docs/screenshots/blogs.png)

### Sign up and log in
- Sign-up asks for first name, last name, username, email and password. Errors are shown as a list, the filled-in fields are kept, and you are logged in straight after signing up.
- The custom user model is based on `AbstractUser` and adds an avatar and a moderator flag.
- Private pages send you to the login page and bring you back after you log in.

| Log in | Sign up |
|---|---|
| ![Log in](docs/screenshots/login.png) | ![Sign up](docs/screenshots/registration.png) |

### On phones and tablets
The desktop layout is a fixed 1200px frame. On narrower screens it reflows:
- **Laptops and tablets:** the home page becomes a three-column grid, and wide blocks shrink to fit.
- **Phones:** everything stacks into one column, the menu wraps onto two lines, and the profile name shrinks to stay on one line.

![Mobile screens: home, catalog, book page, profile](docs/screenshots/mobile.png)

## Tech stack

- **Python 3.13**, **Django 5.1**
- **Django Channels** + **Daphne**: WebSocket chat over ASGI
- **django-htmx**: catalog pages and chat without page reloads
- **Pillow**: cover and avatar uploads
- **SQLite**
- HTML, CSS, JavaScript, jQuery (ratings), Bootstrap Icons, Google Fonts

## Getting started

```bash
git clone https://github.com/Nevyu/Library-django.git
cd Library-django
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux / macOS
pip install -r requirements.txt
cd mytest
python manage.py migrate
python manage.py seed_demo      # fill the database with demo data
python manage.py runserver
```

Then open http://127.0.0.1:8000/.

### Demo data

`seed_demo` fills an empty database with test content: 34 books with covers and descriptions, 5 authors, reviews and ratings, bookshelves, news, blog posts and chat messages. All users and messages are made up. The screenshots above were taken on this data.

| Username | Password | Role |
|---|---|---|
| `librarian` | `demo12345` | admin (can post news, has access to `/admin/`) |
| `anna_reads`, `ant_colony`, `max_scifi`, `lera_books`, `philosopher42` | `demo12345` | regular users |

The command only runs on an empty database. To start over, delete `mytest/db.sqlite3` and the `mytest/media/` folder, then run `migrate` and `seed_demo` again.

### Useful URLs

- Site: http://127.0.0.1:8000/
- Log in: http://127.0.0.1:8000/lol/login/
- Sign up: http://127.0.0.1:8000/lol/registration/
- Admin: http://127.0.0.1:8000/admin/

## Project structure

```
mytest/
├── mytest/        # project settings, ASGI (Channels), root URLs
├── main/          # catalog, books, authors, reviews, ratings, shelf, news, chat
│   ├── consumers.py   # WebSocket chat consumer
│   ├── routing.py     # WebSocket routes
│   ├── management/commands/seed_demo.py  # demo data seeder
│   ├── templates/     # page templates and HTMX partials
│   └── static/main/css/
│       ├── main.css        # base retro theme
│       ├── ux.css          # readability, focus states, buttons, small UX fixes
│       └── responsive.css  # tablet and phone layouts
├── description/   # blogs and other users' profiles
├── users/         # user model, sign-up, login, profile
└── manage.py
```

The `db.sqlite3` database and the `media/` folder with uploaded files are not in the repository (see `.gitignore`). They are created when you run `migrate` and `seed_demo`.
