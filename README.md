# Consulta de Nomes - API do IBGE

Aplicação web simples feita em Python e Streamlit para praticar o consumo de APIs públicas. O projeto se conecta à API de Nomes do IBGE para consultar a frequência histórica de um nome no Brasil dividida por décadas.

## Tecnologias utilizadas

- Python
- Streamlit
- Requests
- Pandas

## Como rodar o projeto

1. Clone o repositório e acesse a pasta do projeto:
```bash
git clone [https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git](https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git)
cd SEU-REPOSITORIO
```

2. Crie e ative um ambiente virtual:
```bash
python -m venv .venv
```

No Windows (PowerShell):
```powershell
.venv\Scripts\Activate.ps1
```

No Linux/Mac:
```bash
source .venv/bin/activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Execute a aplicação:
```bash
streamlit run web_app_consulta_de_nome_ibge.py
```
