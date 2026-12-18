# bin

[![Build](https://github.com/xflr6/bin/actions/workflows/build.yaml/badge.svg?branch=master)](https://github.com/xflr6/bin/actions/workflows/build.yaml?query=branch%3Amaster)
[![Coverage](https://codecov.io/gh/xflr6/bin/branch/master/graph/badge.svg)](https://codecov.io/gh/xflr6/bin)

Command-line scripts (mostly \*nix).


## Installation

```shell
$ (cd /usr/local && git clone git@github.com:xflr6/bin.git)
```


## Usage


### download-podcasts.py

```shell
$ download-podcasts.py --help
usage: download-podcasts.py [-h] [--config PATH] [--encoding NAME] [--limit N]
                            [--serial] [--verbose] [--version]
                            [section ...]

Download podcast episodes from subscriptions in config file sections.

positional arguments:
  section          config section name of podcast to download (default: None)

options:
  -h, --help       show this help message and exit
  --config PATH    INI file with one section per podcast subscription, result
                   paths relative to its directory (default: podcasts.ini)
  --encoding NAME  config file encoding (default: utf-8)
  --limit N        number of episodes to download (default: None)
  --serial         don't parallelize downloads (default: False)
  --verbose        log skipping of downloads (default: False)
  --version        show program's version number and exit
```


### fix-dropbox-overlays.py

```shell
$ fix-dropbox-overlays.py --help
usage: fix-dropbox-overlays.py [-h] [--dry-run] [--version]

Fix Dropbox update messing up Toirtoise* overlay handlers in Windows registry.

options:
  -h, --help  show this help message and exit
  --dry-run   show what would be changed (don't write to registry)
  --version   show program's version number and exit
```


### git-pull-gists.py

```shell
$ git-pull-gists.py --help
usage: git-pull-gists.py [-h] [--skip ID [ID ...]] [--reset] [--detail]
                         [--version]
                         dest_dir gh_username [gh_username ...]

Git clone --mirror or git remote update all public Gists of GitHub user(s).

positional arguments:
  dest_dir            output directory for writing/updating bare Git clones
  gh_username         name of the GitHub user account

options:
  -h, --help          show this help message and exit
  --skip ID [ID ...]  Gist(s) to exclude from clone/update
  --reset             delete present Git clones first
  --detail            show detailed info for each clone/update
  --version           show program's version number and exit
```


### git-pull-repos.py

```shell
$ git-pull-repos.py --help
usage: git-pull-repos.py [-h] [--reset] [--detail] [--version]
                         dest_dir repo_url [repo_url ...]

Git clone --mirror or git remote update remote Git repositories.

positional arguments:
  dest_dir    output directory for writing/updating bare Git clones
  repo_url    input Git repository URL

options:
  -h, --help  show this help message and exit
  --reset     delete present Git clones first
  --detail    show detailed info for each clone/update
  --version   show program's version number and exit
```


### log-pings.py

```shell
$ log-pings.py --help
usage: log-pings.py [-h] [--host IP] [--file LOGFILE] [--format TMPL]
                    [--datefmt TMPL] [--ipfmt TMPL] [--icmpfmt TMPL]
                    [--setuid USER] [--chroot DIR] [--no-hardening]
                    [--encoding NAME] [--max-size N] [--verbose] [--version]

Log incoming ICMP echo request messages to stdout and optionally into file.

options:
  -h, --help       show this help message and exit
  --host IP        address to listen on (default: 0.0.0.0)
  --file LOGFILE   file to write log to additionally to stdout (default: None)
  --format TMPL    log format (default: %(asctime)s%(ip)s%(icmp)s %(message)s)
  --datefmt TMPL   log time.strftime() format (default: %b %d %H:%M:%S)
  --ipfmt TMPL     log format (default: %(src)s:%(ident)d)
  --icmpfmt TMPL   log format (default: %(ident)d:%(seq_num)d)
  --setuid USER    user to setuid to after binding (default: nobody)
  --chroot DIR     directory to chroot into after binding (default: /tmp)
  --no-hardening   ignore --setuid and --chroot (default: False)
  --encoding NAME  try to decode data with this encoding (default: utf-8)
  --max-size N     payload byte limit for packages to process (default: 1472)
  --verbose        increase stdout logging level to DEBUG (default: False)
  --version        show program's version number and exit
```


### log-udp.py

```shell
$ log-udp.py --help
usage: log-udp.py [-h] [--host IP] [--port SERVICE] [--file LOGFILE]
                  [--format TMPL] [--datefmt TMPL] [--setuid USER]
                  [--chroot DIR] [--no-hardening] [--encoding NAME]
                  [--verbose] [--version]

Log incoming UDP messages to stdout and optionally into file.

options:
  -h, --help       show this help message and exit
  --host IP        address to listen on (default: 0.0.0.0)
  --port SERVICE   UDP port number or name to listen on (default: discard)
  --file LOGFILE   file to write log to additionally to stdout (default: None)
  --format TMPL    message template (default: %(asctime)s %(message)s)
  --datefmt TMPL   message time.strftime() template (default: %b %d %H:%M:%S)
  --setuid USER    user to setuid to after binding (default: nobody)
  --chroot DIR     directory to chroot into after binding (default: /tmp)
  --no-hardening   ignore --setuid and --chroot (default: False)
  --encoding NAME  encoding of UDP messages (default: utf-8)
  --verbose        increase stdout logging level to DEBUG (default: False)
  --version        show program's version number and exit
```


### pdflatex-nup.py

```shell
$ pdflatex-nup.py --help
usage: pdflatex-nup.py [-h] [--name TMPL] [--paper SIZE] [--nup XxY]
                       [--pages RANGE] [--orient {l,p,a}] [--scale FACTOR]
                       [--no-frame] [--no-openright] [--keep] [--version]
                       pdf_file

Compile a 2up version of a PDF file using LaTeX pdfpages' \includepdfmerge.
See also https://github.com/DavidFirth/pdfjam

positional arguments:
  pdf_file          name of the source PDF file for \includepdfmerge

options:
  -h, --help        show this help message and exit
  --name TMPL       nup PDF file name template (default: {stem}_2up.pdf)
  --paper SIZE      output LaTeX paper size (default: a4)
  --nup XxY         nup option for \includepdfmerge (default: 2x1)
  --pages RANGE     pages option for \includepdfmerge (default: -)
  --orient {l,p,a}  l(andscape), p(ortrait), a(uto) (default: a)
  --scale FACTOR    scale option for \includepdfmerge (default: 1.01)
  --no-frame        don't pass frame to \includepdfmerge (default: False)
  --no-openright    don't pass openright to \includepdfmerge (default: False)
  --keep            don't delete *.tex|log|... files written (default: False)
  --version         show program's version number and exit
```


### pip-upgrade-all.py

```shell
$ pip-upgrade-all.py --help
usage: pip-upgrade-all.py [-h] [--exclude PKG [PKG ...]]
                          [--assume-yes {PATCH,MINOR}]
                          [--suggest-yes {MINOR,MAJOR}] [--version]

Run pip list --outdated, ask for confirmation, and run pip install --upgrade.

options:
  -h, --help            show this help message and exit
  --exclude PKG [PKG ...]
                        package name(s) to exclude from upgrade.
  --assume-yes {PATCH,MINOR}
                        skip asking for individual confirmation for package
                        upgrades of this level and below (default: always ask)
  --suggest-yes {MINOR,MAJOR}
                        ask '[yes]/no' instead of 'yes/[no]' for all package
                        upgrades of this level and below (default: PATCH)
  --version             show program's version number and exit
```


### serve-asciimation.py

```shell
$ serve-asciimation.py --help
usage: serve-asciimation.py [-h] [--host IP] [--port SERVICE] [--fps N]
                            [--setuid USER] [--chroot DIR] [--no-hardening]
                            [--verbose] [--version]

Run async server displaying asciimation via telnet.

options:
  -h, --help      show this help message and exit
  --host IP       address to listen on (default: 127.0.0.1)
  --port SERVICE  TCP port number or name to listen on (default: telnet)
  --fps N         frames (1-100) per second to generate (default: 15)
  --setuid USER   user to setuid to after binding (default: nobody)
  --chroot DIR    directory to chroot into after binding (default: /tmp)
  --no-hardening  ignore --setuid and --chroot (default: False)
  --verbose       increase stdout logging level to DEBUG (default: False)
  --version       show program's version number and exit
```


### shasum-update.py

```shell
$ shasum-update.py --help
usage: shasum-update.py [-h] [--target TEXT_FILE] [--encoding NAME]
                        [--pattern REGEX] [--confirm] [--version]
                        glob [glob ...]

SHA256sum file(s) and update text file with regex locating name and hash.

positional arguments:
  glob                glob pattern of file(s) to checksum

options:
  -h, --help          show this help message and exit
  --target TEXT_FILE  path to the text file to be updated (default: None)
  --encoding NAME     target text file read/write encoding (default: utf-8)
  --pattern REGEX     re.sub() pattern w/ name and hash group (default: None)
  --confirm           if updated, ask to confirm before exit (default: False)
  --version           show program's version number and exit
```


### squashfs-image.py

```shell
$ squashfs-image.py --help
usage: squashfs-image.py [-h] [--name TEMPLATE] [--exclude-file PATH]
                         [--comp {gzip,lzma,lzo,lz4,xz,zstd}] [--owner OWNER]
                         [--group GROUP] [--chmod MODE] [--set-path LINE]
                         [--set-umask MASK] [--quiet] [--ask-for-deletion]
                         [--version]
                         dest_dir source_dir

Create SquashFS image from given directory, optionally ask for its deletion.

positional arguments:
  dest_dir              output directory for writing the SquashFS image file
  source_dir            input root directory to image

options:
  -h, --help            show this help message and exit
  --name TEMPLATE       image file name time.strftime() template where {name}
                        is expanded to the basename of the given source_dir
                        (default: {name}-%Y-%m-%d-%H%M.sqfs)
  --exclude-file PATH   file with lines of excluded dirs/files (default: None)
  --comp {gzip,lzma,lzo,lz4,xz,zstd}
                        override mksquashfs compression choice (default: None)
  --owner OWNER         image file owner (default: None)
  --group GROUP         image file group (default: None)
  --chmod MODE          image file chmod (default: 400)
  --set-path LINE       PATH for mksquashfs subprocess (default: /usr/bin)
  --set-umask MASK      umask for mksquashfs subprocess (default: 177)
  --quiet               suppress stdout/stderr of mksquashfs (default: False)
  --ask-for-deletion    ask for image deletion before exit (default: False)
  --version             show program's version number and exit
```


### svn-dump-all.py

```shell
$ svn-dump-all.py --help
usage: svn-dump-all.py [-h] [--name TEMPLATE] [--no-auto-compress]
                       [--no-deltas] [--chmod MODE] [--set-path LINE]
                       [--detail] [--verbose] [--version]
                       dest_dir repo_dir [repo_dir ...]

Svnadmin dump Subversion repositories into destination directory.

positional arguments:
  dest_dir            output directory for writing SVN dump file(s)
  repo_dir            input SVN repository directory

options:
  -h, --help          show this help message and exit
  --name TEMPLATE     dump file name time.strftime() template where {name} is
                      expanded to the basename of the given repo_dir, e.g.
                      {name}-%Y-%m-%d-%H%M.svndump.gz or or {name}.svndump
                      (default: {name}.svndump.gz)
  --no-auto-compress  never compress dump file(s) if --name ends with any of:
                      .bz2, .gz, .lz4, .lzo, .xz, .zst (default: False)
  --no-deltas         don't pass --deltas to svnadmin dump (default: False)
  --chmod MODE        dump file(s) chmod (default: 400)
  --set-path LINE     PATH for subprocess(es) (default: /usr/bin:/bin)
  --detail            include detail for each repository (default: False)
  --verbose           don't pass --quiet to svnadmin dump (default: False)
  --version           show program's version number and exit
```


### tar-archive.py

```shell
$ tar-archive.py --help
usage: tar-archive.py [-h] [--name TEMPLATE] [--exclude-file PATH]
                      [--no-auto-compress] [--owner OWNER] [--group GROUP]
                      [--chmod MODE] [--set-path LINE] [--set-umask MASK]
                      [--ask-for-deletion] [--version]
                      dest_dir source_dir

Create tar archive from given directory, optionally ask for its deletion.

positional arguments:
  dest_dir             output directory for writing the tar archive file
  source_dir           input root directory to archive

options:
  -h, --help           show this help message and exit
  --name TEMPLATE      archive file name time.strftime() template where {name}
                       is expanded to the basename of the given source_dir
                       (default: {name}-%Y-%m-%d-%H%M.tar.gz)
  --exclude-file PATH  file with lines of excluded dirs/files (default: None)
  --no-auto-compress   don't pass --auto-compress to tar (default: False)
  --owner OWNER        archive file owner (default: None)
  --group GROUP        archive file group (default: None)
  --chmod MODE         archive file chmod (default: 400)
  --set-path LINE      PATH for tar subprocess (default: /usr/bin:/bin)
  --set-umask MASK     umask for tar subprocess (default: 177)
  --ask-for-deletion   ask for archive deletion before exit (default: False)
  --version            show program's version number and exit
```


### wiki-blame.py

```shell
$ wiki-blame.py --help
usage: wiki-blame.py [-h] [--export-url URL] [--version]
                     page_title search_string

Dump XML of first MediaWiki page revision containing a search string.

positional arguments:
  page_title        title of the page on MediaWiki
  search_string     string to match page wikitext

options:
  -h, --help        show this help message and exit
  --export-url URL  MediaWiki instance export url (default:
                    https://en.wikipedia.org/wiki/Special:Export)
  --version         show program's version number and exit
```


### wiki-count.py

```shell
$ wiki-count.py --help
usage: wiki-count.py [-h] [--tag TAG] [--stats] [--stats-top N]
                     [--display PATH] [--display-after N] [--stop-after N]
                     [--version]
                     filename

Count page tags in MediaWiki XML export.

positional arguments:
  filename           path to MediaWiki XML export (format: .xml.bz2)

options:
  -h, --help         show this help message and exit
  --tag TAG          end tag to count (default: page)
  --stats            also show page edit statistics (default: False)
  --stats-top N      show top N users edits and lines (default: 100)
  --display PATH     ElementPath to log in sub-total (default: title)
  --display-after N  log sub-total after N tags (default: 1000)
  --stop-after N     stop after N tags (default: None)
  --version          show program's version number and exit
```


## License

These scripts are distributed under the [MIT license][MIT]


[MIT]: https://opensource.org/licenses/MIT
