# Pokemon Collection Tracker

This is a simple web app used to keep track of your pokemon card collection.
It is built in python using Flask.

## Setup

The login manager needs a secret key to work. It doesn't actually matter what the key is, so you can make use of the python secrets library.
```bash
python -c 'import secrets; print(secrets.token_hex())' | awk '{print "SECRET_KEY="$1}' > .env
```

You will need an api key from [vendortools](https://api.vendortools.net/).
```bash
TCG_KEY=your_key
TCG_SECRET=your_secret
```

### UV

It is recommended to use the `uv` package manager to set up the project. This will ensure the correct version of python is being used.

```bash
uv sync
```

To run the program, make sure you're in the src directory.
```bash
cd src/
uv run flask run
```

This will run the web application locally. To run it on the local network, you have to change the host flag.

```bash
uv run flask run --host=0.0.0.0
```

### Venv

If you don't want to use `uv`, then you can just use venv and pip.

> This won't ensure that the correct python version is being used, and may cause problems with older or newer versions.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

To run the program, make sure you're in the src directory.
```bash
cd src/
flask run
```

This will run the web application locally. To run it on the local network, you have to change the host flag.
```bash
flask run --host=0.0.0.0
```

