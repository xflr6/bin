import gzip
import importlib

wiki_blame = importlib.import_module('wiki-blame')

EXPORT = '''
<mediawiki xmlns="http://www.mediawiki.org/xml/export-0.11/">
  <siteinfo>
    <sitename>Wikispam</sitename>
    <dbname>spamwiki</dbname>
    <base>https://example.org/wiki/Spam</base>
  </siteinfo>
  <page>
    <title>Spam</title>
    <ns>0</ns>
    <id>1</id>
    <revision>
      <text>spam lovely spam</text>
    </revision>
  </page>
</mediawiki>
'''.lstrip()

ENCODING = 'utf-8'


def test_main(capsys, mocker, http_response):
    http_response.headers.add_header('Content-Type', 'application/xml',
                                     charset=ENCODING)
    http_response.headers.add_header('Content-Disposition', 'attachment',
                                     filename='spam.xml')
    http_response.headers.add_header('Content-Encoding', 'gzip')
    with gzip.open(http_response, mode='wt', encoding=ENCODING) as f:
        f.write(EXPORT)
    http_response.seek(0)
    http_response.reset_mock()
    urlopen = mocker.patch('urllib.request.urlopen', autospec=True,
                           return_value=http_response)

    page_title = 'Spam'
    search_string = 'spam'
    export_url = 'https://example.org/wiki/Special:Export'

    assert wiki_blame.main([page_title, search_string,
                            '--export-url', export_url]) is None

    (out, _) = capsys.readouterr()
    assert 'spam lovely spam' in out

    urlopen.assert_called_once_with(mocker.ANY)
    (req,) = urlopen.call_args.args
    assert req.full_url == export_url
    assert req.data == f'pages={page_title}&wpDownload=1'.encode(ENCODING)
    assert list(req.headers) == ['Accept-encoding', 'User-agent']
    assert req.headers['Accept-encoding'] == 'gzip'
    assert req.headers['User-agent'].startswith('Mozilla')

    http_response.assert_has_calls([mocker.call.__enter__(),
                                    mocker.call.read(mocker.ANY)])
    http_response.assert_has_calls([mocker.call.read(mocker.ANY),
                                    mocker.call.__exit__(None, None, None)])
