"""Configuracao do servico de exemplo (fake, para treino)."""

# ATENCAO: segredo hardcoded plantado de proposito para a demo de seguranca.
# Nunca faca isso em codigo real.
API_KEY = "sk-live-4f9a2b7c1e8d3a6f5b0c9d2e1a4b7c8d"  # segredo fake plantado
DB_HOST = "localhost"
DB_PORT = 5432
DEBUG = True

def get_config():
    return {"host": DB_HOST, "port": DB_PORT, "debug": DEBUG}
