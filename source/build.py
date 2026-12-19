#!/usr/bin/env python3
"""Mazen AlMaghlouth — multi-page executive portfolio. Arabic default, English under /en/.
Pages: الرئيسية / المسيرة (career/) / الخبرة (expertise/) / تواصل (contact/). Each text pair is (Arabic, English).
Run: python3 build.py"""
import os, sys, shutil
sys.path.insert(0, '/home/claude/sites/lib')
from common import *

SLUG = 'mazen-almaghlouth'
BASE = 'https://nouraldeentofi.github.io/mazen-almaghlouth/'
OUT = f'/home/claude/repos/{SLUG}'
SRC = os.path.dirname(os.path.abspath(__file__))
LINKEDIN = 'https://www.linkedin.com/in/mazen-almaghlouth-a7066a2b/'
LANG = 'ar'

# Arabic page = Arabic only: Latin names get their Arabic form here.
AR_NAMES = [('تحالف ANM', 'تحالف إيه إن إم'), ('ماجستير إدارة الأعمال (MBA)', 'ماجستير إدارة الأعمال'), (' (MILE)', ''),
            ('Innesskirk Global', 'إينيسكيرك جلوبال'), ('Webuild وLarsen & Toubro ونسما وشركاه', 'ويبيلد ولارسن آند توبرو ونسما وشركاه'),
            ('نظام BPCS', 'نظام بي بي سي إس'), ('مشروع Y2K', 'مشروع الاستعداد لعام 2000')]

def T(ar, en):
    if LANG != 'ar':
        return en
    for a, c in AR_NAMES:
        ar = ar.replace(a, c)
    return ar

JOURNEYS = [  # line colour, (figure), (figure label), (years), (title), (boarding), (on the way), (arrival)
    ('infra', ('الخط 3', 'Line 3'), ('مترو الرياض', 'Riyadh Metro'), ('2021 – الآن', '2021 – now'),
     ('الموارد البشرية لتحالف الخط 3', 'HR for the Line 3 consortium'),
     ('تحالف من ثلاث شركات عالمية ومحلية على أحد أكبر مشاريع النقل في العاصمة.', 'A consortium of three international and Saudi partners on one of the capital’s largest transport projects.'),
     ('يقود الموارد البشرية للتحالف منذ ديسمبر 2021.', 'Has led human resources for the consortium since December 2021.'),
     ('تقدير اللجنة الوطنية للجان العمالية على خدمته في المشروع ونجاح تشغيل أحد أهم المعالم الوطنية.', 'Recognition from the National Committee for Labour Committees for his service on the project and the successful operation of a national landmark.')),
    ('oil', ('6 سنوات', '6 years'), ('في بتروفاك', 'at Petrofac'), ('2013 – 2019', '2013 – 2019'),
     ('توظيف عادل ورواتب واضحة', 'Fair hiring and a clear pay scale'),
     ('مدير الموارد البشرية والإدارة في شركة نفط وغاز بالخبر.', 'HR & Administration Manager at an oil and gas company in Al Khobar.'),
     ('وسّع مصادر المرشحين، وثبّت معايير الفرز، وبنى أسئلة مقابلات مرتبطة بالوظيفة، وطبّق سلم الرواتب.', 'Widened the candidate pools, set consistent screening, built job-related interview questions, and put the salary scale in place.'),
     ('خطط تعاقب وظيفي مع إدارة التدريب، والتزام بالسياسات الإدارية، وسجلات موظفين سرية ومنظمة.', 'Succession plans with the training department, compliance with administrative policy, and confidential, orderly staff records.')),
    ('ind', ('1999', '1999'), ('في أسمنت السعودية', 'at Saudi Cement'), ('1993 – 2005', '1993 – 2005'),
     ('من الورق إلى النظام', 'From paper to a system'),
     ('مشتريات وتوريد محلي يحتاجان إلى الحوسبة قبل عام 2000.', 'Local procurement and supply that needed computerising before the year 2000.'),
     ('نسّق فريق تطبيق نظام BPCS لحوسبة المخزون والمشتريات، وكان مستخدمًا رئيسيًا لنظام صيانة المصانع ضمن مشروع Y2K.', 'Coordinated the BPCS rollout for inventory and purchasing, and was key user for plant maintenance in the Y2K project.'),
     ('مخزون ومشتريات محوسبة، وموردون رئيسيون جدد بينهم زاهد للتراكتورات ومجموعة العليان.', 'Computerised inventory and purchasing, and new major suppliers including Zahid Tractors and the Olayan Group.')),
]

SECTORS = {'ind': ('صناعة', 'Industry'), 'auto': ('سيارات', 'Automotive'), 'health': ('صحة', 'Healthcare'), 'oil': ('نفط وغاز', 'Oil & gas'), 'infra': ('بنية تحتية', 'Infrastructure')}

