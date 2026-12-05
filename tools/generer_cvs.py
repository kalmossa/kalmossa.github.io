"""Génère une version du CV par famille de postes, à partir de cv.html.

Usage : py tools/generer_cvs.py
Sortie : C:/Users/elias/Downloads/CV-Elias-Lallouet/CV-Elias-Lallouet-<poste>.pdf
"""
import os
import re
import subprocess
import sys

import fitz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.expanduser('~'), 'Downloads', 'CV-Elias-Lallouet')
BROWSERS = [r'C:\Program Files\Google\Chrome\Application\chrome.exe',
            r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe']

DEVOPS = 'Git, GitHub, GitHub Actions, CI/CD, Docker, AWS, Render, Linux, pytest'
BDD = 'PostgreSQL, MongoDB, NoSQL, Supabase, SQLAlchemy'

VARIANTS = [
    {
        'file': 'Developpeur-Backend',
        'title': 'Développeur Back-end',
        'profil': """Développeur back-end, diplômé d'un Bachelier en Informatique (Bac+3) avec mention.
        Je développe des API REST avec Flask et FastAPI, des bases de données PostgreSQL et des services testés avec
        pytest et livrés avec Docker. Sur RoundZero, l'API Flask sert un modèle de prédiction de combats de MMA entraîné
        sur plus de 300 000 combats, avec comptes utilisateurs et abonnements. Je recherche un poste de développeur
        back-end.""",
        'skills': [
            ('Langages', 'Python, SQL, JavaScript, TypeScript, Java'),
            ('Back-end &amp; API', 'Flask, FastAPI, Django, Node.js, Express, API REST, Swagger, JWT, POO'),
            ('Bases de données', BDD),
            ('DevOps &amp; Outils', DEVOPS),
            ('Data &amp; IA', 'NumPy, Pandas, SciPy, scikit-learn, LightGBM'),
            ('Front-end', 'Vue.js, Tailwind CSS, Vite, HTML/CSS'),
        ],
        'projects': ['roundzero', 'thermal', 'netflix'],
    },
    {
        'file': 'Developpeur-Full-Stack',
        'title': 'Développeur Full-Stack',
        'profil': """Développeur full-stack diplômé d'un Bachelier en Informatique (Bac+3) avec mention. Je travaille sur
        toute la chaîne : interfaces en JavaScript et Vue.js, API en Python (Flask, FastAPI) ou Node.js, bases PostgreSQL
        et MongoDB, déploiement avec Docker. J'ai conçu et mis en ligne RoundZero, une plateforme MMA avec comptes
        utilisateurs, abonnements et un modèle qui prédit le résultat des combats. Je recherche un poste de développeur
        full-stack.""",
        'skills': [
            ('Langages', 'JavaScript, TypeScript, Python, SQL, HTML/CSS, Java'),
            ('Front-end', 'Vue.js, Tailwind CSS, Vite, Chart.js'),
            ('Back-end', 'Node.js, Express, Flask, FastAPI, Django, API REST, Swagger, JWT, POO'),
            ('Bases de données', BDD),
            ('DevOps &amp; Outils', DEVOPS),
            ('Data &amp; IA', 'NumPy, Pandas, scikit-learn, TensorFlow, PyTorch, LLM, RAG'),
        ],
        'projects': ['roundzero', 'netflix', 'thermal'],
    },
    {
        'file': 'Software-Engineer',
        'title': 'Software Engineer',
        'profil': """Software engineer diplômé d'un Bachelier en Informatique (Bac+3) avec mention. Je conçois des
        logiciels complets en Python, en soignant l'architecture, les tests automatisés et les performances. Sur RoundZero,
        j'ai construit un moteur de prédiction de combats de MMA, son API et la plateforme autour ; sur
        thermal-fem-visualizer, un solveur numérique en Python testé en intégration continue. Je recherche un poste de
        software engineer.""",
        'skills': [
            ('Langages', 'Python, TypeScript, JavaScript, SQL, Java'),
            ('Back-end &amp; API', 'Flask, FastAPI, Django, Node.js, Express, API REST, Swagger, JWT, POO'),
            ('Bases de données', BDD),
            ('DevOps &amp; Outils', 'Git, GitHub, GitHub Actions, CI/CD, Docker, AWS, Render, Linux, pytest, Selenium, Playwright'),
            ('Data &amp; IA', 'NumPy, Pandas, SciPy, scikit-learn, LightGBM, LLM, RAG'),
            ('Front-end', 'Vue.js, Tailwind CSS, Vite, HTML/CSS'),
        ],
        'projects': ['roundzero', 'thermal', 'netflix'],
    },
    {
        'file': 'Ingenieur-Etudes-Developpement',
        'title': 'Ingénieur études et développement',
        'profil': """Diplômé d'un Bachelier en Informatique de Gestion (Bac+3) avec mention, je suis à l'aise sur tout le
        cycle d'un projet : recueil du besoin, analyse fonctionnelle et UML, développement, tests et mise en production, en
        méthode agile (Scrum, Kanban). Je développe en Python, Java, JavaScript, TypeScript et SQL. J'ai conçu et mis en
        ligne RoundZero, une plateforme MMA dont le cœur est un modèle qui prédit le résultat des combats. Je recherche un
        poste d'ingénieur études et développement.""",
        'skills': [
            ('Langages', 'Python, Java, JavaScript, TypeScript, SQL, HTML/CSS'),
            ('Back-end', 'Flask, FastAPI, Django, Node.js, Express, API REST, Swagger, JWT, POO'),
            ('Front-end', 'Vue.js, Tailwind CSS, Vite, Chart.js'),
            ('Bases de données', BDD),
            ('DevOps &amp; Outils', 'Git, GitHub, GitHub Actions, CI/CD, Docker, AWS, Render, Linux, pytest, Selenium'),
            ('Conception', 'Analyse fonctionnelle, UML, Merise, Scrum, Kanban'),
        ],
        'projects': ['roundzero', 'netflix', 'thermal'],
    },
    {
        'file': 'Data-Scientist',
        'title': 'Data Scientist · Machine Learning',
        'profil': """Diplômé d'un Bachelier en Informatique (Bac+3) avec mention, je travaille sur la donnée et les modèles
        prédictifs en Python. Sur RoundZero, j'ai collecté et nettoyé plus de 300 000 combats de MMA, construit un système
        de classement Elo et développé du gradient boosting en NumPy pour prédire le vainqueur, la méthode et le round,
        puis mis le modèle en production derrière une API. Je recherche un poste de data scientist ou de développeur data.""",
        'skills': [
            ('Data &amp; ML', 'Python, NumPy, Pandas, SciPy, scikit-learn, LightGBM, gradient boosting, feature engineering'),
            ('Deep learning &amp; IA', 'TensorFlow, PyTorch, LLM, RAG'),
            ('Visualisation', 'Power BI, Matplotlib, Chart.js, Jupyter'),
            ('Bases de données', 'SQL, ' + BDD),
            ('Mise en production', 'Flask, FastAPI, API REST, Docker, AWS, CI/CD'),
            ('Outils', 'Git, GitHub, GitHub Actions, Linux, pytest'),
            ('Autres langages', 'JavaScript, TypeScript, Java, POO'),
        ],
        'projects': ['roundzero', 'thermal', 'netflix'],
    },
    {
        'file': 'AI-Engineer',
        'title': 'AI Engineer · Machine Learning',
        'profil': """AI engineer junior, diplômé d'un Bachelier en Informatique (Bac+3) avec
        mention. Pendant mon stage chez Elavi, j'ai travaillé sur des agents IA conversationnels qui répondent aux clients.
        Sur RoundZero, j'ai développé un modèle de machine learning qui prédit le résultat des combats de MMA et je l'ai
        intégré dans une application en production, servi par une API Flask. Je recherche un poste d'AI engineer ou
        de machine learning engineer.""",
        'skills': [
            ('Langages', 'Python, JavaScript, TypeScript, SQL, Java'),
            ('IA', 'Agents IA, LLM, RAG, prompt engineering'),
            ('Machine learning', 'NumPy, Pandas, scikit-learn, LightGBM, gradient boosting, feature engineering, TensorFlow, PyTorch'),
            ('Back-end &amp; API', 'FastAPI, Flask, Django, Node.js, Express, API REST, Swagger, JWT, POO'),
            ('Bases de données', BDD),
            ('DevOps &amp; Outils', DEVOPS + ', Jupyter'),
            ('Front-end', 'Vue.js, Tailwind CSS, Vite, Chart.js'),
        ],
        'projects': ['roundzero', 'thermal', 'netflix'],
    },
    {
        'file': 'QA-Test-Automation-Engineer',
        'title': 'QA Engineer · Automatisation des tests',
        'profil': """Diplômé d'un Bachelier en Informatique (Bac+3) avec mention, j'attache beaucoup d'importance à la
        fiabilité du code. Sur mes projets, j'écris des tests automatisés avec pytest et je les fais tourner en intégration
        continue avec GitHub Actions : 144 tests sur thermal-fem-visualizer, environ 1 300 sur RoundZero. Comme développeur,
        je comprends les applications que je teste, de l'API à l'interface. Je recherche un poste de QA engineer ou de test
        automation engineer.""",
        'skills': [
            ('Tests &amp; qualité', 'Selenium, Playwright, pytest, tests unitaires et d\'intégration, GitHub Actions, CI/CD'),
            ('Langages', 'Python, JavaScript, TypeScript, SQL, Java'),
            ('Back-end &amp; API', 'Flask, FastAPI, Node.js, Express, API REST, Swagger, POO'),
            ('Bases de données', BDD),
            ('DevOps &amp; Outils', 'Git, GitHub, Docker, AWS, Render, Linux'),
            ('Front-end', 'Vue.js, Tailwind CSS, Vite'),
        ],
        'projects': ['thermal', 'roundzero', 'netflix'],
        'replace': [
            ('testé avec pytest et GitHub Actions', 'couvert par 144 tests pytest lancés à chaque modification par GitHub Actions'),
        ],
    },
]


def block(s, tag):
    m = re.search(rf'<!--{tag}-->(.*?)<!--/{tag}-->', s, re.S)
    return m


def build(master, v):
    s = master
    s = re.sub(r'<!--TITLE-->.*?<!--/TITLE-->', '<!--TITLE-->' + v['title'] + '<!--/TITLE-->', s, flags=re.S)
    s = re.sub(r'<!--PROFIL-->.*?<!--/PROFIL-->', '<!--PROFIL-->\n        ' + v['profil'] + '\n      <!--/PROFIL-->', s, flags=re.S)
    if v.get('skills'):
        rows = '\n'.join(f'        <b>{k}</b><span>{val}</span>' for k, val in v['skills'])
        s = re.sub(r'<!--SKILLS-->.*?<!--/SKILLS-->', '<!--SKILLS-->\n' + rows + '\n      <!--/SKILLS-->', s, flags=re.S)
    projects = {name: block(s, f'P:{name}').group(0) for name in ('roundzero', 'thermal', 'netflix')}
    first = min(block(s, f'P:{n}').start() for n in projects)
    last = max(block(s, f'P:{n}').end() for n in projects)
    s = s[:first] + '\n      '.join(projects[n] for n in v['projects']) + s[last:]
    for a, b in v.get('replace', []):
        assert a in s, a
        s = s.replace(a, b)
    s = s.replace('<title>CV — Elias Lallouet, Développeur Full-Stack · Data &amp; IA</title>',
                  f'<title>CV — Elias Lallouet, {v["title"]}</title>')
    return s


def main():
    os.makedirs(OUT, exist_ok=True)
    master = open(os.path.join(ROOT, 'cv.html'), encoding='utf-8').read()
    linkedin = master.replace('<b>Agent événementiel polyvalent</b> <span>· Mogador, Roubaix</span>',
                              '<b>Agent événementiel polyvalent</b> <span>· Lille</span>')
    assert linkedin != master
    jobs = ([{'file': None, 'html': master}, {'file': 'LinkedIn', 'html': linkedin}]
            + [{'file': v['file'], 'html': build(master, v)} for v in VARIANTS])
    tmp = os.path.join(ROOT, '_cv-variante.html')
    profile = os.path.join(os.environ.get('TEMP', ROOT), 'cv-pdf-profile')
    ok = True
    for job in jobs:
        open(tmp, 'w', encoding='utf-8').write(job['html'])
        name = 'CV-Elias-Lallouet' + (f'-{job["file"]}' if job['file'] else '')
        pdf = os.path.join(OUT, name + '.pdf')
        if os.path.exists(pdf):
            os.remove(pdf)
        subprocess.run([next(b for b in BROWSERS if os.path.exists(b)), '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                        '--virtual-time-budget=8000', f'--user-data-dir={profile}',
                        f'--print-to-pdf={pdf}', 'file:///' + tmp.replace('\\', '/')],
                       capture_output=True)
        pages = fitz.open(pdf).page_count
        print(f'{"OK " if pages == 1 else "!! "} {pages} page(s)  {pdf}')
        ok &= pages == 1
    os.remove(tmp)
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
