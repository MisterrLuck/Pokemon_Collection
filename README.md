# Pokemon Collection Tracker
This is a simple web app used to keep track of your pokemon card collection.
It is built in python using Flask

## Setup

```bash
git pull https://github.com/MisterrLuck/Pokemon_Collection.git
cd Pokemon_Collection # This might be wrong idrk
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

You will have to setup a secret key for the login manager. IDK why, there are no passwords. It doesn't matter what the key actually is, as long as it is "secret".

Run this line to create the secret key for you.
```bash
python -c 'import secrets; print(secrets.token_hex())' | awk '{print "SECRET_KEY="$1}' > .env
```

Navigate to the src directory to run the application
```bash
cd src/
```

To run the app on only the host computer, run
```bash
flask run
```

To run the app on the local network, run
```bash
flask run --host=0.0.0.0
```

This will output an ip address in which the program is running. Just navigate to the URL in your web browser