STATIONS = [  # years, sector, role, org, place, points
    (('1993 – 2005', '1993 – 2005'), 'ind', ('مساعد المراقب', 'Assistant Controller'), ('شركة أسمنت السعودية', 'Saudi Cement Company'), ('الدمام', 'Dammam'),
     (['أدار المشتريات والتوريد المحلي، وأشرف على فريق المشترين.', 'منسق فريق تطبيق نظام BPCS لحوسبة المخزون والمشتريات، ومستخدم رئيسي لنظام صيانة المصانع ضمن مشروع Y2K عام 1999.', 'زار إسبانيا لدراسة عرض كاتربيلر للدعم المحلي، فأصبحت شركة زاهد للتراكتورات من أهم الموردين.'],
      ['Ran local procurement and supply, and supervised the buyers.', 'Team coordinator for the BPCS rollout that computerised inventory and purchasing, and key user for plant maintenance in the Y2K project.', 'Visited Spain to study Caterpillar’s local support offer, which brought in Zahid Tractors as a major vendor.'])),
    (('2005 – 2006', '2005 – 2006'), 'auto', ('مدير المشتريات التنفيذي للشركة', 'Corporate Executive Procurement Manager'), ('الجميح للسيارات', 'Al Jomaih Automotive Company'), ('المملكة', 'Saudi Arabia'),
     (['أشرف على المشتريات في جميع فروع الشركة بالمملكة.'], ['Oversaw procurement across all the company’s branches in the Kingdom.'])),
    (('2007 – 2011', '2007 – 2011'), 'health', ('مدير الخدمات المساندة والإدارة', 'Auxiliary Services & Administration Manager'), ('مستشفى بروكير الرعاية', 'Procare Riaya Hospital'), ('', ''),
     (['أدار الموارد البشرية والمشتريات والشؤون القانونية أثناء تشغيل المستشفى.', 'شهادات تقدير في اليوم العالمي للتمريض وشهر التوعية بسرطان الثدي، وعضو اللجنة المنظمة لدورة علاج ارتفاع ضغط الدم.'],
      ['Ran HR, procurement and legal affairs while the hospital was being commissioned.', 'Certificates of appreciation on International Nurses Day and in Breast Cancer Awareness Month; organising committee of the Saudi Hypertension Management Course.'])),
    (('2012 – 2013', '2012 – 2013'), 'health', ('مدير الخدمات المساندة', 'Support Services Director'), ('مستشفى قوى الأمن', 'Security Forces Hospital'), ('', ''),
     (['الإدارة العامة والمشتريات والمخزون والإمداد وخدمة العملاء وتنفيذ المشاريع الجديدة.'], ['General administration, procurement, inventory, logistics, customer support and new projects.'])),
    (('2013 – 2019', '2013 – 2019'), 'oil', ('مدير الموارد البشرية والشؤون الإدارية', 'HR & Administration Manager'), ('بتروفاك', 'Petrofac'), ('الخبر', 'Al Khobar'),
     (['استقطاب عادل: مقابلات بمعايير فرز موحدة وأسئلة مرتبطة بالوظيفة فقط.', 'تطبيق سلم الرواتب حسب الوظيفة والخبرة، وتطوير الموظفين للتعاقب الوظيفي.', 'سرية سجلات الموظفين، واستكمال وثائقهم النظامية وتصاريحهم.'],
      ['Fair hiring: consistent screening criteria and job-related interview questions only.', 'Salary scales applied by position and experience; staff developed for succession.', 'Confidential employee records, and every legal document and permit in place.'])),
    (('2019 – 2020', '2019 – 2020'), 'oil', ('مدير تنظيم الموارد البشرية', 'HR Organization Manager'), ('سنامبروجيتي السعودية (سايبم)', 'Snamprogetti Saudi Arabia (Saipem)'), ('', ''),
     (['في شركة تعمل في أكثر من 70 دولة بموظفين من 120 جنسية.'], ['At a company working in more than 70 countries with staff of 120 nationalities.'])),
    (('2020', '2020'), 'infra', ('مستشار إداري', 'Management Consultant'), ('', ''), ('', ''),
     (['مرحلة استشارية قبل الانضمام إلى مشروع المترو.'], ['A consulting stage before joining the metro project.'])),
    (('2021 – الآن', '2021 – now'), 'infra', ('مدير الموارد البشرية', 'Human Resources Director'), ('تحالف ANM · مترو الرياض، الخط 3', 'ANM Consortium · Riyadh Metro, Line 3'), ('الرياض', 'Riyadh'),
     (['تحالف يضم Webuild وLarsen & Toubro ونسما وشركاه.', 'نال تقدير اللجنة الوطنية للجان العمالية على خدمته في مشروع الخط 3.'],
      ['A joint venture of Webuild, Larsen & Toubro and Nesma & Partners.', 'Recognised by the National Committee for Labour Committees for his service on the Line 3 project.'])),
]

AREAS = [
    (('القيادة الاستراتيجية للموارد البشرية والتطوير المؤسسي', 'Strategic HR leadership & organisational development')),
    (('استقطاب المواهب والاحتفاظ بها والتعاقب الوظيفي', 'Talent acquisition, retention & succession planning')),
    (('مشاركة الموظفين وإدارة الأداء', 'Employee engagement & performance management')),
    (('سياسات الموارد البشرية والامتثال والحوكمة', 'HR policies, compliance & governance')),
    (('إدارة التغيير والتحسين المستمر', 'Change management & continuous improvement')),
    (('التميز الإداري والتشغيلي', 'Administrative & operational excellence')),
    (('بناء الفرق وتطوير القيادات', 'Team building & leadership development')),
    (('إدارة أصحاب المصلحة وشراكة الأعمال', 'Stakeholder management & business partnering')),
]

PAGES = [('', ('الرئيسية', 'Home')), ('career/', ('المسيرة', 'Career')), ('expertise/', ('الخبرة', 'Expertise')), ('contact/', ('تواصل', 'Contact'))]

def faq():
    return [
        (T('من هو مازن المغلوث؟', 'Who is Mazen AlMaghlouth?'),
         T('مدير الموارد البشرية في تحالف ANM لمشروع مترو الرياض، الخط 3، بخبرة 33 عامًا في الموارد البشرية والإدارة والمشتريات في الصناعة والسيارات والصحة والنفط والغاز والبنية التحتية.',
           'Human Resources Director at the ANM Consortium for Riyadh Metro Line 3, with 33 years in HR, administration and procurement across industry, automotive, healthcare, oil & gas and infrastructure.')),
        (T('ما مجالات خبرته؟', 'What are his areas of expertise?'),
         T('القيادة الاستراتيجية للموارد البشرية، والتطوير المؤسسي، واستقطاب المواهب والتعاقب الوظيفي، وإدارة الأداء، والسياسات والامتثال، وإدارة التغيير.',
           'Strategic HR leadership, organisational development, talent acquisition and succession planning, performance management, HR policy and compliance, and change management.')),
        (T('كيف أتواصل معه؟', 'How can I contact him?'),
         T('عبر رسالة على لينكدإن من صفحة التواصل.', 'Send him a message on LinkedIn from the contact page.')),
    ]

# ---------------- shared chrome ----------------
def rel(cur, target):
    """relative link from page path `cur` (e.g. 'career/') to `target` within same language root."""
    depth = cur.count('/')
    return '../' * depth + target if target else ('../' * depth or './')

