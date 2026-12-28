"""Fixtures compartilhadas com o app processos."""

import pytest
from processos.tests.conftest import *  # noqa: F403
from rest_framework.test import APIClient


@pytest.fixture
def authenticated_client(usuario_admin):
    """Fixture para cliente API admin nos endpoints de envio de e-mail."""
    client = APIClient()
    client.force_authenticate(user=usuario_admin)
    return client
