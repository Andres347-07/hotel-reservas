from flask import Blueprint, request, jsonify
from .models import User
from . import db
from flask_login import login_user, logout_user, login_required, current_user

bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.route('/register', methods=['POST'])
def register():
    data = request.json
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error':'email exists'}), 400
    u = User(email=data['email'], password=data['password'])
    db.session.add(u); db.session.commit()
    return jsonify({'msg':'registered','user_id':u.id})

@bp.route('/login', methods=['POST'])
def login():
    data = request.json
    u = User.query.filter_by(email=data['email'], password=data['password']).first()
    if not u:
        return jsonify({'error':'invalid credentials'}), 401
    login_user(u)
    return jsonify({'msg':'logged in','user_id':u.id})

@bp.route('/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    return jsonify({'msg':'logged out'})
