import pytest
from app import create_app, db
from app.models import RoomType, Room

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        with app.app_context():
            db.drop_all(); db.create_all()
            rt = RoomType(name='simple', capacity=1, price=20.0)
            db.session.add(rt); db.session.commit()
            db.session.add(Room(number='S1', room_type_id=rt.id))
            db.session.commit()
        yield client

def test_search_returns_available(client):
    rv = client.get('/search?start_date=2025-11-10&end_date=2025-11-12&type=simple')
    assert rv.status_code == 200
    data = rv.get_json()
    assert isinstance(data, list)
    assert len(data) == 1
