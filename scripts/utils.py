import yaml
import subprocess
import shlex
import logging


def load_yaml(path):
    with open(path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def run_process(cmd, stdout=None, stderr=None):
    parts = shlex.split(cmd)
    proc = subprocess.Popen(parts, stdout=stdout, stderr=stderr)
    return proc


def setup_logging(path=None, level=logging.INFO):
    fmt = '%(asctime)s %(levelname)s %(message)s'
    if path:
        logging.basicConfig(level=level, filename=path, format=fmt)
    else:
        logging.basicConfig(level=level, format=fmt)
