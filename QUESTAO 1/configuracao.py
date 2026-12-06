import configparser
import os

# pasta onde este arquivo esta, para funcionar de qualquer diretorio de trabalho
PASTA = os.path.dirname(os.path.abspath(__file__))
CAMINHO_CONFIG = os.path.join(PASTA, "config.ini")

_cache = None


def carregar():
    """Le o config.ini uma unica vez e devolve os caminhos dos arquivos."""
    global _cache

    if _cache is None:
        cfg = configparser.ConfigParser()

        if not cfg.read(CAMINHO_CONFIG, encoding="utf-8"):
            raise SystemExit(f"arquivo de configuracao nao encontrado: {CAMINHO_CONFIG}")

        def caminho(chave):
            valor = cfg.get("arquivos", chave)
            # caminho relativo conta a partir da pasta do projeto, nao do cwd
            return valor if os.path.isabs(valor) else os.path.join(PASTA, valor)

        bruto = cfg.get("bloom", "quantidade_esperada", fallback="auto").strip().lower()
        if bruto in ("auto", ""):
            quantidade = None               # None = contar o historico
        else:
            quantidade = int(bruto)
            if quantidade <= 0:
                raise ValueError("quantidade_esperada deve ser maior que zero.")

        modo = cfg.get("execucao", "modo", fallback="lote").strip().lower()
        if modo not in ("lote", "individual"):
            raise ValueError("modo deve ser 'lote' ou 'individual'.")


        _cache = {
            "quantidade_esperada": quantidade,
            "modo": modo,
            "historico": caminho("historico"),
            "consultas": caminho("consultas"),
            "banco": caminho("banco"),
        }

    return _cache