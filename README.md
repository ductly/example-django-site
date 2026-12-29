# example-django-site

A small Django guestbook served on a public HTTPS URL by
[Ductly](https://ductly.io), using the
[`ductly` Python SDK](https://github.com/ductly/ductly-python). There is no
separate tunnel to run: `python manage.py runserver` opens it.

## Run it

You need Python 3.10 or newer and a free Ductly account.

```bash
git clone https://github.com/ductly/example-django-site
cd example-django-site
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

The first run signs you in to Ductly through the browser, then prints your
public URL:

```console
Opening a Ductly tunnel…
Ductly: serving https://quiet-river.via.ductly.io  (permanent URL → http://127.0.0.1:8000)
```

Open that URL on your phone, or send it to a friend, and sign the guestbook.
It stays the same on every run, and the tunnel stays open when you edit code
and Django reloads.

Without a browser (a container or remote server), sign in with an API key from
the Ductly portal: run `ductly auth login --with-key`, or set `DUCTLY_API_KEY`.

> **The site is public while `runserver` is running.** `DEBUG` is on, so
> anyone with the URL can also see Django's debug pages. Give admin users
> strong passwords, and don't use this setup as a production deployment.

To moderate entries, run `python manage.py createsuperuser` and sign in at
`/admin/` on your public URL.

## How it works

The integration is one line in [`config/settings.py`](config/settings.py):

```python
INSTALLED_APPS = [
    "ductly.django",  # before django.contrib.staticfiles
    # ...
    "django.contrib.staticfiles",
]
```

It extends `runserver` to open the tunnel, and adds the public hostname to
`ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` while the server runs. That is why
the form and the admin work over the public URL without further settings.
Everything in [`guestbook/`](guestbook) is ordinary Django.

## Options

```bash
python manage.py runserver --no-ductly  # local only, no tunnel
```

These can be set in `config/settings.py` or as environment variables:

| Setting | Effect |
|---|---|
| `DUCTLY_ENABLED=False` | Open a tunnel only with `runserver --ductly`. |
| `DUCTLY_HOSTNAME` | Serve a hostname you have reserved instead of your permanent URL. |
| `DUCTLY_TEMPORARY=True` | Use a new temporary URL on every run. |
| `DUCTLY_API_KEY` | Use this API key instead of the saved sign-in. Keep it out of version control. |

See the [SDK's Django guide](https://ductly-sdk-for-python.readthedocs.io/en/latest/django.html)
for the rest.

## Tests

```bash
python manage.py test
```

The tests don't open a tunnel or need a Ductly account.