def head(cur, title, desc):
    pre = '../' * (cur.count('/') + (1 if LANG == 'en' else 0))
    lang_root = BASE + ('' if LANG == 'ar' else 'en/')
    url = lang_root + cur
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Person', '@id': BASE + '#person', 'name': 'Mazen AlMaghlouth',
         'alternateName': ['مازن المغلوث', 'مازن بن عبدالله المغلوث' if False else 'المغلوث مازن', 'Mazen Al Maghlouth', 'Mazen Almaghlouth', 'Mazen Al-Maghlouth', 'Mazen Maghlouth', 'Mazin AlMaghlouth'],
         'jobTitle': 'Human Resources Director', 'description': desc, 'image': BASE + 'assets/mazen-900.webp', 'url': BASE,
         'worksFor': {'@type': 'Organization', 'name': 'ANM Consortium — Riyadh Metro Project, Line 3'},
         'address': {'@type': 'PostalAddress', 'addressLocality': 'Riyadh', 'addressCountry': 'SA'},
         'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'King Faisal University'}, {'@type': 'CollegeOrUniversity', 'name': 'American University in London'}],
         'hasOccupation': [{'@type': 'Occupation', 'name': n} for n in ['Human Resources Director', 'HR Director', 'HR & Administration Manager', 'People & Culture Leader', 'مدير الموارد البشرية', 'مدير الموارد البشرية والشؤون الإدارية', 'قائد الموارد البشرية']],
         'knowsAbout': ['Human resources', 'Organisational development', 'Talent acquisition', 'Succession planning', 'Performance management', 'Employee engagement', 'HR policy and compliance', 'Change management', 'Procurement', 'Administration', 'الموارد البشرية', 'التطوير المؤسسي', 'التعاقب الوظيفي', 'إدارة الأداء'],
         'knowsLanguage': ['ar', 'en'], 'sameAs': [LINKEDIN]},
        {'@type': 'WebSite', 'url': BASE, 'name': 'Mazen AlMaghlouth', 'inLanguage': ['ar', 'en']}]}
    if cur in ('contact/', ''):
        ld['@graph'].append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq()]})
    return f'''<!doctype html>
<html lang="{LANG}" dir="{'rtl' if LANG=='ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ar" href="{BASE}{cur}"><link rel="alternate" hreflang="en" href="{BASE}en/{cur}"><link rel="alternate" hreflang="x-default" href="{BASE}{cur}">
<meta property="og:type" content="profile"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og.jpg"><meta property="og:locale" content="{'ar_SA' if LANG=='ar' else 'en_US'}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1f2a33">
<link rel="icon" href="{pre}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{pre}assets/fonts/{'cairo-arabic-400-normal.woff2' if LANG=='ar' else 'outfit-latin-400-normal.woff2'}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}assets/fonts/el-messiri-{'arabic' if LANG=='ar' else 'latin'}-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/style.css">
{jsonld(ld)}
</head>
<body data-page="{cur or 'home'}">
<a class="skip" href="#main">{T('تخطَّ إلى المحتوى', 'Skip to content')}</a>'''

def chrome_top(cur):
    other = 'en' if LANG == 'ar' else 'ar'
    other_href = ('../' * cur.count('/')) + ('en/' + cur if LANG == 'ar' else '../' + cur)
    links = ''.join(f'<a href="{rel(cur, p)}" class="st-link{" on" if p==cur else ""}"{" aria-current=page" if p==cur else ""}><span class="dot" aria-hidden="true"></span>{esc(T(*t))}</a>' for p, t in PAGES)
    here = dict(PAGES)[cur]
    return f'''<header class="sign" data-header>
  <div class="sign-in">
    <a class="sign-id" href="{rel(cur, '')}"><span class="badge" aria-hidden="true">3</span><span class="sign-name">{T('مازن المغلوث', 'Mazen AlMaghlouth')}<small>{T('الموارد البشرية · الرياض', 'Human resources · Riyadh')}</small></span></a>
    <nav class="sign-nav" aria-label="{T('صفحات الموقع', 'Site pages')}">{links}</nav>
    <p class="here"><span>{T('المحطة', 'Station')}</span> <b>{esc(T(*here))}</b></p>
    <a class="lang" href="{other_href}" data-lang-switch="{other}" lang="{other}" hreflang="{other}">{icon('globe','ico',18)} {T('الإنجليزية', 'Arabic')}</a>
  </div>
</header>'''

def chrome_bottom(cur):
    other = 'en' if LANG == 'ar' else 'ar'
    stops = ''.join(f'<a href="{rel(cur, p)}" class="stop{" on" if p==cur else ""}"{" aria-current=page" if p==cur else ""} style="--i:{k}"><span class="sd" aria-hidden="true"></span><span class="sl">{esc(T(*t))}</span></a>' for k, (p, t) in enumerate(PAGES))
    idx = [p for p, _ in PAGES].index(cur)
    return f'''<footer class="foot">
  <div class="wrap foot-in">
    <p class="f-id"><span class="badge sm" aria-hidden="true">3</span><strong>{T('مازن المغلوث', 'Mazen AlMaghlouth')}</strong> · {T('الرياض', 'Riyadh')}</p>
    <a class="f-link" href="{rel(cur, 'contact/')}">{icon('mail','ico',20)} {T('تواصل', 'Contact')}</a>
    <p class="credit">{T('تصميم وتطوير:', 'Design & development:')} <a href="{MAKER}" target="_blank" rel="noopener">{T('نور الدين طفي', 'Nour Aldeen Tofi')}</a></p>
  </div>
</footer>
<nav class="line-nav" aria-label="{T('صفحات الموقع', 'Site pages')}" style="--at:{idx}"><span class="track" aria-hidden="true"></span><span class="train" aria-hidden="true">{train_front()}</span>{stops}</nav>
<script>window.CONFIG={{whatsapp:"",email:"",phone:"",linkedin:"{LINKEDIN}",BASE_URL:"{BASE}",MAKER:"{MAKER}"}};</script>
<script src="{'../' * (cur.count('/') + (1 if LANG=='en' else 0))}assets/site.js" defer></script>
</body>
</html>'''

