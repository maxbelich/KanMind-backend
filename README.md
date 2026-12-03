# Kanmind Backend

Kanmind Backend is a REST API for a Kanban-style task board, built with Django and Django REST Framework. Users can register, log in, create boards, add members, and manage tasks and comments on those boards. It is the server side for a separate Kanmind frontend and is meant for developers who run or extend the API locally.

## Quickstart

**Prerequisites:** Python 3.12 or newer and pip.

1. Clone the repository and change into the project folder:
    ```bash
    git clone git@github.com:maxbelich/KanMind-backend.git
    cd KanMind-backend
    ```
2. Create and activate a virtual environment. Use the block for your system:

    **macOS / Linux**

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

    **Windows (cmd)**

    ```bat
    python -m venv .venv
    .venv\Scripts\activate
    ```

3. Install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4. Create your environment file and fill in your own values:
    ```bash
    cp .env.template .env
    ```
5. Create the database tables:
    ```bash
    python manage.py migrate
    ```
6. (Optional) Create the guest account with demo data:
    ```bash
    python manage.py create_guest
    ```
7. Start the development server:
    ```bash
    python manage.py runserver
    ```

The API is now available at [http://127.0.0.1:8000/api/](http://127.0.0.1:8000/api/).

## Usage

### Configuration

Settings are read from the `.env` file in the project root:

| Variable               | Purpose                                                   |
| ---------------------- | --------------------------------------------------------- |
| `SECRET_KEY`           | Django secret key.                                        |
| `GUEST_EMAIL`          | Login e-mail of the guest account.                        |
| `GUEST_PASSWORD`       | Password of the guest account.                            |
| `DEBUG`                | `True` for local development, `False` on a server.        |
| `ALLOWED_HOSTS`        | Comma-separated hosts Django may serve.                   |
| `CORS_ALLOWED_ORIGINS` | Comma-separated frontend origins allowed to call the API. |

`GUEST_EMAIL` and `GUEST_PASSWORD` are only needed for `create_guest`. The command fails with a clear message if they are missing.

If `DEBUG` is missing, it defaults to `False`. Add your frontend's address to `CORS_ALLOWED_ORIGINS` if it runs on a different origin (for example `http://localhost:4200`).

### Admin panel

Create a superuser to access the Django admin:

```bash
python manage.py createsuperuser
```

You will be asked for an e-mail address, a full name and a password. The e-mail address is the login name. Then start the server and log in at [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/). There you can view and edit users, boards, tasks and comments.

### Authentication

Register or log in to receive a token, then send it with every other request:

```
Authorization: Token <your-token>
```

### Routes

All routes are prefixed with `/api/` and defined in `user_auth_app/api/urls.py`, `board_app/api/urls.py` and `task_app/api/urls.py`.

## Notes

- The project uses SQLite (`db.sqlite3`), which is fine for development.
- The project is split into three Django apps: `user_auth_app` (accounts and login), `board_app` (boards) and `task_app` (tasks and comments).
- Running `create_guest` again resets the guest's sample data.
