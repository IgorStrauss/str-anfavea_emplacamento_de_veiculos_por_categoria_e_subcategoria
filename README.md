### Projeto de estudos 12/2025.2

[LinkedIn: Igor S. S. L. Marques](https://www.linkedin.com/in/igor-s-s-l-marques-a336bb181)

Este projeto está estruturado com a seguinte finalidade:

- Realizar requisição de arquivo xlsx no site da ANFAVEA referente aos registros de veículos produzidos/emplacados no ano de 2025

- Com uso da biblioteca **Pandas** realizar análise exploratória, para entender a estrutura e conteúdo do arquivo.

- Com uso do PySpark, e Pandas, realizar tratamentos e performar novos dataframes, para servirem de consumo para a camada de análise com Power BI neste projeto, com formato **Parquet**

- Com uso do Power BI Desktop, consumir os dados disponibilizados no passo anterior, e entregar painéis analiticos que contribuam para entendimento dos dados disponibilizados.

#### Como ter acesso aos dados ?

Este projeto foi construido inicialmente em 12/2025, e neste momento, o arquivo gerado refere-se ao ano 2025, caso seja realizado download dos arquivos no ano seguinte, teremos registros até o mês anterior do corrente ano.

Após criar o ambiente virtual, e realizar a importação das bibliotecas necessárias, de acordo com o arquivo **requirements.txt** ou **poetry install**, então podera executar o primeiro arquivo ```src/download_xlsx_1.py``` onde será salvo localmente um arquivo xlsx no diretorio ```./dados```.

Os arquivos ```.Parquet``` são gerados para fins de entendimento da estrutura  retornada, e a menos que sejam utilizados em uma estrutura de armazenamento, não haverá necessidade ter eles neste momento, mas eles podem ser gerados com a execução do **notebook** ```src/dfs_parquet_com_spark_3.ipynb```

O arquivo ```src/analise_exploratoria_pandas_2.ipynb``` se refere a uma exploração inicial sobre as guias e estrutura do arquivo original xlsx.

#### Power BI

O diretório ```PBI``` contém o arquivo ```pbi_anfavea_2025_v_0.1.0.pbip``` onde neste momento está com os arquivos ```.Parquet``` incluidos para uso, sendo necessário somente sua execução em ambiente **Windows**

#### Linters e Executor de tarefas

A fim de manter uma melhor qualidade na estrutura do projeto e facilitar a chamada de comandos especificos, que atendam em ambientes **Linux, Mac** e **Windows**, temos os comandos:

- taski lint
    - Executa verificação na estrutura de código com ruff
- task isort
    - Executa ordenação e organização de código com isort
- task format
    - Executa formatação com base no ruff
- task test
    - Executa chamada ao Pytest
