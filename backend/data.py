"""
Данные портфолио. Сгенерировано из frontend/src/api/mocks.ts (ветка main).

Ключи в camelCase, как в JSON API: модели CamelModel принимают их через алиасы.
Проекты хранятся в форме ProjectRecord: без hasDetail, с detail = {...} или None.
Скрипты seed*.py записывают эти данные в базу.
"""

PROFILE = {'name': {'ru': 'Игорь Сметанин', 'en': 'Igor Smetanin'},
 'headline': 'Software Engineer (React, TypeScript, Node.js)',
 'status': 'Open to work',
 'location': {'ru': 'Москва, Россия', 'en': 'Moscow, Russia'},
 'primaryStack': 'React · TypeScript',
 'secondaryStack': 'Next.js / Node.js / NestJS',
 'about': {'ru': 'Software Engineer с 6+ годами опыта в продуктовой разработке: FinTech, SaaS, '
                 'e-commerce, IoT. Проектирую интерфейсы на React и TypeScript, микрофронтенды и '
                 'UI-библиотеки, разрабатывал backend на NestJS и PostgreSQL. Фокус: '
                 'производительность, real-time-функциональность и тестирование. Помимо работы '
                 'пишу бэкенд на Python и держу домашний сервер на Raspberry Pi 5.',
           'en': 'Software Engineer with 6+ years of experience in product development: FinTech, '
                 'SaaS, e-commerce, IoT. I design React and TypeScript interfaces, micro-frontends '
                 'and UI libraries, and have built a NestJS and PostgreSQL backend. Focus: '
                 'performance, real-time features and testing. Outside work I write Python '
                 'backends and run a home server on a Raspberry Pi 5.'},
 'resumeUrl': {'ru': '/resume.pdf', 'en': '/resume.pdf'},
 'contacts': [{'id': 'email',
               'label': 'Email',
               'value': 'nidken250@gmail.com',
               'href': 'mailto:nidken250@gmail.com'},
              {'id': 'telegram',
               'label': 'Telegram',
               'value': '@FrontendIgor',
               'href': 'https://t.me/FrontendIgor'},
              {'id': 'github',
               'label': 'GitHub',
               'value': 'Hal-Otacon-Emmerich',
               'href': 'https://github.com/Hal-Otacon-Emmerich'},
              {'id': 'linkedin',
               'label': 'LinkedIn',
               'value': 'igor-smetanin',
               'href': 'https://www.linkedin.com/in/igor-smetanin-77996b171/'}]}

