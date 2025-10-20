from flask import Flask, request
from application.models import User, Session

app = Flask(__name__)

users = [User(1, "alice", "password123"), User(2, "bob", "secure456")]
sessions = []

@app.route("/login", methods=['POST'])
def login():
    username = request.form.get('username')  
    password = request.form.get('password')

    for user in users:
        if user.username == username and user.password == password:
            new_session = Session(user)
            sessions.append(new_session)
            return {"status": "Login successful", "session_active": new_session.active}
        
    print(username,password)
    return {"status": "Login failed"}, 401


@app.route("/sessions", methods=['GET'])
def list_sessions():
    active_sessions = [session for session in sessions if session.active]
    return {"active_sessions": [session.user.get_info() for session in active_sessions]}

@app.route("/logout", methods=['POST'])
def logout():
    username = request.form.get('username')
    