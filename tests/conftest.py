"""Servidor local, navegador y apertura de páginas compartidos."""
import functools, http.server, json, pathlib, re, threading
import pytest
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*.html'))
INDEXABLE = [p for p in PAGES if p not in ('404.html', 'privacidad.html')]
VIEWPORTS = {'movil_chico': (320, 640), 'movil': (390, 844), 'escritorio': (1366, 768)}
HOOK = '**/hook.us2.make.com/**'


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


@pytest.fixture(scope='session')
def base():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f'http://127.0.0.1:{srv.server_port}'
    srv.shutdown()


@pytest.fixture(scope='session')
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        yield b
        b.close()


def abrir(browser, base, path='index.html', vp='escritorio', hook='ok', storage_roto=False):
    w, h = VIEWPORTS[vp]
    ctx = browser.new_context(viewport={'width': w, 'height': h})
    pg = ctx.new_page()
    pg.errors, pg.sent = [], []
    pg.on('pageerror', lambda e: pg.errors.append(str(e)))
    ctx.route(re.compile(r'^https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())

    def webhook(route):
        req = route.request
        cors = {'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': '*'}
        if req.method == 'OPTIONS':
            return route.fulfill(status=204, headers=cors)
        pg.sent.append(req.post_data)
        if hook == 'ok':
            return route.fulfill(status=200, headers=cors, body='Accepted')
        if hook == 'error':
            return route.fulfill(status=500, headers=cors, body='err')
        return route.abort()
    ctx.route(HOOK, webhook)
    if storage_roto:
        ctx.add_init_script("Storage.prototype.setItem=Storage.prototype.getItem=function(){throw new Error('bloqueado')}")
    pg.goto(f'{base}/{path}', wait_until='load')
    return pg


@pytest.fixture(autouse=True)
def cerrar_pestanas(request):
    """Cierra cada contexto al terminar la prueba para no agotar la memoria."""
    yield
    if 'browser' in request.fixturenames:
        for c in request.getfixturevalue('browser').contexts:
            c.close()
