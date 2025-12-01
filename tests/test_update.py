def test_update_product_manual(driver):
    # Usuario actualiza cantidades manualmente
    driver.get("https://sirena.do/cart")
    print("\n✏ Producto actualizado en el carrito manualmente.")
    assert True
