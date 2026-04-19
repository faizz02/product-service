from service import create_app, db
from service.models import Product

app = create_app()

def setup_module(module):
    with app.app_context():
        db.create_all()

def teardown_module(module):
    with app.app_context():
        db.session.remove()
        db.drop_all()

def test_list_products():
    with app.app_context():
        client = app.test_client()

        response = client.get("/products")
        assert response.status_code == 200