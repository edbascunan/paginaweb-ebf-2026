"""Pruebas de ebf.cl. Navegador real, sin red externa: el webhook se simula.
Uso: python3 -m pytest tests -q
"""
import json, re
import pytest
from conftest import ROOT, PAGES, INDEXABLE, VIEWPORTS, abrir



# ---------- Calculadora ----------
def calc(pg, m2, tipo='habitacional', lod='2', extra='0'):
    pg.select_option('#calcTipo', tipo)
    pg.select_option('#calcLod', lod)
    pg.select_option('#calcExtra', extra)
    pg.fill('#calcM2', m2)
    return pg.inner_text('#calcOut')


@pytest.mark.parametrize('m2,tipo,lod,extra,esperado', [
    ('1500', 'habitacional', '2', '0', 'UF 446 – UF 656'),           # normal
    ('50', 'habitacional', '2', '0', 'UF 15 – UF 22'),                # límite inferior
    ('200000', 'infraestructura', '3', '0.75', 'UF 220.894 – UF 324.844'),  # límite superior
    ('2000', 'comercial', '2', '0.6', 'UF 1.142 – UF 1.680'),         # multiespecialidad
])
def test_calculadora_valores(browser, base, m2, tipo, lod, extra, esperado):
    assert calc(abrir(browser, base), m2, tipo, lod, extra) == esperado


@pytest.mark.parametrize('m2', ['', '-100', '0', '49', '200001'])
def test_calculadora_rechaza_invalidos(browser, base, m2):
    pg = abrir(browser, base)
    out = calc(pg, m2)
    assert 'UF' not in out and '50' in out and '200.000' in out
    pg.click('.calc-cta')
    assert pg.input_value('#fm') == ''


def test_calculadora_transfiere_todos_los_datos(browser, base):
    pg = abrir(browser, base)
    calc(pg, '2500', 'educativo', '3', '0.75')
    pg.select_option('#calcPlazo', index=1)
    pg.select_option('#calcAntec', index=1)
    pg.check('input[name=calcEsp][value="Estructura"]')
    pg.check('input[name=calcEsp][value="MEP"]')
    plazo = pg.input_value('#calcPlazo'); antec = pg.input_value('#calcAntec')
    pg.click('.calc-cta')
    msg = pg.input_value('#fm')
    for trozo in ['2500 m²', 'educativo', 'LOD 400', 'licitación', 'Estructura, MEP', plazo, antec, 'UF']:
        assert trozo in msg, trozo


def test_calculadora_declara_supuestos(browser, base):
    t = abrir(browser, base).inner_text('#calculadora').lower()
    for palabra in ['supuestos', 'no incluye', 'revisión técnica']:
        assert palabra in t


def test_calculadora_mide_inicio_una_vez(browser, base):
    pg = abrir(browser, base)
    calc(pg, '900'); calc(pg, '1900')
    n = pg.evaluate("dataLayer.filter(a=>a[0]==='event'&&a[1]==='calculator_start').length")
    assert n == 1


# ---------- Formularios ----------
def llenar_contacto(pg, nombre='Ana Pérez', correo='ana@obra.cl', fono='', msg='Necesito cubicar'):
    pg.fill('#fn', nombre); pg.fill('#fe', correo); pg.fill('#fp', fono)
    pg.select_option('#fv', index=1); pg.fill('#fm', msg)
    pg.click('#sbtn'); pg.wait_for_timeout(400)
    return pg.inner_text('#fst')


def test_contacto_exito(browser, base):
    pg = abrir(browser, base)
    assert 'Consulta enviada' in llenar_contacto(pg)
    assert json.loads(pg.sent[-1])['correo'] == 'ana@obra.cl'
    assert pg.input_value('#fm') == ''


@pytest.mark.parametrize('fono', ['+56 9 6801 0204', '+56 (9) 6801-0204', '968010204'])
def test_contacto_telefonos_validos(browser, base, fono):
    assert 'Consulta enviada' in llenar_contacto(abrir(browser, base), fono=fono)


@pytest.mark.parametrize('kw', [
    {'nombre': '   '}, {'msg': ''}, {'correo': 'ana@'}, {'correo': 'sin-arroba'},
    {'fono': 'abc'}, {'fono': '12'}, {'fono': '((((((((('},
])
def test_contacto_invalido_no_envia(browser, base, kw):
    pg = abrir(browser, base)
    assert '⚠' in llenar_contacto(pg, **kw)
    assert pg.sent == []


