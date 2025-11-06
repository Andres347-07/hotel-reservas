from flask import Blueprint, request, jsonify
from .models import RoomType, Room, Booking, Payment
from . import db
from datetime import datetime, date
from flask_login import login_required, current_user

bp = Blueprint('routes', __name__)

def room_available(room_id, start_date, end_date):
    conflicts = Booking.query.filter(
        Booking.room_id==room_id,
        Booking.status!='cancelled',
        Booking.start_date < end_date,
        Booking.end_date > start_date
    ).count()
    return conflicts == 0

@bp.route('/search', methods=['GET'])
def search():
    sd = request.args.get('start_date')
    ed = request.args.get('end_date')
    rtype = request.args.get('type')
    if not sd or not ed:
        return jsonify({'error':'start_date and end_date required'}), 400
    sd_dt = datetime.fromisoformat(sd).date()
    ed_dt = datetime.fromisoformat(ed).date()
    q = Room.query
    if rtype:
        rt = RoomType.query.filter_by(name=rtype).first()
        if not rt:
            return jsonify([]) 
        q = q.filter_by(room_type_id=rt.id)
    rooms = []
    for r in q.all():
        if room_available(r.id, sd_dt, ed_dt):
            rooms.append({'id':r.id,'number':r.number,'type':r.room_type.name,'price':r.room_type.price})
    return jsonify(rooms)

@bp.route('/reserve', methods=['POST'])
@login_required
def reserve():
    data = request.json
    room_id = data['room_id']
    sd = datetime.fromisoformat(data['start_date']).date()
    ed = datetime.fromisoformat(data['end_date']).date()
    if not room_available(room_id, sd, ed):
        return jsonify({'error':'room not available'}), 400
    b = Booking(user_id=current_user.id, room_id=room_id, start_date=sd, end_date=ed, status='reserved')
    db.session.add(b); db.session.commit()
    return jsonify({'msg':'reserved','booking_id':b.id})

@bp.route('/pay', methods=['POST'])
@login_required
def pay():
    data = request.json
    booking_id = data['booking_id']
    method = data.get('method','card-sim')
    booking = Booking.query.get(booking_id)
    if not booking or booking.user_id != current_user.id:
        return jsonify({'error':'booking not found'}), 404
    p = Payment(booking_id=booking_id, amount=100.0, method=method, status='success')
    booking.status = 'paid'
    db.session.add(p); db.session.commit()
    return jsonify({'msg':'payment success','payment_id':p.id})
