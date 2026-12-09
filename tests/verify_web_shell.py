#!/usr/bin/env python3
"""LI-003A local-only static and browser checks. Requires beautifulsoup4 and playwright."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlsplit
import csv, json, threading, sys, os
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parent.parent/'web'
ROUTES=['index','sources','methodology','about','privacy','cookies','terms','data-policy','dashboard']
LOCALES=['en','pl','nl']
APPROVED_EXTERNAL_LINKS={"https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection","https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"}
with (ROOT.parent/'docs/research/SOURCE_REGISTRY.csv').open(encoding='utf-8', newline='') as f:
    SOURCE_ROWS={r['source_id']:r for r in csv.DictReader(f) if r['comparison_readiness']!='RESEARCH_LEAD_NOT_FOR_PUBLICATION'}
PAGES=[(l,r,('' if l=='en' else l+'/')+r+'.html') for l in LOCALES for r in ROUTES]
def static():
    checks=0
    for lang,route,rel in PAGES:
        p=ROOT/rel; s=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
        assert s.html['lang']==lang and len(s.find_all('h1'))==1,rel
        assert all(len(s.find_all(t))==1 for t in ('main','header','footer')),rel
        assert s.find('meta',attrs={'name':'robots'})['content']=='noindex, nofollow'
        assert s.select_one('a.skip-link')['href']=='#main-content'
        assert not s.find_all(['form','iframe','img']),rel
        scripts=s.find_all('script')
        if route=='sources':
            assert len(scripts)==1 and scripts[0].get('src')==('' if lang=='en' else '../')+'assets/js/sources-explorer.js',rel
            assert scripts[0].has_attr('defer') and not scripts[0].get_text(strip=True),rel
            cards=s.select('[data-source-id]')
            assert len(cards)==len(SOURCE_ROWS) and {c['data-source-id'] for c in cards}==set(SOURCE_ROWS),rel
            for card in cards:
                row=SOURCE_ROWS[card['data-source-id']]
                assert card.select_one('a[href]')['href']==row['source_url'],rel
                assert card['data-countries']==('PL NL' if row['country']=='EU_PL_NL' else row['country']),rel
                assert card['data-category'] in ('prices','income','household','hours','wellbeing'),rel
        elif route=='dashboard':
            assert len(scripts)==1 and scripts[0].get('src')==('' if lang=='en' else '../')+'assets/js/dashboard.js',rel
            assert scripts[0].has_attr('defer') and not scripts[0].get_text(strip=True),rel
            assert {x['id'] for x in s.select('#panel-budget,#panel-pps,#panel-time,#panel-reference')}=={'panel-budget','panel-pps','panel-time','panel-reference'},rel
            reference=s.select_one('#panel-reference')
            option=s.select_one('#dashboard-mode #reference-mode-option')
            assert option and option['value']=='reference' and option.has_attr('hidden') and option.has_attr('disabled'),rel
            assert reference.has_attr('hidden') and reference['data-version']=='reference-worker-01-pl-nl-2020-v1' and reference['data-year']=='2020' and reference['data-production-eligible']=='false',rel
            assert {x['value'] for x in reference.select('#reference-country option')}=={'PL','NL'},rel
            assert len(reference.select('input'))==1 and reference.select_one('#reference-cost')['autocomplete']=='off',rel
            assert not reference.find_all(['form','script']),rel
            assert {x['href'] for x in reference.select('a[href]')}=={'https://doi.org/10.2908/EARN_NT_NET','https://doi.org/10.2908/LC_NNUM2_R2','https://ec.europa.eu/eurostat/help/copyright-notice'},rel
            assert len(s.select('#pps-category option'))==12,rel
            data_dir=ROOT.parent/'data/curated'
            inventory=json.loads((data_dir/'manifest.json').read_text(encoding='utf-8'))
            snapshot=json.loads((data_dir/'cbs-86272ned-nl-2020-v1.json').read_text(encoding='utf-8'))
            assert not inventory['approved_versions'],rel
            assert snapshot['review']['calculation_eligible'] is False and snapshot['review']['production_eligible'] is False,rel
            section=s.select_one('#cbs-descriptive-preview')
            assert section and section['data-version']==snapshot['version_id'] and section['data-country']=='NL' and section['data-year']=='2020',rel
            displayed=section.select('[data-observation]')
            assert len(displayed)==2 and {x['data-observation']:x['data-value'] for x in displayed}=={o['measure']:o['value'] for o in snapshot['observations']},rel
            for x in displayed:
                assert x.get_text(strip=True)==(x['data-value'] if lang=='en' else x['data-value'].replace('.',',')),rel
            assert {x['href'] for x in section.select('a[href]')}=={snapshot['source_url'],snapshot['rights']['notice_url']},rel
            assert 'CC BY 4.0' in section.get_text() and not section.find_all(['input','script','form']),rel
            gus=json.loads((data_dir/'gus-hbs-pl-2020-v1.json').read_text(encoding='utf-8'))
            assert gus['review']['calculation_eligible'] is False and gus['review']['production_eligible'] is False,rel
            assert any(x['version_id']==gus['version_id'] and x['calculation_eligible'] is False for x in inventory['descriptive_preview_candidates']+inventory['descriptive_preview_versions']),rel
            section=s.select_one('#gus-descriptive-preview')
            assert section and section['data-version']==gus['version_id'] and section['data-country']=='PL' and section['data-year']=='2020',rel
            displayed=section.select('[data-observation]')
            assert len(displayed)==3 and {x['data-observation']:x['data-value'] for x in displayed}=={o['measure']:o['value'] for o in gus['observations']},rel
            assert all(x.get_text(strip=True)==x['data-value'] for x in displayed),rel
            assert {x['href'] for x in section.select('a[href]')}=={gus['source_url'],gus['rights']['notice_url'],gus['corroboration'][0]['url']},rel
            assert not section.find_all(['input','script','form']),rel
            pps=json.loads((data_dir/'eurostat-hbs-exp-t121-pl-nl-2020-v1.json').read_text(encoding='utf-8'))
            assert pps['review']['calculation_eligible'] is False and pps['review']['production_eligible'] is False,rel
            assert any(x['version_id']==pps['version_id'] and x['calculation_eligible'] is False for x in inventory['descriptive_preview_candidates']+inventory['descriptive_preview_versions']),rel
            expected={(f'CP{i:02}',country) for i in range(1,13) for country in ('PL','NL')}
            assert len(pps['observations'])==24 and {(o['coicop'],o['country']) for o in pps['observations']}==expected,rel
            assert all(o['source_flag'] is None for o in pps['observations']),rel
            section=s.select_one('#pps-descriptive-preview')
            assert section and section['data-version']==pps['version_id'] and section['data-year']=='2020' and section['data-unit']=='PPS_HH',rel
            cells=section.select('td[data-coicop][data-country][data-value]')
            assert len(cells)==24 and len(section.select('tbody tr'))==12,rel
            assert {(x['data-coicop'],x['data-country']):x['data-value'] for x in cells}=={(o['coicop'],o['country']):o['value'] for o in pps['observations']},rel
            assert all(x.get_text(strip=True)==x['data-value'] for x in cells),rel
            assert {x['href'] for x in section.select('a[href]')}=={pps['source_url'],pps['rights']['notice_url']},rel
            assert not section.find_all(['input','script','form']),rel
            assert all(not x.get('value') for x in s.find_all('input')),rel
            assert all(x.get('id') and s.find('label',attrs={'for':x['id']}) for x in s.find_all(['input','select'])),rel
        else:
            assert not scripts,rel
        if route in ('privacy','cookies','terms','data-policy'): assert s.select_one('.draft-panel'),rel
        for a in s.find_all(['a','link','script']):
            h=a.get('href',a.get('src',''))
            if h=='data:,': continue
            if h.startswith('#'): assert s.find(id=h[1:]); continue
            if route=='sources' and h in {r['source_url'] for r in SOURCE_ROWS.values()}:
                assert a.name=='a' and a.find_parent(attrs={'data-source-id':True}) and 'noreferrer' in a.get('rel',[]),rel
                continue
            if route=='dashboard' and h in ("https://stat.gov.pl/files/gfx/portalinformacyjny/pl/defaultaktualnosci/5486/9/15/1/budzety_gospodarstw_domowych_w_2020.pdf","https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5486/3/20/1/sytuacja_gospodarstw_domowych_w_2020_w_swietle_wynikow_badania_budzetow_gospodarstw_domowych.pdf","https://bip.stat.gov.pl/kontakt/ponowne-wykorzystywanie-informacji-sektora-publicznego/?pdf=1"):
                assert a.name=='a' and a.find_parent(id='gus-descriptive-preview') and 'noreferrer' in a.get('rel',[]),rel
                continue
            if route=='dashboard' and h in ("https://doi.org/10.2908/EARN_NT_NET","https://doi.org/10.2908/LC_NNUM2_R2","https://ec.europa.eu/eurostat/help/copyright-notice") and a.find_parent(id='panel-reference'):
                assert a.name=='a' and 'noreferrer' in a.get('rel',[]),rel
                continue
            if route=='dashboard' and h in ("https://ec.europa.eu/eurostat/databrowser/product/view/hbs_exp_t121?lang=en","https://ec.europa.eu/eurostat/help/copyright-notice"):
                assert a.name=='a' and a.find_parent(id='pps-descriptive-preview') and 'noreferrer' in a.get('rel',[]),rel
                continue
            if route=='dashboard' and h in ("https://www.cbs.nl/nl-nl/cijfers/detail/86272NED","https://www.cbs.nl/en-gb/over-ons/website/copyright"):
                assert a.name=='a' and a.find_parent(id='cbs-descriptive-preview') and 'noreferrer' in a.get('rel',[]),rel
                continue
            if route=='dashboard' and h=="https://github.com/martynio/LivingIndex/blob/7271543950ef610e9c663cbd67758bd19c90173e/docs/research/HBS_2020_MATRIX_RUN_EVIDENCE.md":
                assert a.name=='a' and 'noreferrer' in a.get('rel',[]),rel
                continue
            if h in APPROVED_EXTERNAL_LINKS:
                assert a.name=='a' and route in ('privacy','cookies') and 'noreferrer' in a.get('rel',[]),(rel,h)
                continue
            u=urlsplit(h); assert not u.scheme and not h.startswith('/'),(rel,h)
            d=(p.parent/u.path).resolve(); assert d.is_relative_to(ROOT) and d.is_file(),(rel,h)
            checks+=1
        langs=s.select('.locale-nav a'); assert {a['hreflang'] for a in langs}==set(LOCALES),rel
        for a in langs:
            assert (p.parent/a['href']).resolve()==(ROOT/('' if a['hreflang']=='en' else a['hreflang']+'/')/(route+'.html')).resolve(),rel
    return checks
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw): super().__init__(*a,directory=str(ROOT),**kw)
    def translate_path(self,p): return super().translate_path(p[len('/LivingIndex'):] if p.startswith('/LivingIndex/') else p)
    def log_message(self,*args): pass

def browser_checks(out):
    from playwright.sync_api import sync_playwright
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
    base=f'http://127.0.0.1:{server.server_port}'; checks=ax=keyboard=zoom=0;errors=[]
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None)
            ctx=browser.new_context(reduced_motion='reduce');page=ctx.new_page();cdp=ctx.new_cdp_session(page)
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
            page.on('requestfailed',lambda r:errors.append(r.url+' failed'))
            page.on('response',lambda r:errors.append(f'{r.status}: {r.url}') if r.status>=400 else None)
            page.on('request',lambda r:errors.append('External: '+r.url) if not r.url.startswith(base+'/') and not r.url.startswith('data:') else None)
            for prefix in ('','/LivingIndex'):
                for lang,route,rel in PAGES:
                    for width in (320,768,1440):
                        page.set_viewport_size({'width':width,'height':900});page.goto(base+prefix+'/'+rel,wait_until='load')
                        assert page.locator('h1').count()==1
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(rel,width,'overflow')
                        assert page.evaluate('document.cookie === "" && localStorage.length === 0 && sessionStorage.length === 0'),rel
                        if route=='sources':
                            page.locator('#source-country').select_option('PL')
                            assert page.locator('[data-source-id]:visible').count()==sum(r['country'] in ('PL','EU_PL_NL') for r in SOURCE_ROWS.values())
                            page.locator('#source-category').select_option('prices')
                            assert page.locator('[data-source-id]:visible').count()==1
                            page.locator('#source-country').select_option('NL')
                            assert page.locator('[data-source-id]:visible').count()==1
                            page.locator('#source-reset').click()
                            assert page.locator('[data-source-id]:visible').count()==len(SOURCE_ROWS)
                        if route=='dashboard':
                            assert page.locator('#panel-budget').is_visible() and not page.locator('#panel-time').is_visible()
                            page.locator('#budget-income').fill('2000')
                            page.locator('#budget-expense').fill('1500')
                            assert page.locator('#budget-balance').inner_text()=='500 PLN'
                            page.locator('#budget-country').select_option('NL')
                            assert not page.locator('#budget-results').is_visible() and page.locator('#budget-income').input_value()==''
                            page.locator('#dashboard-mode').select_option('pps')
                            assert page.locator('#panel-pps').is_visible() and not page.locator('#panel-budget').is_visible()
                            page.locator('#pps-category').select_option('CP12')
                            assert page.locator('#pps-selected').inner_text()=='CP12'
                            assert page.locator('#pps-descriptive-preview tbody tr:visible').count()==12
                            assert page.locator('#pps-descriptive-preview td[data-coicop="CP12"][data-country="NL"]').inner_text()=='5607'
                            page.locator('#dashboard-mode').select_option('time')
                            page.locator('#time-net').fill('2000')
                            page.locator('#time-hours').fill('160')
                            page.locator('#time-cost').fill('100')
                            assert page.locator('#time-equivalent').inner_text() in ('8.00 h','8,00 h')
                            page.locator('#time-hours').fill('0')
                            assert not page.locator('#time-results').is_visible()
                            page.locator('#dashboard-mode').select_option('reference')
                            assert page.locator('#panel-reference').is_visible() and not page.locator('#panel-time').is_visible()
                            assert page.locator('#reference-rate').inner_text() in ('25.01 PLN/h','25,01 PLN/h')
                            page.locator('#reference-cost').fill('100')
                            assert page.locator('#reference-equivalent').inner_text() in ('4.00 h','4,00 h')
                            page.locator('#reference-country').select_option('NL')
                            assert page.locator('#reference-cost').input_value()=='' and not page.locator('#reference-results').is_visible()
                            assert page.locator('#reference-rate').inner_text() in ('18.91 EUR/h','18,91 EUR/h')
                            page.locator('#reference-cost').fill('100')
                            assert page.locator('#reference-equivalent').inner_text() in ('5.29 h','5,29 h')
                            page.locator('#reference-cost').fill('-1')
                            assert not page.locator('#reference-results').is_visible()
                            page.locator('#reference-clear').click()
                            assert page.locator('#reference-cost').input_value()==''
                        checks+=1
                        if width==768 and prefix=='':
                            roles=[n.get('role',{}).get('value') for n in cdp.send('Accessibility.getFullAXTree')['nodes'] if not n.get('ignored')]
                            assert all(r in roles for r in ('main','banner','contentinfo','heading','navigation')) and roles.count('navigation')==3,(rel,roles)
                            ax+=1
                        if route=='index' and prefix=='':
                            page.keyboard.press('Tab'); assert page.locator(':focus').get_attribute('class')=='skip-link',(rel,width)
                            assert page.locator(':focus').evaluate('(e)=>getComputedStyle(e).outlineStyle')!='none'
                            page.keyboard.press('Enter');assert page.locator(':focus').get_attribute('id')=='main-content'
                            page.keyboard.press('Tab');assert page.locator(':focus').get_attribute('href')=='methodology.html'
                            keyboard+=1
                            if lang=='en' and width in (320,1440):
                                page.goto(base+'/'+rel);page.screenshot(path=str(out/f'li003-home-{width}.png'),full_page=True)
                    if prefix=='':
                        page.set_viewport_size({'width':1280,'height':900});page.goto(base+'/'+rel);page.evaluate('document.body.style.zoom="200%"')
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(rel,'200% CSS zoom overflow')
                        zoom+=1
            assert not ctx.cookies(),ctx.cookies()
            assert not errors,errors
            page.set_viewport_size({'width':1440,'height':900});page.goto(base+'/pl/privacy.html');page.screenshot(path=str(out/'li003-privacy-pl.png'),full_page=True)
            browser.close()
    finally: server.shutdown();server.server_close()
    return dict(browser_page_viewport_checks=checks,accessibility_tree_checks=ax,keyboard_checks=keyboard,css_zoom_200_checks=zoom,network_console_storage_errors=errors)
if __name__=='__main__':
    out=Path(next((arg for arg in sys.argv[1:] if not arg.startswith('--')),str(ROOT.parent/'evidence')));out.mkdir(exist_ok=True,parents=True)
    r=dict(pages=len(PAGES),static_relative_links_assets=static())
    if '--static-only' not in sys.argv: r.update(browser_checks(out))
    print(json.dumps(r,indent=2));(out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
