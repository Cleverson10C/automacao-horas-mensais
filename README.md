📊 Automação de Horas Mensais

Sistema automatizado para gerar relatórios mensais de horas trabalhadas, com análise visual de desempenho, a partir de uma planilha Excel — sem necessidade de interface gráfica.

🚀 Funcionalidades

✅ Leitura automática de planilha Excel (base de dados)

✅ Suporte a múltiplos meses (abas da planilha)

✅ Geração automática de gráficos por mês

✅ Classificação visual por desempenho:

🔴 Abaixo de 70%

🟡 Entre 70% e 89%

🟢 90% ou mais

✅ Ordenação do ranking do maior para o menor número de horas

✅ Exportação automática dos gráficos em PNG

✅ Código pronto para automação (cron, agendador de tarefas, CI/CD)

📋 Estrutura da Planilha

Cada aba da planilha representa um mês e deve conter as colunas:

Funcionário	Horas	Percentual
João Silva	180	75%
Maria Lima	220	92%

✔ O campo Percentual pode estar como 75, 75% ou 75,5%
✔ O sistema normaliza automaticamente os valores

📦 Pré-requisitos

Python 3.8 ou superior

Sistema operacional: Windows, Linux ou macOS

🔧 Instalação

1️⃣ Clone o repositório ou baixe os arquivos

2️⃣ Crie o ambiente virtual:

python -m venv venv


3️⃣ Ative o ambiente virtual:

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate


4️⃣ Instale as dependências:

pip install -r requirements.txt

📁 Arquivos do Projeto
automacao_horas_mensais/
│
├── app.py                               # Script principal
├── requirements.txt                    # Dependências do projeto
├── README.md                            # Documentação
├── Horas_mensais_funcionários.xlsx     # Base de dados
└── graficos/
    ├── grafico_janeiro.png
    ├── grafico_fevereiro.png
    └── ...

💻 Como Usar

1️⃣ Coloque a planilha Horas_mensais_funcionários.xlsx no diretório do projeto

2️⃣ Execute o script:

python app.py


3️⃣ O sistema irá:

Ler todas as abas da planilha

Gerar um gráfico por mês

Salvar os arquivos na pasta graficos/

📊 Padrão Visual dos Gráficos

Gráfico horizontal

Ranking do maior para o menor número de horas

Linha de referência em 240h

Cores automáticas por desempenho:

🟢 ≥ 90%

🟡 70% – 89%

🔴 < 70%

⚙️ Configurações Importantes

Nome da planilha:

PLANILHA = "Horas_mensais_funcionários.xlsx"


Pasta de saída dos gráficos:

PASTA_SAIDA = "graficos"

🛠️ Tecnologias Utilizadas

Python 3

Pandas — leitura e manipulação de dados

Matplotlib — geração de gráficos

OpenPyXL — leitura de arquivos Excel

🧪 Solução de Problemas
Erro: Planilha não encontrada

Verifique o nome do arquivo

Confirme se está no mesmo diretório do script

Erro ao gerar gráfico

Verifique se as colunas estão corretas

Confirme se não há células vazias inválidas

📌 Próximas Evoluções (Roadmap)

📄 Exportação automática em PDF

📊 Ranking anual consolidado

🏆 Destaque para Top 3 funcionários

📬 Envio automático por e-mail ou WhatsApp

🧠 Validação inteligente da planilha

📝 Licença

Este projeto é de uso livre para fins educacionais e profissionais.

👤 Autor

Projeto desenvolvido para automação e análise de horas trabalhadas com foco em clareza visual e produtividade.

Versão: 2.0.0
Última atualização: Janeiro 2026