import functools
import importlib
import os
import subprocess
import sys

import pytest

svn_dump_all = importlib.import_module('svn-dump-all')


@pytest.mark.usefixtures('mock_strftime')
def test_main(tmp_path, mocker, proc):
    repo_dir = tmp_path / 'repo'
    repo_dir.mkdir()

    result = tmp_path / 'repo-1970-01-01-0000.svndump.gz'
    assert not result.exists()

    outfd = None

    def Popen(*args, stdout=None, **kwargs):
        if stdout not in (None, subprocess.PIPE):
            nonlocal outfd
            outfd = stdout
            outfd.write(b'\xde\xad\xbe\xef')
        return proc

    Popen = mocker.patch('subprocess.Popen', autospec=True, side_effect=Popen)

    open_spy = mocker.patch('builtins.open', autospec=True, wraps=open)

    path = '/bin'

    assert svn_dump_all.main([str(tmp_path), str(repo_dir),
                              '--name', '{name}-%Y-%m-%d-%H%M.svndump.gz',
                              '--chmod', '600',
                              '--set-path', path]) is None

    assert result.exists() and result.read_bytes() == b'\xde\xad\xbe\xef'

    assert outfd.name == str(result)

    open_spy.assert_called_once_with(result, mode='xb', opener=mocker.ANY)
    opener = open_spy.call_args.kwargs['opener']
    assert isinstance(opener, functools.partial) and opener.func is os.open
    assert (opener.args, opener.keywords) == ((), {'mode': 0o600})

    env = {'PATH': path}

    dump = mocker.call(['svnadmin', 'dump', '--deltas', '--quiet', repo_dir],
                       stdin=None, stdout=subprocess.PIPE, env=env)

    compress = mocker.call(['gzip'], stdin=proc.stdout, stdout=outfd, env=env)

    assert Popen.call_args_list == [dump, compress]

    proc_args = [proc] if sys.version_info < (3, 15) else []
    proc.assert_has_calls([mocker.call.__enter__(*proc_args),
                           mocker.call.__enter__(*proc_args),
                           mocker.call.communicate(),
                           mocker.call.communicate(),
                           mocker.call.__exit__(*proc_args + [None, None, None]),
                           mocker.call.__exit__(*proc_args + [None, None, None])])


def test_no_auto_compress_raises_with_compress_suffix(tmp_path):
    repo_dir = tmp_path / 'repo'
    repo_dir.mkdir()
    with pytest.raises(ValueError, match=r"with compress suffix='\.gz'"):
        svn_dump_all.main([str(tmp_path), str(repo_dir), '--no-auto-compress'])
