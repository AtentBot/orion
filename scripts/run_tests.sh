#!/bin/bash
# Roda testes com cobertura
set -e
echo "🧪 Rodando testes ORION..."
pytest tests/ -v --cov=src/orion --cov-report=term-missing --cov-report=html
echo "✅ Testes concluídos. Relatório HTML em htmlcov/"
