from flask import Flask
from flask_login import LoginManager
from config import Config
from models import db, User
from auth import auth
from tasks import tasks
from employees import employees

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

app.register_blueprint(auth)
app.register_blueprint(tasks)
app.register_blueprint(employees)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
  
  
  
if __name__ == "__main__":
    app.run(debug=True)  