# ---------------- shared components ----------------
def train_side():
    return '''<svg class="tr-side" viewBox="0 0 72 24" aria-hidden="true"><defs><linearGradient id="tb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfd6dc"/></linearGradient></defs><path d="M3 6c0-2 1.5-3.5 3.5-3.5H52c6 0 11 3 15.5 9.5l1.5 2.2c.8 1.2 0 2.8-1.5 2.8H6.5C4.5 17 3 15.5 3 13.5z" fill="url(#tb)" stroke="#9aa6b0" stroke-width=".8"/><path d="M3 12.5h64.5" stroke="#e0762f" stroke-width="2.4"/><g fill="#22303b"><rect x="8" y="5" width="8" height="5" rx="1.2"/><rect x="19" y="5" width="8" height="5" rx="1.2"/><rect x="30" y="5" width="8" height="5" rx="1.2"/><rect x="41" y="5" width="8" height="5" rx="1.2"/><path d="M53 5h2.5c3.5 0 6.6 2 8.8 5H53z"/></g><g fill="#fff" opacity=".35"><rect x="9" y="5.6" width="3" height="1.2" rx=".6"/><rect x="20" y="5.6" width="3" height="1.2" rx=".6"/><rect x="31" y="5.6" width="3" height="1.2" rx=".6"/><rect x="42" y="5.6" width="3" height="1.2" rx=".6"/></g><g fill="#2a3540"><rect x="9" y="17" width="12" height="3" rx="1.5"/><rect x="47" y="17" width="12" height="3" rx="1.5"/></g><circle cx="66.5" cy="14.2" r="1.1" fill="#fff6d8"/></svg>'''

def train_front():
    return '''<svg class="tr-front" viewBox="0 0 40 46" aria-hidden="true"><defs><linearGradient id="tf" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c9d1d8"/><stop offset=".5" stop-color="#ffffff"/><stop offset="1" stop-color="#c3ccd3"/></linearGradient><linearGradient id="tg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b5466"/><stop offset=".55" stop-color="#172431"/><stop offset="1" stop-color="#0f1820"/></linearGradient></defs><path d="M6 8c0-4 3-6.5 7-6.5h14c4 0 7 2.5 7 6.5v28c0 2.5-2 4.5-4.5 4.5h-19C8 40.5 6 38.5 6 36z" fill="url(#tf)" stroke="#8e9aa4" stroke-width=".8"/><path d="M9.5 9.5c0-2.5 2-4 4.5-4h12c2.5 0 4.5 1.5 4.5 4v12h-21z" fill="url(#tg)"/><path d="M11.5 7.5l6 0-6 9z" fill="#fff" opacity=".18"/><rect x="6" y="25" width="28" height="3.4" fill="#e0762f"/><circle cx="11" cy="33" r="2" fill="#fff8e0"/><circle cx="29" cy="33" r="2" fill="#fff8e0"/><rect x="16" y="31.5" width="8" height="3" rx="1" fill="#22303b"/><rect x="13" y="40.5" width="14" height="4" rx="1.5" fill="#2a3540"/></svg>'''

def board_html(full=True):
    items = AREAS if full else AREAS
    rows = ''.join(f'<li class="row" style="--i:{k}"><span class="plat" dir="ltr">{k+1:02d}</span><span class="dest"><span class="flap">{esc(T(*a))}</span></span><span class="stat" aria-hidden="true">{T("في الخدمة", "In service")}</span></li>' for k, a in enumerate(items))
    return f'''<div class="board" data-reveal data-live>
      <div class="board-top" aria-hidden="true"><span class="bt-l"><span class="badge sm">3</span> {T('الرحلات', 'Departures')}</span><span class="clock" dir="ltr">--:--</span></div>
      <div class="board-head" aria-hidden="true"><span>{T('الرصيف', 'Platform')}</span><span>{T('الوجهة', 'Destination')}</span><span>{T('الحالة', 'Status')}</span></div>
      <ol class="rows">{rows}</ol>
    </div>'''

def how_html():
    return f'''<div class="how-grid">
      <article class="how-card" data-reveal>{icon('compass','ico big',30)}<h3>{T('الناس في خدمة الهدف', 'People strategy that serves the goal')}</h3><p>{T('يربط استراتيجيات الموارد البشرية بأهداف المؤسسة، ويطوّر العمليات الإدارية لتخدمها.', 'He aligns people strategies with the organisation’s objectives and shapes administrative operations to serve them.')}</p></article>
      <article class="how-card" data-reveal style="--d:100ms">{icon('growth','ico big',30)}<h3>{T('ثقافة أداء عالٍ', 'High-performance culture')}</h3><p>{T('بناء فرق متنوعة، وإدارة أداء واضحة، وتطوير للقيادات القادمة.', 'Diverse teams, clear performance management and development for the next leaders.')}</p></article>
      <article class="how-card" data-reveal style="--d:200ms">{icon('people','ico big',30)}<h3>{T('علاقات قوية مع أصحاب المصلحة', 'Strong stakeholder relationships')}</h3><p>{T('شريك للإدارة التنفيذية والفرق في البيئات المتغيرة والمليئة بالتحديات.', 'A partner to leadership and teams in changing, demanding environments.')}</p></article>
    </div>'''

def certs_html():
    return f'''<div class="certs" data-reveal>
      <p><b>{T('ماجستير إدارة الأعمال (MBA)', 'MBA')}</b> · {T('الجامعة الأمريكية في لندن · 2001', 'American University in London · 2001')}</p>
      <p><b>{T('الإدارة وعلم الاجتماع', 'Administration & Sociology')}</b> · {T('جامعة الملك فيصل، الأحساء', 'King Faisal University, Al-Ahsa')}</p>
      <p><b>{T('شهادة تطوير وتنفيذ الاستراتيجية', 'Strategy Development and Execution Certification')}</b> · {T('معهد المدينة المنورة للقيادة والريادة (MILE) · 2015', 'Madinah Institute for Leadership & Entrepreneurship (MILE) · 2015')}</p>
      <p><b>{T('شهادة التفكير والتخطيط الاستراتيجي', 'Certificate in Strategic Thinking and Planning')}</b> · {T('Innesskirk Global، الإمارات · 2013', 'Innesskirk Global, UAE · 2013')}</p>
    </div>'''

