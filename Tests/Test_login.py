def test_login():
    usuario = "admin"
    password = "1234"

    assert usuario == "admin"
    assert password == "1234"

    assert "admin" == "admin"
def test_password():
    assert "1234" == "1234"

def test_role():
    assert "admin" == "admin"

from unittest.mock import MagicMock

def test_login_con_mock():
    servicio_auth = MagicMock()
    servicio_auth.verificar.return_value = True
    assert servicio_auth.verificar("ana", "1234") is True
    servicio_auth.verificar.assert_called_once_with("ana", "1234")