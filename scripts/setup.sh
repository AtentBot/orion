#!/bin/bash
# Setup inicial do ORION
set -e
echo "🌌 ORION Setup"
echo "==============="

# Criar .env se não existir
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✅ .env criado a partir de .env.example"
    echo "⚠️  Edite .env com suas credenciais antes de rodar"
fi

# Instalar dependências
pip install -r requirements.txt
echo "✅ Dependências instaladas"

echo ""
echo "🚀 Para iniciar: make run"
echo "🐳 Com Docker:   make docker"