PROJECTS = [{'slug': 'portfolio',
  'code': 'PRJ-01',
  'number': '01',
  'status': {'ru': 'В разработке', 'en': 'In progress'},
  'variant': 'light',
  'title': {'ru': 'Этот сайт-портфолио', 'en': 'This portfolio site'},
  'summary': {'ru': 'Фронтенд и API в одном репозитории, деплой из GitHub на Vercel.',
              'en': 'Frontend and API in one repository, deployed from GitHub to Vercel.'},
  'specs': [{'label': 'Front', 'value': 'React'},
            {'label': 'Back', 'value': 'FastAPI'},
            {'label': 'Deploy', 'value': 'Vercel'}],
  'links': [{'kind': 'github', 'href': 'https://github.com/Hal-Otacon-Emmerich/portfolio'}],
  'detail': {'manualTitle': ['PORTFOLIO', 'MANUAL'],
             'alias': ['REACT', 'FASTAPI', 'VERCEL'],
             'drawingTitle': 'Deploy view 1',
             'chain': [{'id': 'N-00', 'label': {'ru': 'Браузер', 'en': 'Browser'}},
                       {'id': 'N-01', 'label': 'GitHub — main'},
                       {'id': 'N-02', 'label': 'Vercel — build & host', 'emphasis': True}],
             'modules': [{'id': 'S-01', 'category': 'Frontend', 'name': 'React + Vite'},
                         {'id': 'S-02', 'category': 'Backend', 'name': 'FastAPI'},
                         {'id': 'S-03', 'category': 'i18n', 'name': 'RU / EN'},
                         {'id': 'S-04',
                          'category': {'ru': 'Данные', 'en': 'Data'},
                          'name': 'REST / JSON'}],
             'specCode': 'PX-01.1',
             'specTitle': ['PORTFOLIO', 'SPEC SHEET'],
             'spec': [{'label': 'Status', 'value': {'ru': 'В разработке', 'en': 'In progress'}},
                      {'label': 'Front', 'value': 'React + TypeScript'},
                      {'label': 'Back', 'value': 'FastAPI'},
                      {'label': 'Deploy', 'value': 'Vercel'}],
             'challenge': '',
             'repoUrl': 'https://github.com/Hal-Otacon-Emmerich/portfolio',
             'repoLabel': {'ru': 'Код на GitHub', 'en': 'Code on GitHub'}}},
 {'slug': 'homelab',
  'code': 'PRJ-02',
  'number': '02',
  'status': 'Active',
  'variant': 'dark',
  'title': {'ru': 'Homelab на Raspberry Pi 5', 'en': 'Homelab on Raspberry Pi 5'},
  'summary': {'ru': 'Домашний сервер за роутером Keenetic Giga: видео, музыка, заметки — всё своё.',
              'en': 'A home server behind a Keenetic Giga router: video, music, notes — all '
                    'self-hosted.'},
  'specs': [{'label': 'Host', 'value': 'Raspberry Pi 5'},
            {'label': 'Services', 'value': 'Jellyfin, Navidrome, Lidarr, slskd, TorrServer'},
            {'label': 'Sync', 'value': 'Obsidian'}],
  'links': [],
  'detail': {'manualTitle': ['HOMELAB', 'MANUAL'],
             'alias': ['SELF-HOSTED', 'CORE', 'RASPBERRY PI 5'],
             'drawingTitle': 'Network view 1',
             'chain': [{'id': 'N-00', 'label': 'Internet'},
                       {'id': 'N-01', 'label': 'Router — Keenetic Giga'},
                       {'id': 'N-02', 'label': 'Host — Raspberry Pi 5', 'emphasis': True}],
             'modules': [{'id': 'S-01',
                          'category': {'ru': 'Видео', 'en': 'Video'},
                          'name': 'Jellyfin'},
                         {'id': 'S-02',
                          'category': {'ru': 'Музыка', 'en': 'Music'},
                          'name': 'Navidrome'},
                         {'id': 'S-03',
                          'category': {'ru': 'Библиотека', 'en': 'Library'},
                          'name': 'Lidarr + slskd'},
                         {'id': 'S-04',
                          'category': {'ru': 'Стриминг', 'en': 'Streaming'},
                          'name': 'TorrServer'},
                         {'id': 'S-05',
                          'category': {'ru': 'Заметки', 'en': 'Notes'},
                          'name': 'Obsidian sync'}],
             'specCode': 'PX-02.1',
             'specTitle': ['HOMELAB', 'SPEC SHEET'],
             'spec': [{'label': 'Status', 'value': 'Active'},
                      {'label': 'Host', 'value': 'Raspberry Pi 5'},
                      {'label': 'Network', 'value': 'Keenetic Giga'},
                      {'label': 'Services', 'value': '05'}],
             'challenge': {'ru': 'Сложнее всего было разобраться, как всё это работает и '
                                 'настраивается.',
                           'en': 'The hardest part was figuring out how it all works and how to '
                                 'configure it.'},
             'repoLabel': {'ru': 'Конфиги на GitHub', 'en': 'Configs on GitHub'}}},
 {'slug': 'sleep-timer',
  'code': 'PRJ-03',
  'number': '03',
  'status': {'ru': 'Опубликован', 'en': 'Published'},
  'variant': 'light',
  'title': {'ru': 'Sleep Timer для Noctalia Shell', 'en': 'Sleep Timer for Noctalia Shell'},
  'summary': {'ru': 'Мой контрибьюшн в open source: плагин для оболочки рабочего стола Noctalia, '
                    'который выключает компьютер через заданное время. Принят в каталог плагинов '
                    'сообщества.',
              'en': 'My open-source contribution: a plugin for the Noctalia desktop shell that '
                    'shuts the computer down after a set time. Accepted into the community plugin '
                    'catalog.'},
  'specs': [{'label': 'Lang', 'value': 'Luau, Python'},
            {'label': 'System', 'value': 'Linux, systemd'},
            {'label': 'Version', 'value': '2.3.2'}],
  'links': [{'kind': 'github',
             'href': 'https://github.com/Hal-Otacon-Emmerich/noctalia-sleep-timer'},
            {'kind': 'demo', 'href': 'https://noctalia.dev/plugins/community/sleep_timer'}],
  'detail': {'manualTitle': ['SLEEP TIMER', 'MANUAL'],
             'alias': ['OPEN SOURCE', 'NOCTALIA', 'PLUGIN'],
             'drawingTitle': 'Plugin view 1',
             'chain': [{'id': 'N-00', 'label': 'Noctalia Shell'},
                       {'id': 'N-01', 'label': 'Sleep Timer — Luau', 'emphasis': True},
                       {'id': 'N-02', 'label': 'systemd user timer'}],
             'modules': [{'id': 'S-01',
                          'category': {'ru': 'Виджет', 'en': 'Widget'},
                          'name': 'Bar dial'},
                         {'id': 'S-02',
                          'category': {'ru': 'Панель', 'en': 'Panel'},
                          'name': 'Draggable dial'},
                         {'id': 'S-03',
                          'category': {'ru': 'Плитка', 'en': 'Tile'},
                          'name': 'Control Center'},
                         {'id': 'S-04',
                          'category': {'ru': 'Жесты', 'en': 'Pointer'},
                          'name': 'Python companion'}],
             'specCode': 'PX-03.1',
             'specTitle': ['SLEEP TIMER', 'SPEC SHEET'],
             'spec': [{'label': 'Status', 'value': {'ru': 'Опубликован', 'en': 'Published'}},
                      {'label': 'Type',
                       'value': {'ru': 'Контрибьюшн в open source',
                                 'en': 'Open-source contribution'}},
                      {'label': 'Stack', 'value': 'Luau, Python, systemd'},
                      {'label': 'License', 'value': 'MIT'}],
             'challenge': {'ru': 'Обычные элементы панели Noctalia не сообщают о перетаскивании. '
                                 'Чтобы ручку циферблата можно было крутить мышью, я написал '
                                 'процесс-компаньон на Python: он отдаёт прозрачный пиксель через '
                                 'Unix-сокет, а плагин получает события указателя.',
                           'en': 'Regular Noctalia panel controls do not report dragging. To make '
                                 'the dial knob draggable, I wrote a Python companion process that '
                                 'serves a transparent pixel over a Unix socket, which gives the '
                                 'plugin pointer events.'},
             'repoUrl': 'https://github.com/Hal-Otacon-Emmerich/noctalia-sleep-timer',
             'repoLabel': {'ru': 'Код на GitHub', 'en': 'Code on GitHub'}}}]

