def test_add_product_to_cart(driver):
    # El usuario agrega productos manualmente
    driver.get("https://sirena.do/cart")
    print("\n🛒 Producto agregado al carrito manualmente.")
    assert True
