import pytest
from django.urls import reverse

from recados.models import Recado


@pytest.mark.django_db
def test_crear_recado_y_cargar_muro(client):
    url = reverse("muro")
    response = client.post(url, {"autor": "Luna", "texto": "Recado de prueba"})
    assert response.status_code == 302
    assert Recado.objects.filter(autor="Luna", texto="Recado de prueba").exists()

    pagina = client.get(url)
    assert pagina.status_code == 200
    assert "Recado de prueba" in pagina.content.decode()