import http.client
import io
import subprocess
import sys
import time

import pytest

TEST_NOW = time.gmtime(0)


@pytest.fixture
def mock_pwd_grp(monkeypatch, mocker):
    pwd = mocker.NonCallableMock(name='pwd')
    pwd.getpwuid.return_value.pw_name = 'nonuser'
    monkeypatch.setitem(sys.modules, 'pwd', pwd)

    grp = mocker.NonCallableMock(name='grp')
    grp.getgrgid.return_value.pw_name = 'nongroup'
    monkeypatch.setitem(sys.modules, 'grp', grp)


@pytest.fixture
def mock_strftime(mocker):
    from time import strftime as real_strftime

    def fake_strftime(format, t=TEST_NOW):
        return real_strftime(format, t)

    yield mocker.patch('time.strftime', autospec=True, side_effect=fake_strftime)


@pytest.fixture
def proc(mocker, name='subprocess.Popen()'):
    result = mocker.create_autospec(subprocess.Popen, instance=True,
                                    name=name, pid=-1,
                                    args=['nonarg'], returncode=0,
                                    stdin=mocker.NonCallableMagicMock(),
                                    stdout=mocker.NonCallableMagicMock(),
                                    stderr=mocker.NonCallableMagicMock(),
                                    encoding=None, errors=None,
                                    **{'communicate.return_value': ('', '')})
    # enable support for the context manager protocol
    result.__enter__.return_value = result
    return result


@pytest.fixture
def completed_proc(mocker, name='subprocess.run()'):
    return mocker.create_autospec(subprocess.CompletedProcess, instance=True,
                                  name=name, returncode=0)


@pytest.fixture
def mock_run(mocker, completed_proc):
    yield mocker.patch('subprocess.run', autospec=True,
                       return_value=completed_proc)


@pytest.fixture
def http_response(mocker, name='urllib.request.urlopen()'):
    buf = io.BytesIO()
    result = mocker.create_autospec(http.client.HTTPResponse, instance=True,
                                    name=name,
                                    headers=http.client.HTTPMessage(),
                                    **{'read.side_effect': buf.read,
                                       'write.side_effect': buf.write,
                                       'flush.side_effect': buf.flush,
                                       'seek.side_effect': buf.seek})
    result.__enter__.return_value = result
    return result
