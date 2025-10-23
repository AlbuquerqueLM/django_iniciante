@echo off
setlocal

REM Aqui, conforme pedido, deixei tudo mastigado num .bat pra você rodar e ver tudo funcionando
REM Nessa linha abaixo, troco pro diretório do script pra garantir que os caminhos relativos funcionem certinho
cd /d "%~dp0"

REM Descobrir o Python disponível (prefiro o launcher 'py' no Windows)
where py >nul 2>nul
if %errorlevel% neq 0 (
  echo 'py' nao encontrado. Tentando 'python'...
  where python >nul 2>nul
  if %errorlevel% neq 0 (
    echo Python nao encontrado. Instale Python 3 e tente novamente.
    pause
    exit /b 1
  ) else (
    set "PYTHON=python"
  )
) else (
  set "PYTHON=py"
)

REM Criar venv se nao existir
if not exist ".venv\Scripts\python.exe" (
  echo Criando ambiente virtual .venv...
  %PYTHON% -m venv .venv
)

set "VENV_PY=.venv\Scripts\python"
set "PIP=.venv\Scripts\pip"

REM Aqui eu optei por atualizar o pip, pra evitar mensagens chatas de versão
%VENV_PY% -m pip install --upgrade pip

REM Checar se Django esta instalado; se nao, instalar
%VENV_PY% -c "import django" >nul 2>nul
if %errorlevel% neq 0 (
  echo Django nao encontrado no venv. Instalando...
  %PIP% install django
)

echo.
echo ===== Aplicando migracoes =====
%VENV_PY% manage.py makemigrations
%VENV_PY% manage.py migrate

echo.
echo ===== Criando/atualizando superuser (admin) =====
REM Aqui eu preferi usar o script standalone pra evitar problema de aspas no PowerShell
%VENV_PY% seed_superuser_standalone.py

echo.
echo ===== Inserindo perguntas e alternativas =====
%VENV_PY% seed_questions.py

echo.
echo ===== Testando total_votes() e has_votes() =====
REM Nessa parte, eu printei os valores so pra voce bater o olho rapido
%VENV_PY% test_methods.py

echo.
echo ===== Iniciando servidor de desenvolvimento =====
echo Acesse: http://127.0.0.1:8000/admin/  (usuario: admin  senha: admin)
echo Pressione Ctrl+C para encerrar o servidor quando quiser.
%VENV_PY% manage.py runserver

endlocal
