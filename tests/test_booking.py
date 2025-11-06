import pytest
from app import create_app, db
from app.models import User, RoomType, Room, Booking

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        with app.app_context():
            db.drop_all(); db.create_all()
            u = User(email='a@a.com', password='pw')
            db.session.add(u); db.session.commit()
            rt = RoomType(name='simple', capacity=1, price=20.0); db.session.add(rt); db.session.commit()
            r = Room(number='S1', room_type_id=rt.id); db.session.add(r); db.session.commit()
        yield client

def login(client):
    client.post('/auth/register', json={'email':'test@test.com','password':'pw'})
    client.post('/auth/login', json={'email':'test@test.com','password':'pw'})

def test_reserve_conflict(client):
    login(client)
    rv1 = client.post('/reserve', json={'room_id':1,'start_date':'2025-11-20','end_date':'2025-11-22'})
    assert rv1.status_code == 200
    rv2 = client.post('/reserve', json={'room_id':1,'start_date':'2025-11-21','end_date':'2025-11-23'})
    assert rv2.status_code == 400