STACK = [{'id': 'A1',
  'category': 'Frontend',
  'lines': ['React · Next.js', 'TypeScript', 'Redux Toolkit', 'TanStack Query']},
 {'id': 'A2',
  'category': 'Backend',
  'lines': ['Node.js · NestJS', 'GraphQL · REST', 'PostgreSQL', 'Python · FastAPI']},
 {'id': 'A3',
  'category': 'UI / Testing',
  'lines': ['MUI · Ant Design', 'Storybook', 'Jest · RTL', 'Cypress']},
 {'id': 'A4',
  'category': 'Infra',
  'lines': ['Docker · CI/CD', 'AWS S3', 'Webpack', 'Grafana · Loki']}]

EXPERIENCE = [{'id': 'E-001',
  'period': {'ru': '08.2021 — сейчас', 'en': '08.2021 — now'},
  'role': {'ru': 'Front-end разработчик', 'en': 'Front-end Developer'},
  'company': 'Orion Innovation',
  'summary': {'ru': '3 микрофронтенда для финтеха, UI-библиотека из 50+ компонентов, покрытие '
                    'тестами с 40% до 85%',
              'en': '3 fintech micro-frontends, a UI library of 50+ components, test coverage from '
                    '40% to 85%'},
  'pitch': {'ru': 'Международная IT-компания. Разрабатываю интерфейсы на React и TypeScript для '
                  'финтех-, IoT- и e-commerce-продуктов.',
            'en': 'An international IT company. I build React and TypeScript interfaces for '
                  'fintech, IoT and e-commerce products.'},
  'facts': [{'label': {'ru': 'Компания', 'en': 'Company'}, 'value': 'Orion Innovation'},
            {'label': {'ru': 'Сфера', 'en': 'Domain'},
             'value': {'ru': 'Финтех / IoT / e-commerce', 'en': 'Fintech / IoT / e-commerce'}},
            {'label': {'ru': 'Период', 'en': 'Period'},
             'value': {'ru': '08.2021 — сейчас', 'en': '08.2021 — now'}},
            {'label': {'ru': 'Город', 'en': 'Location'},
             'value': {'ru': 'Нижний Новгород / Белград', 'en': 'Nizhny Novgorod / Belgrade'}}],
  'stack': ['React',
            'TypeScript',
            'Redux',
            'WebSocket',
            'AG Grid',
            'Recharts',
            'Jest',
            'Cypress',
            'NestJS',
            'PostgreSQL',
            'AWS S3',
            'Grafana'],
  'metrics': [{'id': 'M-01',
               'value': '85%',
               'label': {'ru': 'покрытие тестами, было 40%', 'en': 'test coverage, up from 40%'}},
              {'id': 'M-02',
               'value': '−60%',
               'label': {'ru': 'багов в продакшене', 'en': 'production bugs'}},
              {'id': 'M-03',
               'value': '50+',
               'label': {'ru': 'компонентов в UI-библиотеке', 'en': 'UI library components'}}],
  'task': {'ru': 'Развивать финтех-платформу так, чтобы команды продукта работали независимо друг '
                 'от друга, а новые интерфейсы трёх продуктов собирались из общих решений.',
           'en': 'Grow a fintech platform so that product teams can work independently, and new '
                 'interfaces across three products are built from shared solutions.'},
  'done': [{'ru': 'Разработал и развиваю 3 микрофронтенда на React, Redux и TypeScript.',
            'en': 'Developed and maintain 3 micro-frontends with React, Redux and TypeScript.'},
           {'ru': 'Спроектировал UI-библиотеку из 50+ компонентов для трёх продуктов.',
            'en': 'Designed a UI library of 50+ components shared across three products.'},
           {'ru': 'Реализовал управление IoT-устройствами в реальном времени через WebSocket.',
            'en': 'Built real-time IoT device management over WebSocket.'},
           {'ru': 'Повысил покрытие тестами с 40% до 85% (Jest, Cypress): багов в продакшене стало '
                  'на 60% меньше.',
            'en': 'Raised test coverage from 40% to 85% (Jest, Cypress), cutting production bugs '
                  'by 60%.'},
           {'ru': 'Оптимизировал рендеринг и время загрузки e-commerce приложения.',
            'en': 'Optimized rendering and load time of an e-commerce application.'},
           {'ru': 'Автоматизировал безопасную миграцию данных IoT-платформ в AWS S3 вместе с '
                  'DevOps- и data-командами.',
            'en': 'Automated a safe data migration to AWS S3 for IoT platforms together with the '
                  'DevOps and data teams.'}],
  'challenge': {'ru': 'Для платформы колл-центра понадобился backend, а выделенного '
                      'бэкенд-разработчика в команде не было. Взял сервис на NestJS и PostgreSQL '
                      'на себя, проект запустили в срок.',
                'en': 'A call-center platform needed a backend, but the team had no dedicated '
                      'backend engineer. I took over the NestJS and PostgreSQL service, and the '
                      'project launched on schedule.'},
  'learned': {'ru': 'Отвечать за продукт шире интерфейса: backend-сервис, тесты, миграция данных и '
                    'наблюдаемость через Grafana.',
              'en': 'Owning more of the product than its interface: a backend service, tests, data '
                    'migration and observability with Grafana.'},
  'timeline': [{'date': '08.2021',
                'label': {'ru': 'Пришёл в компанию', 'en': 'Joined the company'}},
               {'date': {'ru': 'Сейчас', 'en': 'Now'},
                'label': {'ru': 'Развиваю 3 микрофронтенда', 'en': 'Maintaining 3 micro-frontends'},
                'current': True}],
  'verification': 'E001-2021-DEV'},
 {'id': 'E-002',
  'period': '10.2020 — 08.2021',
  'role': {'ru': 'Front-end разработчик', 'en': 'Front-end Developer'},
  'company': 'Callibri',
  'summary': {'ru': 'Модернизировал личный кабинет клиента: drag-and-drop формы, графики, '
                    'обновление без перезагрузки',
              'en': 'Modernized the client dashboard: drag-and-drop forms, charts, updates without '
                    'page reloads'},
  'pitch': {'ru': 'SaaS-платформа сквозной аналитики маркетинга и коллтрекинга. Разрабатывал и '
                  'поддерживал личный кабинет клиента.',
            'en': 'A SaaS platform for end-to-end marketing analytics and call tracking. I '
                  'developed and maintained the client dashboard.'},
  'facts': [{'label': {'ru': 'Компания', 'en': 'Company'}, 'value': 'Callibri'},
            {'label': {'ru': 'Сфера', 'en': 'Domain'},
             'value': {'ru': 'SaaS / аналитика маркетинга', 'en': 'SaaS / marketing analytics'}},
            {'label': {'ru': 'Период', 'en': 'Period'}, 'value': '10.2020 — 08.2021'},
            {'label': {'ru': 'Город', 'en': 'Location'},
             'value': {'ru': 'Екатеринбург', 'en': 'Yekaterinburg'}}],
  'stack': ['JavaScript (ES5)', 'jQuery', 'AJAX', 'Ruby on Rails'],
  'metrics': [{'id': 'M-01',
               'value': '30+',
               'label': {'ru': 'платформозависимых багов исправлено',
                         'en': 'environment-specific bugs fixed'}},
              {'id': 'M-02',
               'value': 'IE11',
               'label': {'ru': 'и все остальные браузеры',
                         'en': 'and every other browser supported'}},
              {'id': 'M-03',
               'value': 'AJAX',
               'label': {'ru': 'данные без перезагрузки страниц',
                         'en': 'data without page reloads'}}],
  'task': {'ru': 'Поддерживать личный кабинет и обновить его легаси-интерфейс, чтобы клиентам было '
                 'удобнее работать с аналитикой.',
           'en': 'Maintain the client dashboard and update its legacy interface to make analytics '
                 'easier to work with.'},
  'done': [{'ru': 'Реализовал динамические формы с drag-and-drop и графики.',
            'en': 'Built dynamic drag-and-drop forms and charts.'},
           {'ru': 'Перевёл ключевые разделы на асинхронное обновление данных (AJAX), без '
                  'перезагрузки страниц.',
            'en': 'Moved key sections to asynchronous data updates (AJAX), without page reloads.'},
           {'ru': 'Разрабатывал и поддерживал кабинет на JavaScript (ES5), jQuery и Ruby on Rails.',
            'en': 'Developed and maintained the dashboard with JavaScript (ES5), jQuery and Ruby '
                  'on Rails.'}],
  'challenge': {'ru': 'Интерфейс должен был стабильно работать во всех браузерах, включая IE11. '
                      'Нашёл и исправил более 30 багов, которые зависели от платформы.',
                'en': 'The interface had to work reliably in every browser, including IE11. I '
                      'tracked down and fixed 30+ environment-specific bugs.'},
  'learned': {'ru': 'Обновлять легаси по частям: улучшать отдельные разделы, не переписывая весь '
                    'продукт.',
              'en': 'Updating legacy code in parts: improving separate sections without rewriting '
                    'the whole product.'},
  'timeline': [{'date': '10.2020',
                'label': {'ru': 'Пришёл в компанию', 'en': 'Joined the company'}},
               {'date': '08.2021',
                'label': {'ru': 'Перешёл в Orion Innovation', 'en': 'Moved to Orion Innovation'}}],
  'verification': 'E002-2020-DEV'}]
