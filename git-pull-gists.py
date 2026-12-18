#!/usr/bin/env python3

"""Git clone --mirror or git remote update all public Gists of GitHub user(s)."""

__title__ = 'git-pull-gists.py'
__version__ = '0.1.dev0'
__author__ = 'Sebastian Bank <sebastian.bank@uni-leipzig.de>'
__license__ = 'MIT, see LICENSE.txt'
__copyright__ = 'Copyright (c) 2020 Sebastian Bank'

import argparse
from collections.abc import Iterator, Mapping, Sequence
import functools
import json
import pathlib
import re
import shutil
import subprocess
import sys
from typing import TypeAlias, Union
import urllib.parse
import urllib.request
import warnings

GISTS = 'https://api.github.com/users/{username}/gists'

LINK_PATTERN = re.compile(r'<(?P<url>[^>\s]+)>; rel="(?P<rel>\w+)"',
                          flags=re.ASCII)


def parse_args(args: Sequence[str] | None, /) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)

    def directory(s: str, /) -> pathlib.Path:
        try:
            result = pathlib.Path(s)
        except ValueError:
            result = None
        if result is None or not result.is_dir():
            raise argparse.ArgumentTypeError(f'not a present directory: {s}')
        return result

    parser.add_argument('dest_dir', type=directory,
                        help='output directory for writing/updating bare Git clones')

    parser.add_argument('gh_username', nargs='+',
                        help='name of the GitHub user account')

    parser.add_argument('--skip', nargs='+', metavar='ID',
                        help='Gist id(s) to exclude from clone/update')

    parser.add_argument('--reset', action='store_true',
                        help='delete present Git clones first')

    parser.add_argument('--detail', dest='quiet', action='store_false',
                        help='show detailed info for each clone/update')

    parser.add_argument('--version', action='version', version=__version__)
    return parser.parse_args(args)


def git_pull_gists(dest_dir: pathlib.Path, gh_username: str, *,
                   skip: Sequence[str] | None,
                   reset: bool) -> str | None:
    print(f'pull all public gist repos of {gh_username}'
          f' into: {dest_dir}/')

    skip = set(skip if skip is not None else [])
    gists = [g for g in itergists(username=gh_username) if g['id'] not in skip]
    print(f'pull {len(gists)} repo(s) into: {dest_dir}/')

    n_reset = n_cloned = n_updated = n_failed = 0
    for g in gists:
        print()
        url = g['git_push_url']
        log(f'source: {url}')

        url_path = pathlib.Path(urllib.parse.urlsplit(url).path)
        g_dir = dest_dir / url_path.name
        log(f'destination: {g_dir}/', end='')

        if reset and g_dir.exists():
            if not g_dir.is_dir():  # pragma: no cover
                raise RuntimeError(f'{g_dir} is not a directory')
            if prompt_for_deletion(g_dir):
                log(f'shutil.rmtree({g_dir})')
                shutil.rmtree(g_dir)
                n_reset += 1
                assert not g_dir.exists()
            else:
                log(f'kept: {g_dir}/ (inode={g_dir.stat().st_ino})')

        if (clone := not g_dir.exists()):
            log()
            cmd = ['git', 'clone', '--mirror', url]
            cwd = dest_dir
        else:
            log(f' (inode={g_dir.stat().st_ino})')
            cmd = ['git', 'remote', 'update']
            cwd = g_dir

        print(f'subprocess.run({cmd}, cwd={cwd.as_posix()!r})')
        log(f'{"[ start git ]":-^80}')
        try:
            proc = subprocess.run(cmd, check=True, cwd=cwd)
        except subprocess.CalledProcessError as e:  # pragma: no cover
            n_failed += 1
            log(f'{"[ end git ]":-^80}')
            warnings.warn(str(e))
            if not prompt_for_continuation():
                return 'exiting'
        else:
            if clone:
                n_cloned += 1
            else:
                n_updated += 1
            log(f'{"[ end git ]":-^80}')
            log(f'returncode: {proc.returncode}')

    print('\ndone'
          f'(reset={n_reset},'
          f' cloned={n_cloned},'
          f' updated={n_updated},'
          f' failed={n_failed}).')
    return None


log = functools.partial(print, file=sys.stderr, sep='\n')


JSONValue: TypeAlias = Union['JSONMapping', 'JSONSequence', 'JSONScalar']
JSONMapping: TypeAlias = Mapping[str, JSONValue]
JSONSequence: TypeAlias = Sequence[JSONValue]
JSONScalar: TypeAlias = str | int | float | bool | None


def itergists(*, username: str) -> Iterator[JSONMapping]:
    links = {'next': GISTS.format(username=username)}
    while (url := links.get('next')) is not None:
        log(f'urllib.request.urlopen({url})')
        with urllib.request.urlopen(url) as u:
            assert u.headers.get_content_type() == 'application/json'
            assert u.headers.get_content_charset() == 'utf-8'
            gists = json.load(u)
        yield from gists
        link_headers = v.split(', ') if (v := u.headers['Link']) else []
        links = {ma['rel']: ma['url'] for ma in map(LINK_PATTERN.fullmatch,
                                                    link_headers)}


def prompt_for_deletion(path: pathlib.Path, /) -> bool:  # pragma: no cover
    line: str | None = None
    while line is None or (line and line not in ('y', 'yes')):
        line = input(f'delete {path}/? [y(es)=delete/ENTER=keep]: ')
    return line in ('y', 'yes')


def prompt_for_continuation() -> bool:  # pragma: no cover
    prompt = 'to continue, press enter [ENTER=continue]: '
    while (line := input(prompt)) and line.strip().lower() not in ('q', 'quit'):
        print('  (enter q(uit) or use CTRL-C to exit)')
    return not line


def main(args: Sequence[str] | None = None) -> str | None:
    args = parse_args(args)
    if args.quiet:
        global log
        log = lambda *args, **kwargs: None
    pull_gists = functools.partial(git_pull_gists, args.dest_dir,
                                   skip=args.skip,
                                   reset=args.reset)
    for gh_username in args.gh_username:
        if (error_message := pull_gists(gh_username)) is not None:
            return error_message
    return None


if __name__ == '__main__':  # pragma: no cover
    sys.exit(main())
