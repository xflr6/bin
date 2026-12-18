import importlib

import pytest

git_pull_repos = importlib.import_module('git-pull-repos')


def test_parse_args_raises_with_nonexisting_destination_dir():
    dest_dir = 'nonexisting'
    with pytest.raises(SystemExit, match=r'^2$') as e:
        git_pull_repos.parse_args(['--dest_dir', dest_dir])
    (_, loc, _) = e.getrepr().chain[0]
    assert loc.message.endswith(f'not a present directory: {dest_dir}')


@pytest.mark.parametrize('s, expected', [
    ('git@example.com:spam/eggs.git', 'git@example.com:spam/eggs.git'),
    ('github.com:user/spam', 'git@github.com:user/spam.git'),
])
def test_normalize_repo_url(s, expected):
    assert git_pull_repos.normalize_repo_url(s) == expected


def test_main(tmp_path, mocker, mock_run):
    present = tmp_path / 'present.git'
    present.mkdir()
    present_url = f'git@example.com:spam/{present.name}'

    absent = tmp_path / 'absent.git'
    assert not absent.exists()
    absent_url = f'git@example.com:spam/{absent.name}'

    assert git_pull_repos.main([str(tmp_path), present_url, absent_url]) is None

    clone = mocker.call(['git', 'clone', '--mirror', absent_url], check=True,
                        cwd=tmp_path)
    update = mocker.call(['git', 'remote', 'update'], check=True,
                         cwd=present)
    assert mock_run.call_args_list == [clone, update]
    assert not mock_run.return_value.mock_calls
