"""Browser tests for the static Alderwick Studios website.
Run: python -m pytest tests/test_site.py -v
Requires playwright Python package and Chromium.
"""
from pathlib import Path
from threading import Thread
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
import re
import pytest
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]

def load_page(page, path, *, scripts=True):
    """Load exact project HTML/CSS/JS in isolated Chromium without URL navigation."""
    name = 'index.html' if path == '/' else path.strip('/')
    html = (ROOT/name).read_text(encoding='utf-8')
    # Remove external asset tags: assets are injected from disk below.
    html = re.sub(r'<script[^>]+src=[^>]+></script>', '', html)
    html = re.sub(r'<link[^>]+rel="stylesheet"[^>]*>', '', html)
    page.set_content(html, wait_until='domcontentloaded')
    page.add_style_tag(content=(ROOT/'css/style.css').read_text(encoding='utf-8'))
    if scripts:
        page.add_script_tag(content=(ROOT/'js/main.js').read_text(encoding='utf-8'))

@pytest.fixture(scope='module')
def browser():
    with sync_playwright() as p:
        b=p.chromium.launch(headless=True, executable_path='/usr/bin/chromium',args=['--no-sandbox'])
        yield b
        b.close()

@pytest.mark.parametrize('path,heading',[('/', 'We create brands and digital experiences.'),('/services.html','Creative solutions'),('/work.html','Work with purpose.'),('/contact.html',"Tell us what you're planning.")])
def test_pages_load(browser,path,heading):
    page=browser.new_page()
    errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
    load_page(page,path)
    assert page.locator('h1').count()==1
    assert heading.lower() in page.locator('h1').inner_text().lower()
    assert not errors
    page.close()

@pytest.mark.parametrize('width',[320,375,768,1280,1440])
def test_no_horizontal_overflow(browser,width):
    page=browser.new_page(viewport={'width':width,'height':850})
    for path in ['/','/services.html','/work.html','/contact.html']:
        load_page(page,path)
        result=page.evaluate('({scroll:document.documentElement.scrollWidth,inner:window.innerWidth})')
        assert result['scroll']<=result['inner']+1, (path,width,result)
    page.close()

def test_filtering(browser):
    page=browser.new_page();load_page(page,'/work.html')
    for value,n in [('branding',1),('web',1),('product',1),('all',3)]:
        page.locator(f'[data-filter="{value}"]').click()
        assert page.locator('.project-card:visible').count()==n
        assert page.locator(f'[data-filter="{value}"]').get_attribute('aria-pressed')=='true'
        assert page.locator('[data-filter-message]').inner_text().startswith(str(n)+' project')
    page.locator('#atlas-works summary').click()
    assert page.locator('#atlas-works details').get_attribute('open') is not None
    page.close()

def test_mobile_menu_escape(browser):
    page=browser.new_page(viewport={'width':375,'height':812});load_page(page,'/')
    toggle=page.locator('[data-menu-toggle]');nav=page.locator('[data-site-nav]')
    assert toggle.is_visible() and nav.is_hidden()
    toggle.click();assert toggle.get_attribute('aria-expanded')=='true' and nav.is_visible()
    page.keyboard.press('Escape')
    assert nav.is_hidden() and toggle.get_attribute('aria-expanded')=='false'
    assert toggle.evaluate('(el)=>document.activeElement===el')
    page.close()

def test_contact_form(browser):
    page=browser.new_page();load_page(page,'/contact.html')
    page.locator('button[type=submit]').click()
    assert page.locator('[aria-invalid=true]').count()==4
    page.locator('#name').fill('Alex Example')
    page.locator('#email').fill('not-an-email')
    page.locator('#service').select_option('web')
    page.locator('#description').fill('Short')
    page.locator('button[type=submit]').click()
    assert page.locator('#email').get_attribute('aria-invalid')=='true'
    page.locator('#email').fill('alex@example.com')
    assert page.locator('#email').get_attribute('aria-invalid')=='false'
    assert page.locator('#service').get_attribute('aria-invalid')=='false'
    page.locator('#description').fill('I need a new responsive business website.')
    page.locator('button[type=submit]').click()
    status=page.locator('[data-form-status]')
    assert status.is_visible() and 'No enquiry has been sent or stored' in status.inner_text()
    page.locator('#name').fill('New Name')
    assert status.is_hidden()
    page.close()



def test_portfolio_artwork_files():
    from PIL import Image
    from bs4 import BeautifulSoup
    for name in ('index','work'):
        doc=BeautifulSoup((ROOT/(name+'.html')).read_text(), 'html.parser')
        images=doc.select('.project-card img.project-art')
        assert len(images)==(2 if name=='index' else 3)
        for im in images:
            assert im.get('alt') and 'placeholder' not in im.get('alt').lower()
            file=ROOT/im['src']
            assert file.is_file(),file
            with Image.open(file) as img:
                assert img.width>=1000 and img.height>=500
    assert 'project-art--brand' not in (ROOT/'work.html').read_text()