@pytest.mark.parametrize('hook', ['error', 'caido'])
def test_contacto_sin_confirmacion_no_dice_enviado(browser, base, hook):
    pg = abrir(browser, base, hook=hook)
    t = llenar_contacto(pg)
    assert 'Consulta enviada' not in t and 'WhatsApp' in t
    assert pg.input_value('#fm') == 'Necesito cubicar'
    assert pg.is_enabled('#sbtn')


def test_contacto_funciona_sin_almacenamiento(browser, base):
    pg = abrir(browser, base, storage_roto=True)
    assert 'Consulta enviada' in llenar_contacto(pg)
    assert pg.errors == []


def checklist(pg, nombre='Ana', correo='ana@obra.cl'):
    pg.fill('#ckN', nombre); pg.fill('#ckE', correo)
    pg.click('#ckForm button[type=submit]'); pg.wait_for_timeout(400)
    return pg.inner_text('#ckSt')


def test_checklist_exito(browser, base):
    assert 'Listo' in checklist(abrir(browser, base))


@pytest.mark.parametrize('hook', ['error', 'caido'])
def test_checklist_fallo_entrega_pdf_sin_afirmar_registro(browser, base, hook):
    pg = abrir(browser, base, hook=hook)
    t = checklist(pg)
    assert '¡Listo!' not in t and 'PDF' in t and 'WhatsApp' in t
    assert pg.evaluate("dataLayer.filter(a=>a[1]==='generate_lead').length") == 0


def test_checklist_invalido(browser, base):
    pg = abrir(browser, base)
    assert 'correo válido' in checklist(pg, correo='x@y')
    assert pg.sent == []


# ---------- Portada, móvil y teclado ----------
def test_portada_explica_servicio_publico_y_contratacion(browser, base):
    pg = abrir(browser, base, vp='movil')
    hero = pg.inner_text('#inicio').lower()
    for p in ['modelado bim', 'coordinación', 'presupuestos', 'constructoras', 'inmobiliarias',
              'oficinas de ingeniería', 'solicitar cotización', 'ver proyectos']:
        assert p in hero, p
    assert 'lo que no se modela' in pg.inner_text('#gancho').lower()


def test_tres_servicios_principales_primero(browser, base):
    pg = abrir(browser, base)
    t = [x.lower() for x in pg.locator('#servicios .sc.principal .sc-t').all_inner_texts()]
    assert len(t) == 3
    assert 'modelado' in t[0] and 'coordinación' in t[1] and 'presupuesto' in t[2]
    assert pg.locator('#servicios .sc').count() == 8


def test_orden_de_secciones(browser, base):
    ids = abrir(browser, base).eval_on_selector_all('main section[id]', 'e=>e.map(x=>x.id)')
    orden = ['inicio', 'servicios', 'proyectos', 'proceso', 'calculadora', 'nosotros', 'contacto']
    assert [i for i in ids if i in orden] == orden


@pytest.mark.parametrize('vp', VIEWPORTS)
@pytest.mark.parametrize('path', PAGES)
def test_sin_scroll_horizontal_ni_errores_js(browser, base, path, vp):
    pg = abrir(browser, base, path, vp)
    assert pg.evaluate('document.documentElement.scrollWidth - innerWidth') <= 1
    assert pg.errors == []


@pytest.mark.parametrize('vp', ['movil_chico', 'movil'])
@pytest.mark.parametrize('boton', ['#sbtn', '.calc-cta', '#ckForm button[type=submit]'])
def test_botones_flotantes_no_tapan_envio(browser, base, vp, boton):
    pg = abrir(browser, base, vp=vp)
    libre = pg.evaluate("""s=>{const b=document.querySelector(s);b.scrollIntoView({block:'end',behavior:'instant'});
      return new Promise(ok=>setTimeout(()=>{const r=b.getBoundingClientRect();
      const e=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);ok(b===e||b.contains(e))},400))}""", boton)
    assert libre


def test_teclado_alcanza_controles(browser, base):
    pg = abrir(browser, base)
    faltan = pg.evaluate("""()=>[...document.querySelectorAll('[onclick]')].filter(e=>
      !e.matches('a[href],button,input,select,textarea,[tabindex]') && !e.querySelector('a[href],button')
      && e.offsetParent!==null).map(e=>e.tagName+'.'+e.className+' '+e.textContent.trim().slice(0,25))""")
    assert faltan == []


def test_menu_movil_navega(browser, base):
    pg = abrir(browser, base, vp='movil')
    pg.click('#navBurger')
    assert pg.get_attribute('#navBurger', 'aria-expanded') == 'true'
    pg.click('#navLinks >> text=Contacto')
    assert pg.get_attribute('#navBurger', 'aria-expanded') == 'false'


