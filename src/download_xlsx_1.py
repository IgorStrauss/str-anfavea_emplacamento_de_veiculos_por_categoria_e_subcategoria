"""
Script para realizar a requisição na URL especificada e salvar o conteúdo retornado como um arquivo XLSX localmente.
"""

import datetime
import logging
from pathlib import Path

import requests

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logger = logging.getLogger(__name__)


ANO_CONSULTA = datetime.datetime.now().year
MES_CONSULTA = datetime.datetime.now().month

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_PATH = BASE_DIR / "dados"
OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

url = f"https://anfavea.com.br/docs/siteautoveiculos{ANO_CONSULTA}.xlsx"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Accept": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
}


def download_xlsx(url: str, output_file: Path) -> bool:
    """Função para baixar e salvar arquivo localmente em ../dados, se houver erro na requisição, exibe mensagem."""
    logger.info(f"Iniciando download do arquivo {url}")
    logger.info("URL: %s", url)

    try:
        response = requests.get(url, headers=HEADERS, timeout=30)
        response.raise_for_status()

    except requests.exceptions.RequestException as e:
        logger.error("Falha na requisição HTTP: %s", e)
        return False

    file_size = len(response.content)
    logger.info("Download concluído (%d bytes)", file_size)

    try:
        with open(output_file, "wb") as file:
            file.write(response.content)
    except IOError as e:
        logger.error("Erro ao salvar o arquivo: %s", e)
        return False
    logger.info("Arquivo salvo em: %s", output_file)

    return True


if __name__ == "__main__":
    download_xlsx(
        url,
        OUTPUT_PATH / f"analise_anfavea_{ANO_CONSULTA}_{MES_CONSULTA}.xlsx",
    )
