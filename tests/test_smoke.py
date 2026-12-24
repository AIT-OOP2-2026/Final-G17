import sys


def test_CI環境が想定のPythonバージョンで動いていることを確認():
    assert sys.version_info >= (3, 14)
