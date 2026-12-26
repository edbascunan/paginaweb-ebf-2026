"""Auditoría propia: accesibilidad con axe-core (WCAG 2.1 AA) y cabecera móvil."""
import pytest
from conftest import ROOT, PAGES, abrir

AXE = (ROOT / 'tests/node_modules/axe-core/axe.min.js').read_text()


@pytest.mark.parametrize('vp', ['movil', 'escritorio'])
@pytest.mark.parametrize('path', PAGES)
def test_axe_sin_fallas_graves(browser, base, path, vp):
    pg = abrir(browser, base, path, vp)
    pg.emulate_media(reduced_motion='reduce')
    pg.wait_for_timeout(700)
    pg.add_script_tag(content=AXE)
    r = pg.evaluate("""async()=>(await axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa'],iframes:false})).violations
      .filter(v=>['serious','critical'].includes(v.impact))
      .map(v=>v.id+' x'+v.nodes.length+' '+v.nodes.slice(0,3).map(n=>n.target.join(' ')).join(' | '))""")
    assert r == []


@pytest.mark.parametrize('vp', ['movil_chico', 'movil'])
def test_cabecera_sin_superposiciones(browser, base, vp):
    pg = abrir(browser, base, vp=vp)
    r = pg.evaluate("""()=>['#mainNav .logo img','.lang-toggle','.wa-nav','#navBurger'].map(s=>{const b=document.querySelector(s).getBoundingClientRect();return [b.left,b.right]})""")
    for (_, der), (izq, _) in zip(r, r[1:]):
        assert izq - der >= 4, r
    assert r[-1][1] <= pg.viewport_size['width']


@pytest.mark.parametrize('path', PAGES)
def test_axe_orden_de_encabezados(browser, base, path):
    pg = abrir(browser, base, path)
    pg.add_script_tag(content=AXE)
    r = pg.evaluate("async()=>(await axe.run(document,{runOnly:['heading-order'],iframes:false})).violations.flatMap(v=>v.nodes.map(n=>n.html.slice(0,80)))")
    assert r == []