def ticket_html(reveal=False, here=False):
    if here:
        go = f'<a class="btn or" href="{LINKEDIN}" target="_blank" rel="noopener">{icon("linkedin","ico",20)} {T("راسله عبر لينكدإن", "Message him on LinkedIn")}</a>'
    else:
        go = f'<a class="btn or" href="contact/">{T("إلى شباك التواصل", "To the contact desk")} {icon("arrow","ico arr",20)}</a>'
    attr = 'data-reveal' if reveal else 'data-in style="--d:300ms"'
    bars = ''.join(f'<i style="--w:{w}px"></i>' for w in [2,1,3,1,1,2,3,1,2,1,1,3,2,1,2,3,1,1,2,1,3,1,2,2,1,3,1,2])
    return f'''<article class="ticket" {attr}>
      <div class="tk-main">
        <p class="tk-k">{T('تذكرة ذهاب', 'One-way ticket')}</p>
        <div class="tk-route">
          <div><span class="tk-l">{T('من', 'From')}</span><b>{T('سؤالك', 'Your question')}</b></div>
          <span class="tk-arrow" aria-hidden="true">{icon('arrow','ico arr',26)}</span>
          <div><span class="tk-l">{T('إلى', 'To')}</span><b>{T('مكالمة مع مازن', 'A call with Mazen')}</b></div>
        </div>
        <div class="tk-meta"><span><span class="tk-l">{T('الخط', 'Line')}</span><b class="badge sm">3</b></span><span><span class="tk-l">{T('المحطة', 'Station')}</span><b>{T('الرياض', 'Riyadh')}</b></span><span><span class="tk-l">{T('الدرجة', 'Class')}</span><b>{T('تنفيذية', 'Executive')}</b></span></div>
        <div class="tk-bar" aria-hidden="true">{bars}</div>
      </div>
      <div class="tk-stub">
        <p>{T('للموارد البشرية والتطوير المؤسسي والإدارة', 'For HR, organisational development and administration')}</p>
        <a class="btn ln" data-cfg="email" href="#" hidden>{icon('mail','ico',20)} <span data-val>{T('البريد', 'Email')}</span></a>
        <a class="btn ln" data-cfg="whatsapp" data-msg="{esc(T('السلام عليكم أستاذ مازن، زرت موقعك وأود التواصل معك.', 'Hello Mazen, I visited your website and would like to connect.'))}" href="#" hidden>{icon('whatsapp','ico',20)} {T('واتساب', 'WhatsApp')}</a>
        {go}
      </div>
    </article>'''

def faq_html():
    return ''.join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq())

def sec_title(kick, title, sub=''):
    return f'<div class="sec-head" data-reveal><p class="kick"><span class="badge sm" aria-hidden="true">3</span> {kick}</p><h2>{title}</h2>{f"<p class=sub>{sub}</p>" if sub else ""}</div>'

def journeys_html():
    out = ''
    for k, (ln, fig, fl, yy, h, a, w, z) in enumerate(JOURNEYS):
        out += f'''<article class="jr s-{ln}" data-reveal style="--d:{k*90}ms">
      <div class="jr-head"><div class="jr-fig"><b>{esc(T(*fig))}</b><span>{esc(T(*fl))}</span></div><div><p class="yr">{esc(T(*yy))}</p><h3>{esc(T(*h))}</h3></div></div>
      <ol class="jr-line">
        <li><span class="jr-dot" aria-hidden="true"></span><p class="jr-l">{T('الانطلاق', 'Boarding')}</p><p>{esc(T(*a))}</p></li>
        <li><span class="jr-dot" aria-hidden="true"></span><p class="jr-l">{T('في الطريق', 'On the way')}</p><p>{esc(T(*w))}</p></li>
        <li><span class="jr-dot end" aria-hidden="true"></span><p class="jr-l">{T('الوصول', 'Arrival')}</p><p>{esc(T(*z))}</p></li>
      </ol></article>'''
    return f'<div class="jrs">{out}</div>'

