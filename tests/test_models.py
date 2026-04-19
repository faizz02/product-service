from service import create_app, db
from service.models import Product
from tests.factories import ProductFactory

app = create_app()

def setup_module(module):
    with app.app_context():
        db.create_all()

def teardown_module(module):
    with app.app_context():
        db.session.remove()
        db.drop_all()

def setup_function(function):
    """Reset database sebelum tiap test"""
    with app.app_context():
        db.session.query(Product).delete()
        db.session.commit()

def test_create_and_read():
    with app.app_context():
        product = ProductFactory()
        product.create()

        found = Product.find(product.id)
        assert found is not None
        assert found.id == product.id

def test_update():
    with app.app_context():
        product = ProductFactory()
        product.create()

        product.name = "Updated"
        product.update()

        updated = Product.find(product.id)
        assert updated.name == "Updated"

def test_delete():
    with app.app_context():
        product = ProductFactory()
        product.create()

        product.delete()
        result = Product.find(product.id)

        assert result is None

def test_list_all():
    with app.app_context():
        # buat & simpan ke DB (WAJIB pakai create())
        for _ in range(3):
            product = ProductFactory()
            product.create()

        products = Product.all()
        assert len(products) == 3
        
def test_find_by_name():
    with app.app_context():
        ProductFactory(name="Laptop").create()
        results = Product.find_by_name("Laptop")

        assert len(results) > 0

def test_find_by_category():
    with app.app_context():
        ProductFactory(category="Food").create()
        results = Product.find_by_category("Food")

        assert len(results) > 0

def test_find_by_availability():
    with app.app_context():
        ProductFactory(available=True).create()
        results = Product.find_by_availability(True)

        assert len(results) > 0