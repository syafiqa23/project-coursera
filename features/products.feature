Feature: Product API

Scenario: List all products
  Given database has products
  When I visit "/products"
  Then I should see status 200

Scenario: Read a product
  Given database has products
  When I visit "/products/1"
  Then I should see status 200

Scenario: Update a product
  Given database has products
  When I send PUT to "/products/1"
  Then I should see status 200

Scenario: Delete a product
  Given database has products
  When I send DELETE to "/products/1"
  Then I should see status 204

Scenario: Search by name
  Given database has products
  When I visit "/products?name=Laptop"
  Then I should see status 200

Scenario: Search by category
  Given database has products
  When I visit "/products?category=Elektronik"
  Then I should see status 200

Scenario: Search by availability
  Given database has products
  When I visit "/products?available=true"
  Then I should see status 200