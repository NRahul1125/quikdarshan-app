# QuikDarshan — Temple Darshan & Pooja Ticket Booking

**Live app:** https://quikdarshan.onrender.com

Booking temple darshan and pooja tickets usually means queues, phone calls, or visiting in person. QuikDarshan is a Django e-commerce web app where devotees browse temples, add darshan/pooja tickets to a cart, check out online, and track their orders.

## Features

- **Temple catalog** — browse temples and available darshan/pooja tickets
- **Cart & checkout** — add tickets to cart, complete checkout, confirmation page
- **Accounts** — signup/login (email as username), order tracking for logged-in users
- **Admin panel** — Django admin to manage temples, tickets and orders
- **Pages** — home, about, contact, checkout, thank-you, authentication flows

## Tech stack

- **Backend:** Python, Django 4.2
- **Frontend:** Django templates, HTML, CSS, JavaScript (`templates/`, `static/`)
- **Database:** SQLite (local/demo; database not committed in this public copy)
- **Deployment:** Render blueprint (`render.yaml`)

## Project structure

```
authcart/     # app: models, views, urls, admin, migrations
ecommerce/    # project settings, root urls, wsgi/asgi
templates/    # base, index, checkout, about, contact, authentication
static/       # css, js, images, vendor assets
render.yaml   # Render deployment blueprint
```

## Run locally

```bash
python -m venv env
env\Scripts\activate        # Windows
pip install django==4.2
python manage.py runserver 8000
# open http://127.0.0.1:8000
```

> Templates are cached per process in this build — restart `runserver` after editing templates.

## Deploy on Render

1. Push the repo to GitHub.
2. On [dashboard.render.com](https://dashboard.render.com): **New + → Blueprint**, connect the repo, apply.
3. Environment is set automatically: `DJANGO_DEBUG=false` and `DJANGO_SECRET_KEY` (rotate it in the dashboard's Environment tab).

## Notes & limitations

- This public copy excludes the local SQLite database and temple media images; run migrations and add your own catalog data/images. Free-tier Render uses an ephemeral disk, so runtime data (orders, new accounts) is lost on restart — switch to managed PostgreSQL for production use.
- Change the seeded admin password after first login, and remove the committed database before making any fork public.

## Author

**Nakidi Rahul** — [GitHub](https://github.com/NRahul1125) · [LinkedIn](https://linkedin.com/in/nakidirahul)
