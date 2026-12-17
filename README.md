# 📊 Automação de Horas Mensais

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-527866?style=for-the-badge)
![openpyxl](https://img.shields.io/badge/openpyxl-527866?style=for-the-badge)

## 📋 Sobre o projeto

A **Automação de Horas Mensais** gera gráficos de horas trabalhadas para comparar os resultados de cada mês a partir de uma planilha Excel.

### Como funciona na prática

1. Organize um mês por aba, com nome do funcionário, horas e percentual. O script padroniza os percentuais e ordena os funcionários pelas horas registradas.
2. Cada gráfico mostra os valores, as faixas de desempenho por cor e uma linha de referência de 240 horas. Os gráficos são salvos em PNG.

### Como o projeto é construído

O pandas lê e organiza a planilha e o Matplotlib gera as imagens. Todo o fluxo é executado pelo terminal.

## ✨ Funcionalidades

- Lê várias abas de uma única planilha e gera um gráfico por mês.
- Ordena os funcionários pelo total de horas e exporta os gráficos em PNG.
- Aplica cores por faixa de desempenho e exibe uma linha de referência de 240 horas.
- Pode ser chamado por um agendador de tarefas.

## Estrutura da planilha

Cada aba representa um mês e precisa conter estas colunas.

| Funcionário | Horas | Percentual |
| --- | ---: | ---: |
| João Silva | 180 | 75% |
| Maria Lima | 220 | 92% |

O script aceita formatos como `75`, `75%` e `75,5%` e normaliza os valores para aplicar as faixas.

| Percentual | Cor |
| --- | --- |
| Abaixo de 70% | Vermelho |
| De 70% até abaixo de 90% | Amarelo |
| A partir de 90% | Verde |

## 📦 Requisitos

- Python 3.8 ou superior, observada a compatibilidade com as dependências instaladas.
- Windows, Linux ou macOS.

## 🚀 Como executar

Na raiz do repositório, crie o ambiente virtual com `python -m venv venv`. Ative com `venv\Scripts\activate` no Windows ou `source venv/bin/activate` no Bash.

```bash
python -m pip install -r requirements.txt
```

Coloque `Horas_mensais_funcionários.xlsx` na raiz e execute o script.

```bash
python app.py
```

Os arquivos PNG são gravados em `graficos/`. Para alterar os nomes de entrada e saída, ajuste `PLANILHA` e `PASTA_SAIDA` em `app.py`.

## 🗂️ Estrutura do projeto

```text
automacao-horas-mensais/
├── app.py                           # Lê as abas mensais e gera gráficos de horas e desempenho
├── Horas_mensais_funcionários.xlsx  # Planilha de entrada com funcionários, horas e percentuais por mês
├── graficos/                        # Pasta de saída dos relatórios em PNG
│   └── grafico_dezembro.png         # Exemplo versionado de gráfico mensal
├── requirements.txt                 # Dependências de leitura e visualização dos dados
└── README.md                        # Documentação do projeto
```

## 🛠️ Tecnologias

- pandas para leitura e transformação dos dados.
- Matplotlib para geração dos gráficos.
- openpyxl para leitura de arquivos Excel.

## Solução de problemas

- **Planilha ausente.** Confira o nome do arquivo e o diretório de execução.
- **Erro ao gerar o gráfico.** Confira os nomes das colunas e verifique se existem células vazias onde deveria haver valores.

## 🔮 Próximos passos

- Exportar relatórios em PDF.
- Consolidar um ranking anual e destacar os três primeiros funcionários.
- Enviar relatórios por e-mail ou WhatsApp.
- Ampliar as validações da planilha.

## 📄 Licença

O projeto é de uso livre para fins educacionais e profissionais.

## 👨‍💻 Desenvolvedor

**Cleverson dos Passos**

[![GitHub](https://img.shields.io/badge/GitHub-Cleverson10C-24292F?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Cleverson10C)
[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-www.cleversondev.com.br-0F766E?style=for-the-badge)](https://www.cleversondev.com.br/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Cleverson%20dos%20Passos-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/cleverson-dos-passos/)
