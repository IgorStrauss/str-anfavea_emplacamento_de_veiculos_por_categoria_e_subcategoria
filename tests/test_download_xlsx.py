import datetime
from pathlib import Path
from unittest.mock import Mock, patch

import requests

from src.download_xlsx_1 import download_xlsx

URL_OK = f"https://anfavea.com.br/docs/siteautoveiculos{datetime.datetime.now().year}.xlsx"
URL_NOT_FOUND = f"https://anfavea.com.br/docs/siteautoveiculos{datetime.datetime.now().year + 1}.xlsx"


def test_download_xlsx_success(tmp_path: Path):
    url = URL_OK
    output_file = tmp_path / "arquivo.xlsx"

    mock_response = Mock()
    mock_response.content = b"fake-xlsx-content"
    mock_response.raise_for_status = Mock()

    with patch.object(requests, "get", return_value=mock_response):
        result = download_xlsx(url, output_file)

    assert result is True
    assert output_file.exists()
    assert output_file.read_bytes() == b"fake-xlsx-content"


def test_download_xlsx_not_found(tmp_path: Path):
    url = URL_NOT_FOUND
    output_file = tmp_path / "arquivo.xlsx"

    mock_response = Mock()
    mock_response.raise_for_status.side_effect = requests.HTTPError(
        "404 Client Error"
    )

    with patch.object(requests, "get", return_value=mock_response):
        result = download_xlsx(url, output_file)

    assert result is False
    assert not output_file.exists()
