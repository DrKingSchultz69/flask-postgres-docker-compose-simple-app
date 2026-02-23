import os


def _read_secret(path: str) -> str:
    """Return the contents of a secret file or the first file in a secret directory.

    Docker Compose can mount secrets as a single file or as a directory
    containing the file, depending on the platform/engine.  Handle both
    gracefully by reading the file directly or descending into the
    directory and returning the contents of the first entry.
    """
    if os.path.isdir(path):
        entries = os.listdir(path)
        if not entries:
            return ""
        path = os.path.join(path, entries[0])
    with open(path) as f:
        return f.read().strip()


_db_user = _read_secret(os.environ['POSTGRES_USER_FILE'])
_db_pass = _read_secret(os.environ['POSTGRES_PASSWORD_FILE'])


class BaseConfig(object):
    DEBUG = os.environ['DEBUG']
    DB_NAME = os.environ['POSTGRES_DB']
    DB_USER = _db_user
    DB_PASS = _db_pass
    DB_PORT = os.environ['DATABASE_PORT']
    SQLALCHEMY_DATABASE_URI = f'postgresql://{DB_USER}:{DB_PASS}@postgres:{DB_PORT}/{DB_NAME}'


pass
