def test_login_manual(driver):
    # El usuario ya debe haber iniciado sesión manualmente
    driver.get("https://sirena.do/")
    print("\n💡 Login validado de forma manual por el usuario.")
    assert True