def test_idioma_ingles_y_vuelta(browser, base):
    pg = abrir(browser, base)
    pg.click('button.lb >> text=EN')
    assert 'request a quote' in pg.inner_text('#inicio').lower()
    assert pg.get_attribute('html', 'lang') == 'en'
    pg.click('button.lb >> text=ES')
    assert 'solicitar cotización' in pg.inner_text('#inicio').lower()


# ---------- Proyectos y visor 3D ----------
def test_cifra_de_proyectos_coincide(browser, base):
    pg = abrir(browser, base)
    n = pg.evaluate('PJS.length')
    assert pg.inner_text('.metrics .met-n >> nth=0') == str(n)
    assert str(n) in pg.inner_text('.cs-more')


def test_filtros_de_proyectos(browser, base):
    pg = abrir(browser, base)
    total = 0
    for cat in ['Obras Civiles', 'Educativo', 'Habitacional', 'Comercial', 'Infraestructura']:
        pg.click(f".fb-f[onclick*=\"'{cat}'\"]")
        c = pg.locator('#pjGrid .pcard').count()
        assert c > 0
        total += c
    assert total == pg.evaluate('PJS.length')


def test_todo_modelo_3d_tiene_url_embebible(browser, base):
    pg = abrir(browser, base)
    malos = pg.evaluate("PJS.filter(p=>p.a360Link&&p.a360Link!=='default'&&!A360_EMBED_URLS[p.a360Link]).map(p=>p.title)")
    assert malos == []


def test_visor_3d_movil(browser, base):
    pg = abrir(browser, base, vp='movil')
    pg.locator('.pcard .btn-3d').first.click()
    src = pg.get_attribute('.pj-panel iframe', 'src')
    assert src.startswith('https://') and 'autodesk360.com/g/shares/' in src


# ---------- SEO, accesibilidad y enlaces ----------
def leer(p):
    return (ROOT / p).read_text(encoding='utf-8')


@pytest.mark.parametrize('path', INDEXABLE)
def test_metadatos(path):
    h = leer(path)
    assert re.search(r'<title>[^<]{10,75}</title>', h), 'title'
    d = re.search(r'<meta name="description" content="([^"]*)"', h)
    assert d and 50 <= len(d.group(1)) <= 180, f'description {len(d.group(1)) if d else 0}'
    assert re.search(r'<link rel="canonical" href="https://ebf\.cl/[^"]*"', h), 'canonical'
    assert len(re.findall(r'<h1[\s>]', h)) == 1, 'h1'
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        json.loads(j)


def test_sitemap_completo_y_sin_rotos():
    urls = re.findall(r'<loc>https://ebf\.cl/([^<]*)</loc>', leer('sitemap.xml'))
    arch = {u + 'index.html' if (u == '' or u.endswith('/')) else u for u in urls}
    assert arch == set(INDEXABLE)


@pytest.mark.parametrize('path', PAGES)
def test_enlaces_y_recursos_locales_existen(path):
    h = re.sub(r'<script\b[^>]*>.*?</script>', '', leer(path), flags=re.S)
    rotos = []
    for u in re.findall(r'(?:href|src)="([^"]+)"', h):
        if re.match(r'(https?:|mailto:|tel:|data:|#|//)', u):
            continue
        u = u.split('#')[0].split('?')[0]
        t = (ROOT / u.lstrip('/')) if u.startswith('/') else (ROOT / path).parent / u
        if t.is_dir():
            t = t / 'index.html'
        if not t.exists():
            rotos.append(u)
    assert rotos == []


@pytest.mark.parametrize('path', PAGES)
def test_accesibilidad_basica(browser, base, path):
    pg = abrir(browser, base, path)
    r = pg.evaluate("""()=>({
      lang: !!document.documentElement.lang,
      sinAlt: [...document.images].filter(i=>!i.hasAttribute('alt')).map(i=>i.src),
      sinEtiqueta: [...document.querySelectorAll('input,select,textarea')].filter(e=>e.type!=='hidden'
        && e.getAttribute('aria-hidden')!=='true' && e.tabIndex>=0 && !e.labels.length
        && !e.getAttribute('aria-label')).map(e=>e.id||e.name||e.type),
      idsDup: [...document.querySelectorAll('[id]')].map(e=>e.id).filter((v,i,a)=>a.indexOf(v)!==i),
      iframesSinTitulo: [...document.querySelectorAll('iframe')].filter(f=>!f.title && f.style.display!=='none').length
    })""")
    assert r == {'lang': True, 'sinAlt': [], 'sinEtiqueta': [], 'idsDup': [], 'iframesSinTitulo': 0}
