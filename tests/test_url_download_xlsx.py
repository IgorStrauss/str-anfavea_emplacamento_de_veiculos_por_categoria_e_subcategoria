import datetime
from http import HTTPStatus

import requests

URL_OK = f"https://anfavea.com.br/docs/siteautoveiculos{datetime.datetime.now().year}.xlsx"
URL_NOT_FOUND = f"https://anfavea.com.br/docs/siteautoveiculos{datetime.datetime.now().year + 1}.xlsx"


# Teste simples para validar a URL correta com base no ano atual e inclusão do cabeçalho User-Agent
def test_anfavea_endpoint_returns_200():
    response = requests.get(
        URL_OK,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (X11; Linux x86_64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0 Safari/537.36"
            )
        },
        timeout=30,
    )

    assert response.status_code == HTTPStatus.OK


def test_anfavea_endpoint_returns_404():
    response = requests.get(
        URL_NOT_FOUND,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (X11; Linux x86_64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0 Safari/537.36"
            )
        },
        timeout=30,
    )

    assert response.status_code == HTTPStatus.NOT_FOUND


def test_anfavea_endpoint_without_user_agent_returns_406():
    response = requests.get(URL_OK)

    assert response.status_code == HTTPStatus.NOT_ACCEPTABLE
