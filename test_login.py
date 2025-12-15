import requests

resp = requests.post("http://127.0.0.1:5000/api/login", json={
    "email": "admin@example.com",
    "password": "admin123"
})
print(resp.json())



# from app import User
# user = User.query.filter_by(email="mayankmishra3442@gmail.com").first()
# print(user.password)

# from app import db, User
# from werkzeug.security import generate_password_hash

# user = User.query.filter_by(email="mayankmishra3442@gmail.com").first()
# user.password = generate_password_hash("actual_plain_password", method='pbkdf2:sha256')
# db.session.commit()

from werkzeug.security import generate_password_hash
from app import db, User

# user = User.query.filter_by(email="mayankmishra3442@gmail.com").first()
# user.password = generate_password_hash("mayank123", method='pbkdf2:sha256')
# db.session.commit()