def page_home():
    cur = ''
    pre = '../' * (1 if LANG == 'en' else 0)
    title = T('مازن المغلوث · مدير الموارد البشرية · مترو الرياض الخط 3', 'Mazen AlMaghlouth · Human Resources Director · Riyadh Metro Line 3')
    desc = T('مازن المغلوث، مدير الموارد البشرية في تحالف ANM لمشروع مترو الرياض الخط 3، بخبرة 33 عامًا في الموارد البشرية والإدارة عبر الصناعة والسيارات والصحة والنفط والغاز والبنية التحتية.',
             'Mazen AlMaghlouth, Human Resources Director at the ANM Consortium for Riyadh Metro Line 3, with 33 years in HR and administration across industry, automotive, healthcare, oil & gas and infrastructure.')
    mini = ''.join(f'<span class="ms s-{s[1]}" style="--p:{k/(len(STATIONS)-1):.4f}"></span>' for k, s in enumerate(STATIONS))
    secs = ''.join(f'<li class="sec-chip s-{k}"><span class="sw" aria-hidden="true"></span>{esc(T(*v))}</li>' for k, v in SECTORS.items())
    strip = ''.join(f'''<li class="sst s-{s[1]}" data-reveal style="--d:{(k%4)*80}ms"><span class="sst-pin" aria-hidden="true"></span><p class="yr">{esc(T(*s[0]))}</p><h3>{esc(T(*s[3]) or T(*s[2]))}</h3><p class="sst-role">{esc(T(*s[2])) if T(*s[3]) else esc(T(*SECTORS[s[1]]))}</p><span class="sec-tag">{esc(T(*SECTORS[s[1]]))}</span></li>''' for k, s in enumerate(STATIONS))
    return head(cur, title, desc) + chrome_top(cur) + f'''
<main id="main">
<section class="hero">
  <div class="hero-in">
    <div class="hero-txt">
      <p class="kick" data-in style="--d:100ms"><span class="badge sm" aria-hidden="true">3</span> {T('مترو الرياض · الخط البرتقالي', 'Riyadh Metro · the Orange Line')}</p>
      <h1 data-in style="--d:220ms">{T('مازن المغلوث', 'Mazen AlMaghlouth')}</h1>
      <p class="role" data-in style="--d:320ms">{T('مدير الموارد البشرية · تحالف ANM', 'Human Resources Director · ANM Consortium')}</p>
      <p class="sub" data-in style="--d:420ms">{T('33 عامًا في الموارد البشرية والإدارة، من مصانع الأسمنت في الدمام إلى أكبر مشروع نقل في العاصمة.', '33 years in HR and administration, from a cement plant in Dammam to the capital’s largest transport project.')}</p>
      <div class="cta" data-in style="--d:520ms">
        <a class="btn or" href="#line">{T('اركب الخط من البداية', 'Ride the line from the start')} {icon('arrow','ico arr',20)}</a>
        <a class="btn ln" href="#ticket">{T('احجز مكالمة', 'Book a call')}</a>
      </div>
    </div>
    <figure class="doors" data-in style="--d:160ms">
      <div class="door-frame">
        <span class="door-lamp" aria-hidden="true"></span>
        <div class="door-bay">
          <img src="{pre}assets/mazen-480.webp" srcset="{pre}assets/mazen-480.webp 480w, {pre}assets/mazen-900.webp 614w" sizes="(max-width:700px) 66vw, 380px" width="480" height="672" alt="{T('صورة مازن المغلوث بالمشلح', 'Mazen AlMaghlouth in a bisht')}" fetchpriority="high">
          <span class="door d1" aria-hidden="true"></span><span class="door d2" aria-hidden="true"></span>
        </div>
      </div>
      <figcaption class="next-stop"><span class="ns-l">{T('المحطة التالية', 'Next station')}</span><b>{T('بيئة عمل أقوى', 'A stronger workplace')}</b></figcaption>
    </figure>
  </div>
  <div class="platform" aria-hidden="true"><span class="pf-edge"></span></div>
</section>

<section class="bento wrap" aria-label="{T('لمحة', 'At a glance')}">
  <div class="tile t-nums" data-reveal>
    <div class="n"><b class="num" data-count="33" style="--w:2ch">33</b><span>{T('عامًا من العمل', 'years of work')}</span></div>
    <div class="n"><b class="num" data-count="8" style="--w:1ch">8</b><span>{T('محطات', 'stations')}</span></div>
    <div class="n"><b class="num" data-count="5" style="--w:1ch">5</b><span>{T('قطاعات', 'sectors')}</span></div>
  </div>
  <a class="tile t-line" href="{rel(cur,'career/')}" data-reveal style="--d:80ms" data-live>
    <p class="t-k">{T('الخط كاملًا', 'The full line')}</p>
    <h2>{T('من أسمنت السعودية 1993 إلى مترو الرياض 2021', 'From Saudi Cement in 1993 to Riyadh Metro in 2021')}</h2>
    <div class="mini" aria-hidden="true"><span class="mt"></span>{mini}<span class="mtrain">{train_side()}</span></div>
    <ul class="sec-chips">{secs}</ul>
    <span class="t-go">{T('شاهد المحطات', 'See the stations')} {icon('arrow','ico arr',18)}</span>
  </a>
  <figure class="tile t-quote" data-reveal style="--d:160ms">
    {icon('award','ico big',30)}
    <blockquote><p>{T('تقدير من اللجنة الوطنية للجان العمالية على خدمته في مشروع الخط 3، أحد المعالم الوطنية المهمة.', 'Recognised by the National Committee for Labour Committees for his service on the Line 3 project, an important national landmark.')}</p></blockquote>
  </figure>
  <a class="tile t-areas" href="{rel(cur,'expertise/')}" data-reveal style="--d:120ms">
    <p class="t-k">{T('الخبرة', 'Expertise')}</p>
    <ul>{''.join(f'<li>{esc(T(*a))}</li>' for a in AREAS[:4])}</ul>
    <span class="t-go">{T('كل المجالات الثمانية', 'All eight areas')} {icon('arrow','ico arr',18)}</span>
  </a>
  <div class="tile t-edu" data-reveal style="--d:200ms">
    {icon('cap','ico big',30)}
    <p><b>{T('ماجستير إدارة الأعمال', 'MBA')}</b><br>{T('الجامعة الأمريكية في لندن · 2001', 'American University in London · 2001')}</p>
    <p><b>{T('الإدارة وعلم الاجتماع', 'Administration & Sociology')}</b><br>{T('جامعة الملك فيصل، الأحساء', 'King Faisal University, Al-Ahsa')}</p>
  </div>
</section>

<section class="hsec line-sec" id="line">
  <div class="wrap">{sec_title(T('خريطة الخط', 'Line map'), T('ثماني محطات في 33 عامًا', 'Eight stations in 33 years'), T('كل محطة قطاع مختلف. اسحب الخط أو افتح المسيرة كاملة.', 'Each station a different sector. Swipe along the line or open the full career.'))}</div>
  <div class="strip-wrap" data-live><span class="strip-rail" aria-hidden="true"></span><ol class="strip">{strip}</ol></div>
  <div class="strip-nav"><button type="button" class="prev" aria-label="{T('المحطة السابقة', 'Previous station')}">{icon('arrow','ico',20)}</button><button type="button" class="next" aria-label="{T('المحطة التالية', 'Next station')}">{icon('arrow','ico',20)}</button></div>
  <div class="wrap more-row"><a class="btn ln" href="{rel(cur,'career/')}">{T('المسيرة كاملة بالتفاصيل', 'The full career, in detail')} {icon('arrow','ico arr',20)}</a></div>
</section>

<section class="hsec journeys" id="journeys">
  <div class="wrap">{sec_title(T('رحلات مختارة', 'Selected journeys'), T('ثلاث رحلات من الانطلاق إلى الوصول', 'Three journeys, from boarding to arrival'), T('ماذا وجد في كل محطة، وماذا فعل، وأين وصل.', 'What he found at each station, what he did, and where it arrived.'))}{journeys_html()}</div>
</section>

<section class="hsec impact">
  <div class="wrap impact-in">
    <figure class="medal" data-reveal aria-hidden="true"><span class="medal-ribbon"></span><span class="medal-disc">{icon('award','ico',44)}</span></figure>
    <div data-reveal style="--d:120ms">
      <p class="kick"><span class="badge sm" aria-hidden="true">3</span> {T('الأثر', 'Impact')}</p>
      <h2>{T('تقدير وطني على الخط 3', 'National recognition on Line 3')}</h2>
      <p class="lead">{T('نال مازن تقدير اللجنة الوطنية للجان العمالية على خدمته في مشروع الخط 3، ونجاح تشغيل أحد أهم المعالم الوطنية.', 'Mazen was recognised by the National Committee for Labour Committees for his service on the Line 3 project and the successful operation of an important national landmark.')}</p>
      <p>{T('وقبلها شهادات تقدير في المستشفيات: اليوم العالمي للتمريض، وشهر التوعية بسرطان الثدي، والتحكيم في أسبوع المراقبة الدولي.', 'Earlier, certificates of appreciation in hospital work: International Nurses Day, Breast Cancer Awareness Month, and judging at the International Control Week.')}</p>
    </div>
  </div>
</section>

<section class="hsec">
  <div class="wrap">{sec_title(T('لوحة الرحلات', 'Departures board'), T('ثماني وجهات في الموارد البشرية', 'Eight destinations in HR'))}{board_html()}</div>
</section>

<section class="hsec how">
  <div class="wrap">{sec_title(T('طريقته', 'His way'), T('كيف يعمل', 'How he works'))}{how_html()}{certs_html()}</div>
</section>

<section class="hsec" id="ticket">
  <div class="wrap">{sec_title(T('شباك التذاكر', 'Ticket office'), T('تذكرة واحدة تكفي', 'One ticket is enough'))}{ticket_html(reveal=True)}</div>
</section>

<section class="hsec faqs"><div class="wrap narrow"><h2 data-reveal>{T('أسئلة سريعة', 'Quick answers')}</h2><div data-reveal>{faq_html()}</div></div></section>
</main>''' + chrome_bottom(cur)

