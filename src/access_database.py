from database import init_db, db_session
from models import User, Card, Expansion

init_db()

def add_users():
    if not len(User.query.all()):
        u1 = User("Josh")
        db_session.add(u1)

        u2 = User("Lizzy")
        db_session.add(u2)

        db_session.commit()


if __name__ == "__main__":
    add_users()
    print(User.query.all())
    print("db_session.add(u)")
    print("db_session.commit()")
    print("User.query.all()")
