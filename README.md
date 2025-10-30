# 🏦 Seguradora – Sprint 4 (MySQL + MongoDB, Testes e Padronização)

**Integrantes (FIAP)**  
- **Igor — RM563632**  
- **Bruno — RM552574**  
- **Julia — RM566325**  
- **Edgar — RM565260**

---

## 🎯 Visão Geral

Esta sprint integra o sistema Python com **MySQL** (núcleo relacional) e **MongoDB** (dados semiestruturados e logs), adicionando **testes automatizados** e **padronização de código**.

### ✅ Implementado nesta sprint
- **Persistência Híbrida**
  - **MySQL:** Cliente, Seguro, Apólice, Sinistro, Usuário.
  - **MongoDB:** Logs detalhados de operações (coleção `logs`).
  - **Camada de serviços:** orquestra ações no MySQL e registra auditorias no MongoDB.
- **CLI funcional**: permite executar operações ponta a ponta.
- **Testes automatizados** (`pytest` + `pytest-cov`) com meta de cobertura ≥ 70%.
- **Padronização de código** com `black` (formatação) e `ruff` (lint + imports).

---

## ⚙️ Requisitos do Ambiente

- **Python 3.12+**
- **MySQL** instalado localmente  
  ```sql
  CREATE DATABASE seguradora_sprint4 CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
MongoDB instalado localmente (rodando como serviço)
URI padrão: mongodb://localhost:27017

🔐 Variáveis de Ambiente
Crie o arquivo .env na raiz:

dotenv
Copiar código
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=sua_senha
MYSQL_DB=seguradora_sprint4

MONGO_URI=mongodb://localhost:27017
MONGO_DB=seguradora_sprint4
MONGO_LOGS_COLLECTION=logs

APP_ENV=dev
Para testes automatizados (.env.test):

dotenv
Copiar código
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=sua_senha
MYSQL_DB=seguradora_sprint4_test

MONGO_URI=mongodb://localhost:27017
MONGO_DB=seguradora_sprint4_test
MONGO_LOGS_COLLECTION=logs

APP_ENV=test
💻 Instalação
Crie e ative o ambiente virtual:

bash
Copiar código
python -m venv .venv
. .\.venv\Scripts\Activate.ps1  # Windows
# ou source .venv/bin/activate  # Linux/Mac
Instale as dependências via requirements.txt:

bash
Copiar código
pip install -r requirements.txt
📦 Requirements
Crie um arquivo requirements.txt na raiz do projeto com o conteúdo abaixo:

text
Copiar código
sqlalchemy==2.0.36
pymysql==1.1.1
pymongo==4.10.1
python-dotenv==1.0.1
pytest==8.3.3
pytest-cov==5.1.0
black==24.10.0
ruff==0.6.9
📌 Obs: As versões são estáveis e compatíveis entre si, testadas em Python 3.12.

🚀 Como Executar a Aplicação
A CLI principal está em app/cli/main.py.

🧩 Inicialização
1. Criar as tabelas

bash
Copiar código
python -m app.cli.main init-db
2. Testar conexões

bash
Copiar código
python -m app.cli.main ping
👥 Clientes
bash
Copiar código
python -m app.cli.main add-cliente --nome "João Teste" --documento "98765432100" --email "joao@email.com"
🛡️ Seguros
bash
Copiar código
python -m app.cli.main add-seguro --nome "Auto Premium" --cobertura "Roubo, Colisão, Incêndio" --premio_base 1200
📄 Apólices
bash
Copiar código
python -m app.cli.main emitir-apolice --cliente_id 1 --seguro_id 1 --premio_total 2500 --vigencia_inicio 2025-01-01 --vigencia_fim 2025-12-31

python -m app.cli.main cancelar-apolice --apolice_id 1
⚠️ Sinistros
bash
Copiar código
python -m app.cli.main abrir-sinistro --apolice_id 1 --descricao "Colisão lateral" --valor_estimado 8000
python -m app.cli.main fechar-sinistro --sinistro_id 1
🧾 Como Rodar os Testes
Meta de cobertura
≥ 70%

Rodar todos os testes
bash
Copiar código
pytest
Rodar com cobertura
bash
Copiar código
pytest --cov=app --cov-report=term-missing
Os testes validam:

Regras de negócio (emissão, cancelamento, abertura e fechamento)

Persistência MySQL e MongoDB

Logs de auditoria e fluxos de erro

🧹 Padronização de Código
Usamos Black e Ruff para formatação e linting.

📁 pyproject.toml
toml
Copiar código
[tool.black]
line-length = 100
target-version = ["py312"]

[tool.ruff]
line-length = 100
target-version = "py312"
src = ["app", "tests"]
select = ["E","F","I","B","UP"]
ignore = ["E203","E501"]
exclude = [".venv","__pycache__","build","dist"]

[tool.ruff.lint.isort]
known-first-party = ["app","tests"]
combine-as-imports = true
force-sort-within-sections = true
🧰 Comandos
bash
Copiar código
# Corrigir lint e organizar imports
ruff check . --fix

# Formatar com Black
black app tests
🗂️ Estrutura do Projeto
arduino
Copiar código
.
├─ app/
│  ├─ config/
│  ├─ db/
│  ├─ models/
│  ├─ services/
│  └─ cli/
├─ tests/
├─ .env
├─ .env.test
├─ pytest.ini
├─ pyproject.toml
├─ requirements.txt
└─ README.md
⚠️ Limitações Conhecidas
Cálculos de prêmio simples (sem regras atuariais complexas).

Validações básicas (cancelamento e status).

Sistema de autenticação e anexos não implementados nesta sprint.

🚧 Próximos Passos
Implementar cálculos pró-rata e vigência avançada.

Criar autenticação com perfis de usuário.

Adicionar anexos de sinistro (armazenamento em S3).

Criar relatórios de apólices e sinistros.

📜 Licença
Uso acadêmico – Sprint 4 (FIAP).
© 2025 – Equipe Seguradora.