def page_career():
    cur = 'career/'
    title = T('المسيرة · مازن المغلوث', 'Career · Mazen AlMaghlouth')
    desc = T('مسيرة مازن المغلوث في ثماني محطات منذ 1993: أسمنت السعودية، الجميح للسيارات، مستشفى بروكير الرعاية، مستشفى قوى الأمن، بتروفاك، سايبم، ومترو الرياض الخط 3.',
             'Mazen AlMaghlouth’s career in eight stations since 1993: Saudi Cement, Al Jomaih Automotive, Procare Riaya Hospital, Security Forces Hospital, Petrofac, Saipem and Riyadh Metro Line 3.')
    rows = ''
    for k, (yy, sec, role, org, place, pts) in enumerate(STATIONS):
        org_t = T(*org); place_t = T(*place)
        rows += f'''<li class="stn s-{sec}" data-reveal data-k="{k}">
  <span class="pin" aria-hidden="true"><span class="pn">{k+1}</span></span>
  <div class="stn-card">
    <p class="stn-meta"><span class="yr">{esc(T(*yy))}</span><span class="sec-tag">{esc(T(*SECTORS[sec]))}</span></p>
    <h2>{esc(T(*role))}</h2>
    {f'<p class="stn-org">{esc(org_t)}{(" · " + esc(place_t)) if place_t else ""}</p>' if org_t else ''}
    <ul>{''.join(f'<li>{esc(x)}</li>' for x in [T(a, e) for a, e in zip(pts[0], pts[1])])}</ul>
  </div>
</li>'''
    legend = ''.join(f'<li class="sec-chip s-{k}"><span class="sw" aria-hidden="true"></span>{esc(T(*v))}</li>' for k, v in SECTORS.items())
    return head(cur, title, desc) + chrome_top(cur) + f'''
<main id="main" class="page">
  <section class="page-head wrap">
    <p class="kick" data-in style="--d:80ms"><span class="badge sm" aria-hidden="true">3</span> {T('خريطة الخط', 'Line map')}</p>
    <h1 data-in style="--d:180ms">{T('ثماني محطات، خط واحد', 'Eight stations, one line')}</h1>
    <p class="sub" data-in style="--d:280ms">{T('كل محطة قطاع مختلف، والراكب واحد: الناس الذين يعمل معهم.', 'Each station a different sector; the passengers are the same: the people he works with.')}</p>
    <ul class="sec-chips" data-in style="--d:360ms">{legend}</ul>
  </section>
  <section class="route wrap" data-live>
    <div class="route-side" aria-hidden="true"><div class="now"><p class="now-k">{T('أنت الآن في', 'You are at')}</p><p class="now-yr">1993</p><p class="now-org">{T('شركة أسمنت السعودية', 'Saudi Cement Company')}</p></div></div>
    <ol class="stations"><span class="rail" aria-hidden="true"><span class="rail-fill"></span><span class="rtrain">{train_front()}</span></span>{rows}</ol>
  </section>
  <section class="wrap next-cta" data-reveal><a class="btn or" href="{rel(cur,'expertise/')}">{T('المحطة التالية: الخبرة', 'Next station: expertise')} {icon('arrow','ico arr',20)}</a></section>
</main>''' + chrome_bottom(cur)

def page_expertise():
    cur = 'expertise/'
    title = T('الخبرة · مازن المغلوث', 'Expertise · Mazen AlMaghlouth')
    desc = T('مجالات خبرة مازن المغلوث في الموارد البشرية: القيادة الاستراتيجية، والتطوير المؤسسي، والتعاقب الوظيفي، وإدارة الأداء، والسياسات والامتثال، وإدارة التغيير.',
             'Mazen AlMaghlouth’s HR expertise: strategic leadership, organisational development, succession planning, performance management, policy and compliance, and change management.')
    return head(cur, title, desc) + chrome_top(cur) + f'''
<main id="main" class="page">
  <section class="page-head wrap">
    <p class="kick" data-in style="--d:80ms"><span class="badge sm" aria-hidden="true">3</span> {T('لوحة الرحلات', 'Departures board')}</p>
    <h1 data-in style="--d:180ms">{T('ثماني وجهات في الموارد البشرية', 'Eight destinations in HR')}</h1>
    <p class="sub" data-in style="--d:280ms">{T('بعضها في كل يوم عمل، وكلها في مسيرته.', 'Some every working day; all of them across his career.')}</p>
  </section>
  <section class="wrap">{board_html()}</section>
  <section class="wrap how"><h2 data-reveal>{T('كيف يعمل', 'How he works')}</h2>{how_html()}{certs_html()}</section>
  <section class="wrap next-cta" data-reveal><a class="btn or" href="{rel(cur,'contact/')}">{T('المحطة الأخيرة: تواصل', 'Last station: contact')} {icon('arrow','ico arr',20)}</a></section>
</main>''' + chrome_bottom(cur)

