from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    pg=b.new_page(viewport={'width':390,'height':844}); pg.on('pageerror',lambda e:errs.append(str(e))); pg.route('**cdn.jsdelivr**',lambda r:r.abort())
    pg.goto('file://'+os.path.abspath('index.html')); pg.evaluate('localStorage.clear()'); pg.reload()
    pg.click('[data-me=maya]'); pg.screenshot(path='hm.png',full_page=True)
    pg.click('[data-feel=stressed]'); pg.fill('#why','Lots of homework'); pg.click('[data-share=nadia]'); assert 'Thanks for checking in' in pg.inner_text('#app')
    pg.click('[data-dm=kim]'); assert pg.input_value('#aud')=='kim'; pg.keyboard.type('Can I get extra help?'); pg.keyboard.press('Enter')
    pg.click('[data-home]'); pg.click('[data-win]'); assert pg.input_value('#t').startswith("I'm proud")
    pg.click('.logo'); pg.click('[data-me=nadia]'); t=pg.inner_text('#app'); assert 'Lots of homework' in t; pg.screenshot(path='hn.png',full_page=True)
    pg.click('[data-talk]'); pg.click('[data-time="Wed 6:30 pm"]'); pg.click('[data-home]'); assert 'Waiting' in pg.inner_text('#app')
    pg.click('.logo'); pg.click('[data-me=kim]'); t=pg.inner_text('#app'); assert 'extra help' in t and 'Lots of homework' not in t; pg.screenshot(path='hk.png',full_page=True)
    pg.click('.needs [data-go=circle]'); pg.click('[data-ok]'); pg.click('[data-home]')
    for r in ['maya','nadia','kim']:
        pg.click('.logo'); pg.click(f'[data-me={r}]'); print(r,'overflow',pg.evaluate('document.documentElement.scrollWidth-innerWidth'))
    pg.click('#bHelp'); pg.click('#bHc'); pg.click('#bBig'); print('hc overflow',pg.evaluate('document.documentElement.scrollWidth-innerWidth'))
    print('errors',errs)
