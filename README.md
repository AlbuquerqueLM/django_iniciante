# djangojunior

Projeto construído a partir do tutorial oficial do Django Writing your first Django app, adaptado para cumprir um conjunto de tasks específicas e para demonstrar como organizo um ambiente mínimo de desenvolvimento, dados de exemplo e endpoints funcionais.

## Apresentação do projeto

Este repositório contém um projeto Django com a app `polls`, incluindo os modelos `Question` e `Choice`, o admin habilitado e endpoints públicos mínimos para listar perguntas, detalhar, votar e ver resultados. Eu mantive o foco na simplicidade e transparência do funcionamento, priorizando clareza de execução local e reprodutibilidade.

- **App**: `polls`
- **Projeto**: `mysite`
- **Banco**: SQLite local em `db.sqlite3` (ignorado por versionamento)
- **Admin**: ativo em `http://127.0.0.1:8000/admin/`

## Como o sistema funciona

- **Modelos** (`polls/models.py`):
  - `Question` e `Choice` seguem o tutorial. Eu implementei os métodos `Question.total_votes()` e `Question.has_votes()` usando `aggregate(Sum('votes'))`, privilegiando legibilidade.
- **Admin** (`polls/admin.py`):
  - Registro de `Question` e `Choice` com `list_display` incluindo `total_votes` e `has_votes` para facilitar a verificação direta.
- **URLs**:
  - `mysite/urls.py` inclui `path('polls/', include('polls.urls'))` e `path('admin/', admin.site.urls)`.
  - `polls/urls.py` expõe `index`, `detail`, `results` e `vote`.
- **Views** (`polls/views.py`):
  - Optei por respostas em texto puro para uma validação rápida sem necessidade de templates.
  - `index/`: lista últimas perguntas com `total_votes` e `has_votes`.
  - `detail/<id>/`: mostra a pergunta e alternativas com IDs.
  - `results/<id>/`: exibe resultados ordenados por votos.
  - `vote/<id>/` [POST `choice=<choice_id>`]: incrementa voto na alternativa.
- **Scripts de seed**:
  - `seed_superuser_standalone.py`: cria/atualiza o superuser `admin` com email `9399crimson@tiffincrane.com` e senha `admin`.
  - `seed_questions.py`: insere quatro perguntas e alternativas do enunciado de forma idempotente.
- **Teste rápido**:
  - `test_methods.py`: imprime `question_text`, `total_votes()` e `has_votes()` da primeira `Question` para uma verificação objetiva.

## Executando localmente com start.bat

Eu escrevi um `start.bat` para padronizar a experiência local no Windows sem depender de ativação manual do ambiente virtual. Ele conduz todo o fluxo:

1. Cria e utiliza o ambiente virtual `.venv/`.
2. Atualiza `pip` e instala `Django` se necessário.
3. Executa `makemigrations` e `migrate`.
4. Cria/atualiza o superuser `admin`.
5. Executa o seed das perguntas e alternativas.
6. Roda `test_methods.py` para verificar os métodos `total_votes()` e `has_votes()`.
7. Sobe o servidor de desenvolvimento.

Para utilizar:

```bat
.\start.bat
```

O script exibirá mensagens de progresso e, ao final, o servidor ficará disponível em `http://127.0.0.1:8000/` e o admin em `http://127.0.0.1:8000/admin/`.

Caso a porta 8000 esteja ocupada, altere o final do `start.bat` para, por exemplo:

```bat
%VENV_PY% manage.py runserver 0.0.0.0:8001
```

## Outras formas de subir o projeto

Embora o `start.bat` seja o caminho feliz e rápido no Windows, eu deixo aqui o passo a passo manual para alternativas ou ambientes diferentes.

### Via PowerShell/CMD com venv manual

```bat
py -m venv .venv
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install django

.venv\Scripts\python manage.py makemigrations
.venv\Scripts\python manage.py migrate

.venv\Scripts\python seed_superuser_standalone.py
.venv\Scripts\python seed_questions.py

.venv\Scripts\python test_methods.py
.venv\Scripts\python manage.py runserver
```

### Via Linux/Mac

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
yes | pip install django

python manage.py makemigrations
python manage.py migrate

python seed_superuser_standalone.py
python seed_questions.py

python test_methods.py
python manage.py runserver
```

### Observações técnicas

- O seed é idempotente, usando `get_or_create` para evitar dados duplicados.
- O `db.sqlite3` e `.venv/` estão listados em `.gitignore` para manter o repositório limpo.
- As views foram mantidas em texto para reduzir complexidade. Se eu optasse por templates, bastaria criar diretórios `templates/` e mapear contextos nas views.

## URLs úteis

- Admin: `http://127.0.0.1:8000/admin/`
- Listagem de perguntas: `http://127.0.0.1:8000/polls/`
- Detalhe: `http://127.0.0.1:8000/polls/<question_id>/`
- Resultados: `http://127.0.0.1:8000/polls/<question_id>/results/`
- Votar [POST]: `http://127.0.0.1:8000/polls/<question_id>/vote/` com `choice=<choice_id>`

## Estrutura relevante

```
mysite/
  settings.py
  urls.py
polls/
  admin.py
  models.py
  urls.py
  views.py
seed_superuser_standalone.py
seed_questions.py
test_methods.py
start.bat
manage.py
```

## Mensagem final

Este projeto apenas foi gerado em resposta à proposta designada pela RHF São Caetano e eu, Albuquerque, agradeço a oportunidade de demonstrar minhas capacidades e vontade de integrar em um ambiente profissional que permita meu crescimento.
