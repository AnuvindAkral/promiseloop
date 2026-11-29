"""Run with Python Playwright and Chromium. Embed exact scripts in a test document; no server needed."""
from pathlib import Path
import json, os, hashlib, base64
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
passed=[]
def check(name,condition):
    assert condition,name
    passed.append(name)
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900}); errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    # Browser policy in the test environment blocks local URL navigation.
    # Hash-allow only the exact embedded scripts for this harness; deployed HTML uses self.
    def route(r):
        external.append(r.request.url);r.abort()
    page.route('**/*',route)
    html=(ROOT/'index.html').read_text()
    hashes=[]
    for name in ['engine.js','workflow.js','app.js']:
        script=(ROOT/name).read_text()
        hashes.append("'sha256-"+base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()+"'")
        html=html.replace(f'<script src="{name}?v=4.2"></script>',f'<script>{script}</script>')
    html=html.replace("script-src 'self'",'script-src '+' '.join(hashes))
    page.set_content(html);L=page.locator
    check('initial case renders',L('#promise').inner_text()=='16-inch')
    check('simple product flow is the first view','See the issue' in L('.steps').inner_text() and 'Fix the claim' in L('.steps').inner_text() and 'Check the result' in L('.steps').inner_text())
    check('secondary case and data tools start collapsed',not L('#case-picker').get_attribute('open') and not L('#advanced').get_attribute('open'))
    L('.trace-details summary').click()
    check('trace links the sample order and ad', 'DEMO-1048' in L('#trace').inner_text() and 'RET-301' in L('#trace').inner_text() and 'does not prove cause' in L('#trace').inner_text())
    page.keyboard.press('Tab');check('skip link is first keyboard target',page.evaluate('document.activeElement.className')=='skip');page.keyboard.press('Enter');check('skip link focuses main',page.evaluate('document.activeElement.id')=='main')
    L('#confirm-reason').click();check('review confirms complaint category','Checked in demo: Laptop fit' in L('#reason-state').inner_text());
    L('#complaint').fill('laptop and colour');check('ambiguous complaint abstains','Unknown / needs review' in L('#suggestion').inner_text());check('editing clears confirmation','Not checked yet' in L('#reason-state').inner_text());L('#complaint').fill('My laptop does not fit');L('#confirm-reason').click();
    L('[data-step=measure]').click();check('unsaved case has no experiment',L('#measurement-empty').is_visible() and not L('#measurement').is_visible());L('[data-step=find]').click();
    L('#nextfix').focus();page.keyboard.press('Enter');check('step keyboard focus',page.evaluate('document.activeElement.id')=='fixtitle')
    L('#check').click();check('16 rejected',L('#record').is_disabled())
    for val in ['0.1','0','15.55','40.1','']:
        L('#draft').fill(val);L('#check').click();check('invalid input rejected '+repr(val),L('#record').is_disabled() and L('#draft').get_attribute('aria-invalid')=='true')
    L('#draft').fill('15.6');check('copy preview updates',L('#draft-copy').inner_text()=='Fits laptops up to 15.6 inches');L('#check').click();check('15.6 accepted',L('#record').is_enabled());L('#record').click();L('#check').click();check('duplicate save blocked',L('#record').is_disabled() and 'already saved' in L('#recordresult').inner_text())
    L('#draft').fill('15.5');check('editing invalidates prior check',L('#record').is_disabled());L('#check').click();L('#record').click();L('[data-go=measure]').click();check('different revision retained; duplicate absent',L('#history > div').count()==2)
    check('measurement tied to latest correction','15.5-inch maximum' in L('#measure-decision').inner_text());check('measurement carries reviewed reason','Laptop fit' in L('#measure-reason').inner_text());check('cohort values correct','₹21,500.00' in L('#cohort-rows').inner_text() and '₹28,100.00' in L('#cohort-rows').inner_text());
    L('#delivered').evaluate('(el)=>{el.value=60;el.dispatchEvent(new Event("input"))}');check('lower delivery can hurt money left despite lower return rate','Money left is lower' in L('#cohort-result').inner_text());
    L('#target-model summary').click();check('target model default','15.05%' in L('#target-result').inner_text());L('#addressable').evaluate('(el)=>{el.value=100;el.dispatchEvent(new Event("input"))}');check('target model example reaches goal','Below 12%' in L('#target-result').inner_text());
    L('#roas-demo summary').click()
    for loss, expected in [(20,'4.00×'),(37,'3.15×'),(45,'2.75×')]:
        L('#loss').evaluate('(el,v)=>{el.value=v;el.dispatchEvent(new Event("input"))}',str(loss));check('ROAS '+str(loss),L('#arate').inner_text()==expected)
    L('#restart').click();L('#case-picker summary').click()
    for i in [1,2,3]:
        L('#cases button').nth(i).click();
        if i>=2:check('unknown creative stays unknown '+str(i),'Ad source unknown' in L('#trace').inner_text())
        L('#nextfix').click();check('qualitative case '+str(i),L('#qualitative').is_visible() and not L('#copy-preview').is_visible());check('review plan is not called a verified claim '+str(i),L('#fixtitle').inner_text()=='Plan what to check first.' and L('#check').inner_text()=='Mark plan ready for review');L('#check').click();check('plan still needs a person to check '+str(i),'does not confirm the issue' in L('#checkresult').inner_text());check('review plan can be saved '+str(i),L('#record').is_enabled());L('#record').click();L('#check').click();check('duplicate review blocked '+str(i),L('#record').is_disabled());L('[data-go=measure]').click();check('case-specific experiment '+str(i),L('#measure-case').inner_text().startswith(['','Commuter · Myntra','Commuter · creator','Sage Green'][i]));check('case-specific introduction '+str(i),['verified size guide','Myntra page','packing video','real bag'][i] in L('#measure-intro').inner_text());check('case-specific comparison '+str(i),['verified size guide','same bag version','clearer packing video','daylight photos'][i] in L('#experiment-plan').inner_text());
        check('workflow match and review checks '+str(i),'how long each review takes' in L('#experiment-plan').inner_text())
        if i==1:check('marketplace comparison is not presented as proof','clue, not proof' in L('#experiment-plan').inner_text())
        if i==1:check('marketplace does not assume visitor access',not L('#delivery-controls').is_visible() and 'Money left per delivered item' in L('#cohort-rows').inner_text())
        L('[data-step=find]').click()
    L('#advanced summary').click();check('sample result', '2/4 delivered items returned' in L('#laboutput').inner_text());L('#fixlab').click();check('historical conflict preserved', 'carousel-v2: 16″ in the ad / 15.6″ in product details → Conflict' in L('#laboutput').inner_text() and 'carousel-v2-revised: 15.6″' in L('#laboutput').inner_text())
    L('#import').set_input_files({'name':'test.json','mimeType':'application/json','buffer':json.dumps({'products':[],'claims':[],'orders':[],'returns':[]}).encode()});L("#laboutput").get_by_text("0/0 delivered items returned",exact=False).wait_for(timeout=5000);check('JSON file import works', '0/0 delivered items returned' in L('#laboutput').inner_text());
    L('#labinput').fill('{bad');L('#runlab').click();check('invalid JSON blocked', 'Could not check the data' in L('#laboutput').inner_text());L('#restorelab').click()
    d=json.loads(L('#labinput').input_value());d['returns'][0]['reason']='<img src=x onerror=alert(1)>';L('#labinput').fill(json.dumps(d));L('#runlab').click();check('untrusted HTML remains text', '<img src=x' in L('#laboutput').inner_text() and L('#laboutput img').count()==0)
    with page.expect_download() as dl:L('#exportlab').click()
    check('results export',dl.value.suggested_filename=='promiseloop-checks.json')
    L('#reset').click();check('reset clears decisions and restores case',L('#promise').inner_text()=='16-inch' and 'No demo decisions' in L('#history').text_content())
    L('#nextfix').click();L('#draft').fill('15.6');L('#check').click();L('#record').click()
    for width in [320,375,768,1280]:
        page.set_viewport_size({'width':width,'height':900})
        for step in ['find','fix','measure']:
            L('[data-step='+step+']').click();check(f'no overflow {width} {step}',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    check('all visible form inputs have labels',page.evaluate('[...document.querySelectorAll("input,textarea")].every(e=>e.labels?.length>0)'))
    check('no duplicate DOM IDs',page.evaluate('new Set([...document.querySelectorAll("[id]")].map(e=>e.id)).size===document.querySelectorAll("[id]").length'))
    # Targeted WCAG contrast checks for actual design palette and control boundaries.
    def lum(hex):
        rgb=[int(hex[i:i+2],16)/255 for i in (0,2,4)]
        return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for w,x in zip((.2126,.7152,.0722),rgb))
    def contrast(a,b):
        a,b=sorted((lum(a),lum(b)));return (b+.05)/(a+.05)
    for fg,bg in [('192b24','f7f7f2'),('52645a','ffffff'),('52645a','f7f7f2'),('245d45','ffffff'),('93492a','fbefe5'),('713b25','fbefe5'),('245d45','e7f0e4'),('52645a','e7f0e4')]:
        check('text contrast '+fg+'/'+bg,contrast(fg,bg)>=4.5)
    check('input border contrast',contrast('748479','ffffff')>=3)
    check('focus indicator contrast',contrast('267658','ffffff')>=3)
    page.evaluate("""()=>{window.__cspProbe=false;const s=document.createElement('script');s.textContent='window.__cspProbe=true';document.body.append(s)}""")
    check('inline script blocked by test CSP',page.evaluate('window.__cspProbe===false'))
    check('no runtime errors',not errors);check('no external network requests',not external)
    browser.close()
print('\n'.join('PASS '+x for x in passed));print(f'{len(passed)} browser assertions passed')
