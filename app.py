import hashlib
import hmac
import secrets
import sqlite3
import time


_ITERACOES_PBKDF2 = 600_000
_TAMANHO_SALT = 16
_TAMANHO_HASH = 32
_SALT_DUMMY = bytes(_TAMANHO_SALT)
_HASH_DUMMY = bytes(_TAMANHO_HASH)
_MAX_TENTATIVAS = 5
_JANELA_TENTATIVAS_SEGUNDOS = 15 * 60
_MAX_USUARIO_CARACTERES = 256
_MAX_SENHA_CARACTERES = 1024
_MAX_ORIGEM_CARACTERES = 128


def gerar_credenciais(senha):
    """Gera salt e hash PBKDF2 para armazenar no cadastro do usuário."""
    if (
        not isinstance(senha, str)
        or not senha
        or len(senha) > _MAX_SENHA_CARACTERES
    ):
        raise ValueError("A senha deve ser uma string não vazia de até 1024 caracteres.")

    salt = secrets.token_bytes(_TAMANHO_SALT)
    senha_hash = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        _ITERACOES_PBKDF2,
        dklen=_TAMANHO_HASH,
    )
    return salt, senha_hash


def _chave_limite(escopo, identificador):
    dados = f"{escopo}:{len(identificador)}:{identificador}".encode("utf-8")
    return hashlib.sha256(dados).hexdigest()


def fazer_login(
    usuario,
    senha,
    identificador_origem,
    caminho_banco="banco_de_dados.db",
):
    """Valida credenciais e limita tentativas por usuário e origem.

    identificador_origem deve ser obtido de forma confiável pela aplicação
    (por exemplo, o IP validado pelo proxy confiável), nunca diretamente de
    um cabeçalho que o cliente possa falsificar.
    """
    negado = "Acesso Negado."
    if (
        not isinstance(usuario, str)
        or not usuario
        or len(usuario) > _MAX_USUARIO_CARACTERES
        or "\x00" in usuario
    ):
        return negado
    if (
        not isinstance(senha, str)
        or not senha
        or len(senha) > _MAX_SENHA_CARACTERES
    ):
        return negado
    if (
        not isinstance(identificador_origem, str)
        or not identificador_origem
        or len(identificador_origem) > _MAX_ORIGEM_CARACTERES
        or "\x00" in identificador_origem
    ):
        return negado

    # Limita por origem, sem bloquear globalmente a conta do usuário.
    chave = _chave_limite("origem", identificador_origem)
    agora = time.time()
    conexao = sqlite3.connect(caminho_banco, timeout=5)
    try:
        cursor = conexao.cursor()
        cursor.execute("BEGIN IMMEDIATE")
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS login_attempt_limits ("
            "key TEXT PRIMARY KEY, window_start REAL NOT NULL, "
            "attempts INTEGER NOT NULL)"
        )
        cursor.execute(
            "DELETE FROM login_attempt_limits WHERE window_start <= ?",
            (agora - _JANELA_TENTATIVAS_SEGUNDOS,),
        )
        cursor.execute(
            "SELECT window_start, attempts FROM login_attempt_limits WHERE key = ?",
            (chave,),
        )
        limite = cursor.fetchone()
        if limite is not None and limite[1] >= _MAX_TENTATIVAS:
            conexao.rollback()
            return negado

        if limite is None:
            cursor.execute(
                "INSERT INTO login_attempt_limits (key, window_start, attempts) "
                "VALUES (?, ?, 1)",
                (chave, agora),
            )
        else:
            cursor.execute(
                "UPDATE login_attempt_limits SET attempts = attempts + 1 "
                "WHERE key = ?",
                (chave,),
            )
        conexao.commit()

        cursor.execute(
            "SELECT password_salt, password_hash "
            "FROM usuarios WHERE username = ? LIMIT 1",
            (usuario,),
        )
        registro = cursor.fetchone()
    finally:
        conexao.close()

    registro_valido = False
    salt, hash_armazenado = _SALT_DUMMY, _HASH_DUMMY
    if registro is not None:
        salt_registro, hash_registro = registro
        if (
            isinstance(salt_registro, bytes)
            and len(salt_registro) == _TAMANHO_SALT
            and isinstance(hash_registro, bytes)
            and len(hash_registro) == _TAMANHO_HASH
        ):
            salt, hash_armazenado = salt_registro, hash_registro
            registro_valido = True

    hash_informado = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        _ITERACOES_PBKDF2,
        dklen=_TAMANHO_HASH,
    )
    autenticado = hmac.compare_digest(hash_informado, hash_armazenado)

    if registro_valido and autenticado:
        conexao = sqlite3.connect(caminho_banco, timeout=5)
        try:
            conexao.execute(
                "DELETE FROM login_attempt_limits WHERE key = ?", (chave,)
            )
            conexao.commit()
        finally:
            conexao.close()
        return "Acesso Permitido!"
    return negado
