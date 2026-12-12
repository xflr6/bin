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
    from time import strftime as _strftime

    def strftime(format, t=TEST_NOW):
        return _strftime(format, t)

    yield mocker.patch('time.strftime', autospec=True, side_effect=strftime)


@pytest.fixture
def proc(mocker, name='subprocess.Popen()'):
    result = mocker.NonCallableMock(subprocess.Popen, name=name,
                                    args=['nonarg'], pid=-1, returncode=0,
                                    stdin=mocker.NonCallableMock(),
                                    stdout=mocker.NonCallableMock(),
                                    stderr=mocker.NonCallableMock(),
                                    encoding=None, errors=None)
    # enable support for the context manager protocol
    result.attach_mock(mocker.Mock(return_value=result), '__enter__')
    result.attach_mock(mocker.Mock(), '__exit__')

    result.communicate.return_value = ('', '')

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
    result = mocker.create_autospec(http.client.HTTPResponse, instance=True,
                                    name=name,
                                    headers=http.client.HTTPMessage())
    buf = io.BytesIO()
    result.configure_mock(**{'__enter__.return_value': result,
                             'read.side_effect': buf.read,
                             'write.side_effect': buf.write,
                             'flush.side_effect': buf.flush,
                             'seek.side_effect': buf.seek})
    return result
