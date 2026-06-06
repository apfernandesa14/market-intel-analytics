Ecossistema de ferramentas em Python desenvolvidas para automação de processos, análise de dados massivos e extração de inteligência financeira em tempo real através de APIs.
O objetivo deste projeto é demonstrar a substituição de processos manuais lentos em Excel por pipelines rápidas e eficientes.


 - Estrutura do Projeto:

   
**Otimizador de Portfólio Condicional** "1_otimizador_portfolio.py"

Problema: Filtragem manual e morosa de ativos com base em performance líquida pós-taxas.

Solução: Utilização de vectorização com NumPy para aplicar taxas de gestão em bloco e filtragem matricial em Pandas para isolar ativos com rendimento superior a €6.000.


**Processador de Dados** "bigdatacleaner.py"

Problema: Relatórios de vendas massivos (100.000 linhas) gerados por sistemas de e-commerce com erros graves de formatação, espaços ocultos e moedas misturadas, tornando o Excel 365 lento.

Solução: Script automatizado que higieniza strings, limpa caracteres especiais (€, EUR), converte tipos de dados e gera um gráfico analítico de faturação total por produto recorrendo a Matplotlib em menos de 1 segundo.


**Monitor de Wall Street em Tempo Real** "3_ws_api.py"

Problema: Dependência de relatórios estáticos para tomada de decisão em mercados voláteis.

Solução: Conexão direta à API do Yahoo Finance para extrair dados diários de cotações de ativos. O script calcula de forma dinâmica o teto de fecho do ativo e a liquidez média diária.


 - Tecnologias Utilizadas

Python 3:

Pandas (Estruturação e manipulação de DataFrames);

NumPy (Cálculos matemáticos vetorizados);

Matplotlib (Visualização de dados);

Requests / YFinance (Consumo de APIs de mercados financeiros).
