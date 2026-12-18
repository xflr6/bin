import importlib
import json

git_pull_gists = importlib.import_module('git-pull-gists')


def test_main(tmp_path, mocker, mock_run, http_response):
    present = tmp_path / 'present.git'
    present.mkdir()
    present_url = f'git@example.com:spam/{present.name}'

    absent = tmp_path / 'absent.git'
    assert not absent.exists()
    absent_url = f'git@example.com:spam/{absent.name}'

    gists = [{'id': 'present', 'git_push_url': present_url},
             {'id': 'absent', 'git_push_url': absent_url}]

    http_response.headers.add_header('Content-Type', 'application/json',
                                     charset='utf-8')
    http_response.write(json.dumps(gists).encode('utf-8'))
    http_response.seek(0)
    http_response.reset_mock()
    http_response.headers.add_header('Link', '')

    urlopen = mocker.patch('urllib.request.urlopen', autospec=True,
                           return_value=http_response)

    assert git_pull_gists.main([str(tmp_path), 'spam']) is None

    urlopen.assert_called_once_with('https://api.github.com/users/spam/gists')

    http_response.assert_has_calls([mocker.call.__enter__(),
                                    mocker.call.read(),
                                    mocker.call.__exit__(None, None, None)])

    clone = mocker.call(['git', 'clone', '--mirror', absent_url], check=True,
                        cwd=tmp_path)
    update = mocker.call(['git', 'remote', 'update'], check=True,
                         cwd=present)
    assert mock_run.call_args_list == [update, clone]
    assert not mock_run.return_value.mock_calls
