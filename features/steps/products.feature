Feature: Product Management

Scenario: Read Product
  Given a product exists
  When I retrieve the product
  Then I should see the product

Scenario: Update Product
  Given a product exists
  When I update the product
  Then it should be updated

Scenario: Delete Product
  Given a product exists
  When I delete the product
  Then it should be deleted

Scenario: List Products
  Given multiple products exist
  When I list products
  Then I should see all products