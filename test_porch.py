from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    pg=b.new_page(viewport={'width':390,'height':844}); pg.on('pageerror',lambda e:errs.append(str(e))); pg.route('**cdn.jsdelivr**',lambda r:r.abort()); pg.route('**fonts.g**',lambda r:r.abort())
    pg.goto('file://'+os.path.abspath('index.html')); pg.evaluate('localStorage.clear()'); pg.reload()
    txt=lambda:pg.inner_text('#app')
    # student
    pg.click('[data-me=maya]'); assert 'Your week' in txt() and 'Your stickers' in txt() and 'Hard worker' in txt()
    pg.click('[data-feel=stressed]'); pg.fill('#why','Lots of homework'); pg.click('[data-share=nadia]'); assert 'Thanks for checking in' in txt()
    pg.screenshot(path='/tmp/s_student.png',full_page=True)
    pg.click('[data-dm=kim]'); assert pg.input_value('#aud')=='kim'; pg.keyboard.type('Can I get extra help?'); pg.keyboard.press('Enter')
    assert pg.locator('[data-starter=sticker]').count()==0
    # parent
    pg.click('.logo'); pg.click('[data-me=nadia]'); t=txt(); assert 'Lots of homework' in t and 'Their week' in t and 'Tonight' in t and 'Science fair' in t
    q1=pg.inner_text('.q'); pg.click('[data-nextq]'); assert pg.inner_text('.q')!=q1
    pg.screenshot(path='/tmp/s_parent.png',full_page=True)
    pg.click('[data-sendq]'); pg.click('[data-go=circle]'); pg.click('[data-starter=sticker]'); pg.click('[data-stick=heart]'); assert 'Kind' in pg.inner_text('.msgs')
    pg.click('[data-home]'); pg.click('[data-talk]'); pg.click('[data-time="Wed 6:30 pm"]')
    # teacher
    pg.click('.logo'); pg.click('[data-me=kim]'); t=txt(); assert 'extra help' in t and 'Lots of homework' not in t
    pg.click('[data-newsopen]'); pg.fill('#news','No homework this weekend!'); pg.click('[data-sendnews]')
    pg.screenshot(path='/tmp/s_teacher.png',full_page=True)
    pg.click('.needs [data-go=circle]'); pg.click('[data-ok]'); pg.click('[data-filter=good]'); assert 'No homework' in pg.inner_text('.msgs')
    # student sees new sticker + private question
    pg.click('.logo'); pg.click('[data-me=maya]'); t=txt(); assert t.count('Kind')>=1
    pg.click('[data-go=circle]'); assert 'No homework' in pg.inner_text('.msgs')
    # tabs + profile
    pg.click('#tabbar [data-go=profile]'); assert 'Your name' in txt() and 'Check-in reminder' in txt()
    pg.fill('#pname','Ayaan'); pg.click('[data-savename]'); assert 'Ayaan' in pg.inner_text('.banner')
    pg.click('[data-remind="7:00 pm"]'); pg.click('[data-pref=big]'); assert pg.evaluate("document.documentElement.classList.contains('big')")
    pg.screenshot(path='/tmp/s_profile.png',full_page=True)
    pg.click('#tabbar [data-home]'); assert 'Your week' in txt()
    pg.click('#tabbar [data-go=circle]'); assert pg.locator('#tabbar [aria-current=page]').inner_text().strip()=='Messages'
    pg.reload(); pg.click('[data-me=nadia]'); pg.click('#tabbar [data-go=circle]'); assert 'Ayaan' in pg.inner_text('.msgs')
    pg.click('#tabbar [data-go=profile]'); pg.click('[data-pref=big]')
    for r in ['maya','nadia','kim']:
        pg.click('.logo'); pg.click(f'[data-me={r}]'); print(r,'overflow',pg.evaluate('document.documentElement.scrollWidth-innerWidth'))
    pg.click('#bHelp'); pg.click('#bHc'); pg.click('#bBig'); print('hc overflow',pg.evaluate('document.documentElement.scrollWidth-innerWidth'))
    print('errors',errs)
