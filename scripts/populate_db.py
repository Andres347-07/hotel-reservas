from app import create_app, db
from app.models import RoomType, Room

app = create_app()
with app.app_context():
    db.session.query(Room).delete()
    db.session.query(RoomType).delete()
    rt1 = RoomType(name='simple', capacity=1, price=30.0)
    rt2 = RoomType(name='doble', capacity=2, price=50.0)
    rt3 = RoomType(name='suite', capacity=4, price=120.0)
    db.session.add_all([rt1,rt2,rt3]); db.session.commit()
    for i in range(1,6):
        db.session.add(Room(number=f'S{i}', room_type_id=rt1.id))
    for i in range(6,11):
        db.session.add(Room(number=f'D{i}', room_type_id=rt2.id))
    for i in range(11,14):
        db.session.add(Room(number=f'SU{i}', room_type_id=rt3.id))
    db.session.commit()
    print('populated')