def page_contact():
    cur = 'contact/'
    title = T('تواصل · مازن المغلوث', 'Contact · Mazen AlMaghlouth')
    desc = T('تواصل مع مازن المغلوث، مدير الموارد البشرية في تحالف ANM لمشروع مترو الرياض الخط 3.', 'Contact Mazen AlMaghlouth, Human Resources Director at the ANM Consortium for Riyadh Metro Line 3.')
    return head(cur, title, desc) + chrome_top(cur) + f'''
<main id="main" class="page">
  <section class="page-head wrap">
    <p class="kick" data-in style="--d:80ms"><span class="badge sm" aria-hidden="true">3</span> {T('شباك التذاكر', 'Ticket office')}</p>
    <h1 data-in style="--d:180ms">{T('تذكرة واحدة تكفي', 'One ticket is enough')}</h1>
  </section>
  <section class="wrap">{ticket_html(here=True)}</section>
  <section class="wrap narrow faqs"><h2 data-reveal>{T('أسئلة سريعة', 'Quick answers')}</h2><div data-reveal>{faq_html()}</div></section>
</main>''' + chrome_bottom(cur)


def run(lang):
    global LANG
    LANG = lang
    return {'': page_home(), 'career/': page_career(), 'expertise/': page_expertise(), 'contact/': page_contact()}


def build():
    if os.path.isdir(OUT):
        for f in os.listdir(OUT):
            if f == '.git': continue
            p = os.path.join(OUT, f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    A = OUT + '/assets'; os.makedirs(A, exist_ok=True)
    fcss = fonts(A, [('el-messiri', [600, 700], ['arabic', 'latin']), ('cairo', [400, 600, 700], ['arabic']), ('outfit', [400, 500, 600], ['latin'])])
    open(A + '/style.css', 'w', encoding='utf8').write(fcss + '\n' + open(os.path.join(SRC, 'style.css'), encoding='utf8').read())
    open(A + '/site.js', 'w', encoding='utf8').write(CORE_JS + '\n' + open(os.path.join(SRC, 'site.js'), encoding='utf8').read())
    photo('/home/claude/sites/assets_raw/mazen.jpg', A, 'mazen', sizes=(480, 900), crop=(0, 40, 614, 900))
    og_image(A + '/og.jpg', '/home/claude/sites/assets_raw/mazen.jpg', 'Mazen AlMaghlouth', ['Human Resources Director', 'Riyadh Metro Line 3 · 33 years'], '#1f2a33', '#f8f5f0', '#e0762f', '/home/claude/fonts/ttf/outfit-600.ttf', crop=(0, 40, 614, 700))
    open(A + '/favicon.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1f2a33"/><circle cx="32" cy="32" r="18" fill="#e0762f"/><text x="32" y="41" text-anchor="middle" font-family="Arial" font-weight="700" font-size="24" fill="#fff">3</text></svg>')
    for lang, root in (('ar', OUT), ('en', OUT + '/en')):
        pages = run(lang)
        for p, html_ in pages.items():
            os.makedirs(os.path.join(root, p), exist_ok=True)
            open(os.path.join(root, p, 'index.html'), 'w', encoding='utf8').write(html_)
    open(OUT + '/404.html', 'w', encoding='utf8').write(f'<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>المحطة غير موجودة</title><style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#1f2a33;color:#f8f5f0;font:18px/1.8 system-ui;text-align:center;padding:24px}}a{{color:#f39a5a;text-decoration:none;font-weight:700}}</style><div><p style="font-size:44px;margin:0">404</p><p>هذه المحطة ليست على الخط.<br>This station is not on the line.</p><p><a href="{BASE}">العودة للرئيسية · Home</a></p></div></html>')
    open(OUT + '/robots.txt', 'w').write(robots(BASE))
    open(OUT + '/sitemap.xml', 'w').write(sitemap(BASE, [p for p, _ in PAGES] + ['en/' + p for p, _ in PAGES]))
    open(OUT + '/.nojekyll', 'w').write('')
    global LANG; LANG = 'en'
    llms = f'''# Mazen AlMaghlouth (مازن المغلوث)

> Human Resources Director at the ANM Consortium (Webuild, Larsen & Toubro, Nesma & Partners) for the Riyadh Metro Project, Line 3, since December 2021. 33 years in HR, administration and procurement across industry, automotive, healthcare, oil & gas and infrastructure. Riyadh, Saudi Arabia.

- العربية: {BASE}
- English: {BASE}en/
- Career: {BASE}en/career/
- Expertise: {BASE}en/expertise/
- LinkedIn: {LINKEDIN}

## Career (8 stations)
''' + '\n'.join(f'- {s[0][1]} · {SECTORS[s[1]][1]}: {s[2][1]}' + (f', {s[3][1]}' if s[3][1] else '') + '. ' + ' '.join(s[5][1]) for s in STATIONS) + '''

## Expertise
''' + '\n'.join(f'- {a[1]}' for a in AREAS) + '''

## Education
- MBA, American University in London, 2001
- Administration & Sociology, King Faisal University, Al-Ahsa (1986–1993)
- Strategy Development and Execution Certification, MILE (HRDF), 2015
- Certificate in Strategic Thinking and Planning, Innesskirk Global, UAE, 2013
'''
    open(OUT + '/llms.txt', 'w', encoding='utf8').write(llms)
    open(OUT + '/llms-full.txt', 'w', encoding='utf8').write(llms)
    os.makedirs(OUT + '/source', exist_ok=True)
    for f in ('build.py', 'style.css', 'site.js'):
        shutil.copy(os.path.join(SRC, f), OUT + '/source/' + f)
    shutil.copy('/home/claude/sites/lib/common.py', OUT + '/source/common.py')
    if os.path.exists(os.path.join(SRC, 'README.md')): shutil.copy(os.path.join(SRC, 'README.md'), OUT + '/README.md')
    print('built', OUT)


if __name__ == '__main__':
    build()
