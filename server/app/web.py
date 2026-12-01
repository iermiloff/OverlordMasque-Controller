from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter(tags=["web"])

FOOTER_HTML = """
<footer class="border-t border-zinc-800 mt-14 pt-6 pb-8 text-xs text-zinc-500">
  <div class="max-w-6xl mx-auto px-4 md:px-6 flex flex-col md:flex-row justify-between items-center gap-4">
    <div>
      © 2026 OverlordMasque Online · Поддержка:
      <a href="mailto:support@overlordgateway.ru" class="text-zinc-300 hover:text-white underline transition">support@overlordgateway.ru</a>
    </div>
    <div class="flex flex-wrap gap-5">
      <a href="/" class="hover:text-zinc-300 transition">Главная</a>
      <a href="/protocol" class="hover:text-zinc-300 transition">О протоколе MASQUE</a>
      <a href="/cabinet" class="hover:text-zinc-300 transition">Личный кабинет</a>
      <a href="/offer" class="hover:text-zinc-300 transition">Пользовательское соглашение</a>
      <a href="/privacy" class="hover:text-zinc-300 transition">Политика конфиденциальности</a>
    </div>
  </div>
</footer>
"""

LANDING_HTML = f"""<!doctype html>
<html lang="ru" class="dark">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>OverlordMasque Online — Защищённое сетевое туннелирование (IETF MASQUE / HTTP/3)</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-zinc-950 text-zinc-100 min-h-screen font-sans flex flex-col justify-between">
  <div>
    <header class="border-b border-zinc-800">
      <div class="max-w-6xl mx-auto p-4 md:p-6 flex justify-between items-center">
        <a href="/" class="text-xl md:text-2xl font-black tracking-wider text-red-600">OVERLORD MASQUE ONLINE</a>
        <div class="flex items-center gap-3">
          <a href="#plans" class="hidden sm:inline-block text-sm text-zinc-300 hover:text-white px-3 py-1.5 transition">Тарифы</a>
          <a href="#clients" class="hidden sm:inline-block text-sm text-zinc-300 hover:text-white px-3 py-1.5 transition">Клиенты</a>
          <a href="/cabinet" class="text-sm bg-red-700 hover:bg-red-600 font-bold px-4 py-2 rounded transition">
            Личный кабинет
          </a>
        </div>
      </div>
    </header>

    <section class="max-w-6xl mx-auto px-4 md:px-6 pt-12 pb-10">
      <div class="max-w-3xl">
        <div class="inline-block text-xs font-semibold uppercase tracking-wider text-red-400 bg-red-950/50 border border-red-900/60 px-3 py-1 rounded-full mb-4">
          Стандарт IETF MASQUE · RFC 9298 · HTTP/3 &amp; QUIC
        </div>
        <h1 class="text-3xl md:text-5xl font-black tracking-tight leading-tight text-white">
          Защищённый сетевой канал с максимальной приватностью
        </h1>
        <p class="text-zinc-400 text-base md:text-lg mt-4 leading-relaxed">
          Сервис криптографического туннелирования трафика на базе современного стандарта IETF MASQUE поверх HTTP/3.
          Надёжное шифрование соединения в публичных Wi-Fi сетях, защита удалённого доступа и полная анонимность без сбора персональных данных.
        </p>
        <div class="flex flex-wrap gap-3 mt-7">
          <a href="/cabinet?mode=register" class="bg-red-700 hover:bg-red-600 text-white font-bold px-6 py-3 rounded-lg transition">
            Создать аккаунт
          </a>
          <a href="#plans" class="bg-zinc-900 hover:bg-zinc-800 border border-zinc-700 text-zinc-200 font-semibold px-6 py-3 rounded-lg transition">
            Посмотреть тарифы
          </a>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-5 mt-12">
        <div class="bg-zinc-900 p-5 rounded-xl border border-zinc-800">
          <div class="text-red-500 font-bold text-sm uppercase tracking-wider mb-1">Протокол нового поколения</div>
          <h3 class="font-bold text-lg text-white">IETF MASQUE (HTTP/3)</h3>
          <p class="text-sm text-zinc-400 mt-2">
            Мультиплексирование потоков поверх QUIC устраняет задержки при смене сети и устойчиво к потерям пакетов.
          </p>
        </div>
        <div class="bg-zinc-900 p-5 rounded-xl border border-zinc-800">
          <div class="text-red-500 font-bold text-sm uppercase tracking-wider mb-1">Zero-Data регистрация</div>
          <h3 class="font-bold text-lg text-white">Без почты и телефона</h3>
          <p class="text-sm text-zinc-400 mt-2">
            Для создания учётной записи требуются только логин и пароль. Мы не запрашиваем email, телефон и не ведём журналы трафика.
          </p>
        </div>
        <div class="bg-zinc-900 p-5 rounded-xl border border-zinc-800">
          <div class="text-red-500 font-bold text-sm uppercase tracking-wider mb-1">Совместимые приложения</div>
          <h3 class="font-bold text-lg text-white">Windows, Android и iOS</h3>
          <p class="text-sm text-zinc-400 mt-2">
            Единая подписка работает на нескольких устройствах с автоматической синхронизацией маршрутов и резервными серверами.
          </p>
        </div>
      </div>
    </section>

    <section id="plans" class="max-w-6xl mx-auto px-4 md:px-6 py-10 border-t border-zinc-900">
      <div class="mb-6">
        <h2 class="text-2xl font-bold text-white">Тарифные планы</h2>
        <p class="text-sm text-zinc-400 mt-1">Мгновенная активация доступа после оплаты</p>
      </div>
      <div id="publicPlansGrid" class="grid grid-cols-1 md:grid-cols-3 gap-5">
        <div class="bg-zinc-900 p-6 rounded-xl border border-zinc-800 text-sm text-zinc-400">
          Загрузка актуальных тарифов...
        </div>
      </div>
    </section>

    <section id="clients" class="max-w-6xl mx-auto px-4 md:px-6 py-10 border-t border-zinc-900">
      <div class="bg-zinc-900 p-6 rounded-xl border border-zinc-800 flex flex-col md:flex-row justify-between items-start md:items-center gap-6">
        <div>
          <h2 class="text-xl font-bold text-white">Совместимые клиенты</h2>
          <p class="text-sm text-zinc-400 mt-1">Скачайте приложение для вашей платформы и войдите по логину и паролю (ПК) или импортируйте подписку для вашего устройства.</p>
        </div>
        <div id="publicDownloadLinks" class="flex flex-wrap gap-3 text-sm shrink-0">
          <a href="/cabinet" class="bg-zinc-800 hover:bg-zinc-700 px-4 py-2.5 rounded border border-zinc-700 transition">🪟 Windows</a>
          <a href="/cabinet" class="bg-zinc-800 hover:bg-zinc-700 px-4 py-2.5 rounded border border-zinc-700 transition">🤖 Android</a>
          <a href="/cabinet" class="bg-zinc-800 hover:bg-zinc-700 px-4 py-2.5 rounded border border-zinc-700 transition">🍎 iOS</a>
        </div>
      </div>
    </section>
  </div>

  {FOOTER_HTML}

<script>
async function initLanding() {{
  try {{
    const [plansRes, settingsRes] = await Promise.all([
      fetch('/api/v1/plans'),
      fetch('/api/v1/settings')
    ]);
    if (plansRes.ok) {{
      const plans = await plansRes.json();
      const grid = document.getElementById('publicPlansGrid');
      if (!plans.length) {{
        grid.innerHTML = '<div class="bg-zinc-900 p-6 rounded-xl border border-zinc-800 text-sm text-zinc-400">Тарифы скоро появятся.</div>';
      }} else {{
        grid.innerHTML = plans.map(p => `
          <div class="bg-zinc-900 p-6 rounded-xl border border-zinc-800 hover:border-red-800/70 transition flex flex-col justify-between">
            <div>
              <div class="text-lg font-bold text-white">${{p.title}}</div>
              <div class="text-3xl font-black text-red-500 mt-3">${{p.price}} ₽</div>
              <ul class="mt-4 space-y-2 text-sm text-zinc-400">
                <li>• Срок действия: <span class="text-zinc-200">${{p.days}} дн.</span></li>
                <li>• Объём трафика: <span class="text-zinc-200">${{p.traffic_gb ? p.traffic_gb + ' ГБ' : 'Безлимит'}}</span></li>
                <li>• Протокол: <span class="text-zinc-200">IETF MASQUE (HTTP/3)</span></li>
                <li>• Платформы: <span class="text-zinc-200">Windows, Android, Linux</span></li>
              </ul>
            </div>
            <a href="/cabinet?plan=${{p.id}}" class="mt-6 block text-center w-full bg-red-700 hover:bg-red-600 text-white font-bold py-2.5 rounded-lg transition">
              Подключить
            </a>
          </div>
        `).join('');
      }}
    }}
    if (settingsRes.ok) {{
      const links = await settingsRes.json();
      document.getElementById('publicDownloadLinks').innerHTML = `
        <a href="${{links.download_win || '/cabinet'}}" target="_blank" class="bg-zinc-800 hover:bg-zinc-700 px-4 py-2.5 rounded border border-zinc-700 transition">🪟 Windows</a>
        <a href="${{links.download_android || '/cabinet'}}" target="_blank" class="bg-zinc-800 hover:bg-zinc-700 px-4 py-2.5 rounded border border-zinc-700 transition">🤖 Android</a>
        <a href="${{links.download_linux || '/cabinet'}}" target="_blank" class="bg-zinc-800 hover:bg-zinc-700 px-4 py-2.5 rounded border border-zinc-700 transition">🍎 iOS</a>
      `;
    }}
  }} catch (e) {{ console.error(e); }}
}}
initLanding();
</script>
</body>
</html>
"""
OFFER_HTML = f"""<!doctype html>
<html lang="ru" class="dark">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>Пользовательское соглашение — OverlordMasque Online</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-zinc-950 text-zinc-100 min-h-screen font-sans flex flex-col justify-between">
  <div class="max-w-4xl mx-auto p-4 md:p-6">
    <header class="flex justify-between items-center border-b border-zinc-800 pb-4 mb-6">
      <a href="/" class="text-xl font-black tracking-wider text-red-600">OVERLORD MASQUE ONLINE</a>
      <div class="flex items-center gap-2">
        <a href="/" class="text-sm bg-zinc-900 hover:bg-zinc-800 border border-zinc-800 px-3 py-1.5 rounded transition">На главную</a>
        <a href="/cabinet" class="text-sm bg-red-700 hover:bg-red-600 font-bold px-3 py-1.5 rounded transition">Личный кабинет</a>
      </div>
    </header>

    <div class="bg-zinc-900 p-6 md:p-8 rounded-xl border border-zinc-800 space-y-5 text-sm text-zinc-300 leading-relaxed">
      <div>
        <h1 class="text-2xl font-bold text-white">Пользовательское соглашение</h1>
        <div class="text-xs text-zinc-500 mt-1">Дата публикации: 30 ноября 2026 г.</div>
      </div>

      <div>
        <h2 class="font-bold text-base text-white mb-1">1. Общие положения</h2>
        <p>1.1. Настоящее Пользовательское соглашение (далее — «Соглашение») регулирует порядок использования онлайн-сервиса <strong>OverlordMasque Online</strong> (<code>https://overlordgateway.ru</code>, далее — «Сервис»), предоставляемого Администрацией.</p>
        <p class="mt-1">1.2. Используя Сервис, включая регистрацию учётной записи, оплату тарифных планов, загрузку и использование клиентского программного обеспечения или получение параметров доступа, Пользователь подтверждает, что полностью ознакомился с условиями настоящего Соглашения и принимает их в полном объёме.</p>
        <p class="mt-1">1.3. В случае несогласия с условиями Соглашения Пользователь обязан прекратить использование Сервиса.</p>
      </div>

      <div>
        <h2 class="font-bold text-base text-white mb-1">2. Характер услуг и цифровых продуктов</h2>
        <p>2.1. Сервис предоставляет цифровые услуги нематериального характера по предоставлению удалённого доступа к программно-аппаратному комплексу защищённого сетевого туннелирования и шифрования трафика на базе открытого международного стандарта <strong>IETF MASQUE (RFC 9298 / RFC 9484 поверх HTTP/3 и QUIC)</strong>.</p>
        <p class="mt-1">2.2. Услуги Сервиса включают:</p>
        <ul class="list-disc pl-5 mt-1 space-y-1">
          <li>предоставление доступа к серверам криптографического туннелирования в пределах оплаченного срока действия, объёма трафика и лимита одновременно подключаемых устройств;</li>
          <li>предоставление конфигурационных данных и профилей подключения (в том числе в формате подписки) для клиентского программного обеспечения под Windows, Android, Linux и совместимых клиентов;</li>
          <li>техническое сопровождение, мониторинг доступности узлов и обновление программного обеспечения.</li>
        </ul>
        <p class="mt-1">2.3. Услуга считается оказанной надлежащим образом в момент автоматической активации подписки и выдачи параметров подключения в личном кабинете Пользователя.</p>
        <p class="mt-1">2.4. Сервис не заявляет и не гарантирует совместимость с конкретными сторонними сетевыми ресурсами или локальными ограничениями операторов связи Пользователя.</p>
      </div>

      <div>
        <h2 class="font-bold text-base text-white mb-1">3. Отказ от гарантий и ответственности</h2>
        <p>3.1. Сервис предоставляется на условиях «AS IS» («как есть»).</p>
        <p class="mt-1">3.2. Администрация не гарантирует:</p>
        <ul class="list-disc pl-5 mt-1 space-y-1">
          <li>соответствие Сервиса субъективным ожиданиям Пользователя;</li>
          <li>достижение каких-либо финансовых, коммерческих, профессиональных или иных результатов;</li>
          <li>бесперебойную и безошибочную работу Сервиса при сбоях на магистральных каналах связи или оборудовании третьих лиц.</li>
        </ul>
        <p class="mt-1">3.3. Администрация не несёт ответственности за:</p>
        <ul class="list-disc pl-5 mt-1 space-y-1">
          <li>любые прямые или косвенные убытки, включая упущенную выгоду;</li>
          <li>последствия использования Пользователем сетевого соединения;</li>
          <li>действия или бездействие третьих лиц, включая хостинг-провайдеров и операторов связи;</li>
          <li>временные технические сбои, проведение плановых регламентных работ и ограничения доступа со стороны третьих лиц.</li>
        </ul>
        <p class="mt-1">3.4. Все решения об использовании Сервиса и конфигураций подключения принимаются Пользователем самостоятельно и на его риск.</p>
      </div>

      <div>
        <h2 class="font-bold text-base text-white mb-1">4. Законность использования</h2>
        <p>4.1. Сервис предназначен исключительно для обеспечения информационной безопасности, шифрования данных в публичных сетях и защищённого удалённого доступа и не предназначен для поощрения, организации или содействия противоправной деятельности.</p>
        <p class="mt-1">4.2. Пользователь обязуется использовать Сервис исключительно в рамках применимого законодательства и правил третьих сторон. Запрещается использовать инфраструктуру Сервиса для рассылки спама, проведения сетевых атак (DDoS), сканирования портов, распространения вредоносного ПО и иных противоправных действий.</p>
        <p class="mt-1">4.3. Ответственность за законность использования сетевого соединения и передаваемых данных полностью возлагается на Пользователя.</p>
      </div>

      <div>
        <h2 class="font-bold text-base text-white mb-1">5. Интеллектуальная собственность и открытый исходный код</h2>
        <p>5.1. Элементы интерфейса, товарные обозначения и инфраструктура Сервиса охраняются законодательством об интеллектуальной собственности. Клиентское программное обеспечение и управляющий сервер распространяются с открытым исходным кодом (Open Source) на условиях соответствующих публичных лицензий, указанных в репозиториях проекта.</p>
        <p class="mt-1">5.2. Пользователю запрещается передавать, сдавать в аренду или перепродавать третьим лицам персональные учётные данные, токены доступа и ссылки подписки, полученные в рамках оплаченного тарифа.</p>
        <p class="mt-1">5.3. Нарушение условий настоящего раздела может повлечь ограничение или блокировку доступа к Сервису без компенсации.</p>
      </div>

      <div>
        <h2 class="font-bold text-base text-white mb-1">6. Ограничение доступа</h2>
        <p>6.1. Администрация вправе приостановить или ограничить доступ Пользователя к Сервису (включая доступ к общему чату в личном кабинете) в случае:</p>
        <ul class="list-disc pl-5 mt-1 space-y-1">
          <li>нарушения условий настоящего Соглашения;</li>
          <li>выявления злоупотреблений, превышения лимита устройств или попыток компрометации узлов;</li>
          <li>требований законодательства или платёжных провайдеров.</li>
        </ul>
        <p class="mt-1">6.2. Ограничение доступа не освобождает Пользователя от обязательств, возникших ранее.</p>
        <p class="mt-1">6.3. Администрация оставляет за собой право отказывать в обслуживании Пользователям, чьи действия создают повышенные технические или регуляторные риски для Сервиса, платёжных провайдеров или третьих лиц.</p>
      </div>

      <div>
        <h2 class="font-bold text-base text-white mb-1">7. Платежи и возвраты</h2>
        <p>7.1. Оплата услуг производится в российских рублях на условиях и по тарифам, указанным на сайте и в личном кабинете Сервиса до момента оплаты.</p>
        <p class="mt-1">7.2. В связи с нематериальным характером цифровых услуг возврат денежных средств после активации подписки и предоставления доступа не осуществляется, за исключением случаев, указанных ниже.</p>
        <p class="mt-1">7.3. Возврат средств возможен только если:</p>
        <ul class="list-disc pl-5 mt-1 space-y-1">
          <li>услуга не была оказана по технической вине Сервиса (полная недоступность всех серверов Исполнителя более 24 часов подряд);</li>
          <li>доступ к параметрам подключения фактически не был предоставлен после подтверждения оплаты.</li>
        </ul>
        <p class="mt-1">7.4. Для рассмотрения вопроса о возврате Пользователь обязан обратиться в службу поддержки в течение 24 часов с момента оплаты, указав логин учётной записи и идентификатор платежа.</p>
        <p class="mt-1">7.5. Решение о возврате принимается Администрацией индивидуально по результатам проверки технических логов активации.</p>
        <p class="mt-1">7.6. Пользователь подтверждает, что обязуется не инициировать принудительный возврат платежа (chargeback) через платёжные системы и банки без предварительного обращения в службу поддержки Сервиса.</p>
      </div>

      <div>
        <h2 class="font-bold text-base text-white mb-1">8. Конфиденциальность</h2>
        <p>8.1. Сервис работает по принципу минимизации данных (Zero-Data): при регистрации не запрашиваются адрес электронной почты, номер телефона и ФИО. Администрация хранит только логин, криптографический хэш пароля, технические идентификаторы устройств и учёт объёма трафика без ведения журналов посещаемых ресурсов (No-Logs), подробнее — в <a href="/privacy" class="text-red-400 hover:underline">Политике конфиденциальности</a>.</p>
        <p class="mt-1">8.2. Администрация принимает разумные технические меры для защиты данных учётных записей, однако не гарантирует абсолютную безопасность передаваемой информации при компрометации устройства самого Пользователя.</p>
      </div>

      <div>
        <h2 class="font-bold text-base text-white mb-1">9. Изменение условий</h2>
        <p>9.1. Администрация вправе вносить изменения в настоящее Соглашение в одностороннем порядке.</p>
        <p class="mt-1">9.2. Актуальная версия Соглашения публикуется на странице <code>https://overlordgateway.ru/offer</code>.</p>
        <p class="mt-1">9.3. Продолжение использования Сервиса означает согласие Пользователя с обновлёнными условиями.</p>
      </div>

      <div>
        <h2 class="font-bold text-base text-white mb-1">10. Контактная информация</h2>
        <p>10.1. По всем вопросам работы Сервиса, оплаты и возвратов Пользователь может обратиться в службу поддержки по электронной почте: <a href="mailto:support@overlordgateway.ru" class="text-red-400 hover:underline font-semibold">support@overlordgateway.ru</a> (а также через общий чат в личном кабинете для авторизованных пользователей).</p>
        <p class="mt-1">10.2. Регистрируясь в Сервисе и/или производя оплату тарифного плана, Пользователь подтверждает, что ознакомлен с настоящим Соглашением и принимает его условия в полном объёме.</p>
      </div>
    </div>
  </div>
  {FOOTER_HTML}
</body>
</html>
"""
PRIVACY_HTML = f"""<!doctype html>
<html lang="ru" class="dark">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>Политика конфиденциальности — OverlordMasque Online</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-zinc-950 text-zinc-100 min-h-screen font-sans flex flex-col justify-between">
  <div class="max-w-4xl mx-auto p-4 md:p-6">
    <header class="flex justify-between items-center border-b border-zinc-800 pb-4 mb-6">
      <a href="/" class="text-xl font-black tracking-wider text-red-600">OVERLORD MASQUE ONLINE</a>
      <a href="/cabinet" class="text-sm bg-zinc-800 hover:bg-zinc-700 px-3 py-1.5 rounded transition">Личный кабинет</a>
    </header>

    <div class="bg-zinc-900 p-6 md:p-8 rounded-xl border border-zinc-800 space-y-5 text-sm text-zinc-300 leading-relaxed">
      <h1 class="text-2xl font-bold text-white">Политика конфиденциальности (No-Logs)</h1>

      <div>
        <h2 class="font-bold text-base text-white mb-1">1. Принцип минимизации данных</h2>
        <p>1.1. Сервис «OverlordMasque Online» спроектирован по принципу Zero-Data: для регистрации и использования сервиса не требуется указание адреса электронной почты (email), номера телефона, фамилии, имени или документов.</p>
        <p class="mt-1">1.2. Для функционирования учётной записи в базе данных хранятся только придуманный Пользователем логин, криптографический хэш пароля (Argon2), срок действия подписки и технические идентификаторы привязанных устройств.</p>
      </div>

      <div>
        <h2 class="font-bold text-base text-white mb-1">2. Отсутствие журналирования трафика (No-Logs)</h2>
        <p>2.1. Исполнитель не ведёт журналы (логи) сетевой активности Пользователей: мы не записываем историю посещаемых веб-ресурсов, DNS-запросы, содержимое передаваемых пакетов и IP-адреса назначения.</p>
        <p class="mt-1">2.2. На серверах учитывается исключительно суммарный объём принятых и переданных байтов для контроля соблюдения лимита выбранного тарифного плана.</p>
      </div>

      <div>
        <h2 class="font-bold text-base text-white mb-1">3. Обработка платежей</h2>
        <p>3.1. Платёжные операции обрабатываются на стороне сертифицированных платёжных провайдеров. Исполнитель не получает и не хранит реквизиты банковских карт или электронных кошельков Пользователя, получая от шлюза только уникальный идентификатор транзакции и статус оплаты.</p>
        <p class="mt-1">3.2. Адрес электронной почты, указываемый Пользователем перед оплатой исключительно для отправки электронного чека, передаётся напрямую платёжному оператору по защищённому каналу и не сохраняется в базах данных и журналах Исполнителя.</p>
      </div>
    </div>
  </div>
  {FOOTER_HTML}
</body>
</html>
"""
CABINET_HTML = r"""<!doctype html>
<html lang="ru" class="dark">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>OverlordMasque Online — Кабинет</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-zinc-950 text-zinc-100 min-h-screen font-sans flex flex-col justify-between">
  <div class="max-w-6xl w-full mx-auto p-4 md:p-6">
    <header class="flex justify-between items-center border-b border-zinc-800 pb-4 mb-6">
      <a href="/" class="text-2xl font-black tracking-wider text-red-600">OVERLORD MASQUE ONLINE</a>
      <div class="flex items-center gap-2">
        <a href="/" class="text-sm bg-zinc-900 hover:bg-zinc-800 border border-zinc-800 px-3 py-1.5 rounded transition">На главную</a>
        <button id="btnLogout" onclick="logout()" class="hidden text-sm bg-zinc-800 hover:bg-zinc-700 px-3 py-1.5 rounded transition">
          Выйти
        </button>
      </div>
    </header>

    <div id="payBanner" class="hidden mb-4 p-3 rounded-lg border text-sm"></div>

    <div id="loginBox" class="max-w-md mx-auto bg-zinc-900 p-6 rounded-xl border border-zinc-800 mt-10">
      <h2 id="authTitle" class="text-lg font-bold mb-4">Вход в личный кабинет</h2>
      <div id="loginFields" class="space-y-3">
        <input id="inpLogin" type="text" placeholder="Логин" class="w-full bg-zinc-950 border border-zinc-800 rounded px-3 py-2 text-sm focus:outline-none focus:border-red-600" />
        <input id="inpPass" type="password" placeholder="Пароль" class="w-full bg-zinc-950 border border-zinc-800 rounded px-3 py-2 text-sm focus:outline-none focus:border-red-600" />
      </div>
      <div id="registerFields" class="hidden space-y-3">
        <input id="regLogin" type="text" placeholder="Логин (3-32 символа: a-z, 0-9, _)" class="w-full bg-zinc-950 border border-zinc-800 rounded px-3 py-2 text-sm focus:outline-none focus:border-red-600" />
        <input id="regPass" type="password" placeholder="Пароль (минимум 6 символов)" class="w-full bg-zinc-950 border border-zinc-800 rounded px-3 py-2 text-sm focus:outline-none focus:border-red-600" />
        <div class="flex gap-2 items-center">
          <img id="captchaImage" src="" alt="Капча" class="h-10 rounded border border-zinc-700 bg-zinc-950 cursor-pointer" onclick="loadCaptcha()" title="Нажмите, чтобы обновить" />
          <input id="regCaptcha" type="text" placeholder="Код с картинки" class="w-full bg-zinc-950 border border-zinc-800 rounded px-3 py-2 text-sm focus:outline-none focus:border-red-600" />
        </div>
      </div>
      <div class="mt-4 space-y-3">
        <button id="btnAuth" onclick="doAuth()" class="w-full bg-red-700 hover:bg-red-600 font-bold py-2 rounded text-sm transition">
          Войти
        </button>
        <div class="text-center">
          <button onclick="toggleAuth()" id="toggleAuthText" class="text-xs text-zinc-400 hover:text-zinc-200 underline">
            Нет аккаунта? Зарегистрироваться
          </button>
        </div>
        <div id="loginErr" class="text-red-400 text-xs"></div>
      </div>
    </div>

    <div id="userBox" class="hidden space-y-6">
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div class="bg-zinc-900 p-4 rounded-xl border border-zinc-800">
          <div class="text-xs text-zinc-400">Статус подписки</div>
          <div id="uStatus" class="text-xl font-bold mt-1">—</div>
          <div id="uExpires" class="text-xs text-zinc-400 mt-1">—</div>
        </div>
        <div class="bg-zinc-900 p-4 rounded-xl border border-zinc-800">
          <div class="text-xs text-zinc-400">Использовано трафика</div>
          <div id="uTraffic" class="text-xl font-bold mt-1">—</div>
          <div id="uLimit" class="text-xs text-zinc-400 mt-1">—</div>
        </div>
        <div class="bg-zinc-900 p-4 rounded-xl border border-zinc-800">
          <div class="text-xs text-zinc-400">Лимит устройств</div>
          <div id="uDevices" class="text-xl font-bold mt-1">—</div>
          <div class="text-xs text-zinc-400 mt-1">Аккаунт: <span id="uLogin" class="text-zinc-200 font-semibold"></span></div>
        </div>
      </div>

      <div class="bg-zinc-900 p-5 rounded-xl border border-zinc-800">
        <h3 class="font-bold mb-3">Скачать клиент</h3>
        <div id="downloadLinks" class="flex flex-wrap gap-3 text-sm"></div>
      </div>

      <div class="bg-zinc-900 p-5 rounded-xl border border-zinc-800">
        <h3 class="font-bold mb-3">Продление подписки</h3>
        <div id="plansGrid" class="grid grid-cols-1 sm:grid-cols-3 gap-4"></div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div class="bg-zinc-900 p-5 rounded-xl border border-zinc-800 space-y-3">
          <div class="flex justify-between items-start gap-2">
            <h3 class="font-bold">Статистика по серверам</h3>
            <button onclick="rotateSubUrl()" class="text-xs text-zinc-400 hover:text-red-400 underline shrink-0" title="Выпустить новую ссылку">
              Сбросить ссылку
            </button>
          </div>
          <div class="flex flex-col gap-2 text-xs">
            <button onclick="copySubUrl('android')" class="w-full text-left bg-zinc-800 hover:bg-zinc-700 px-3 py-2 rounded border border-zinc-700 transition">
              📋 Подписка Android (v2rayNG)
            </button>
            <button onclick="copySubUrl('ios')" class="w-full text-left bg-zinc-800 hover:bg-zinc-700 px-3 py-2 rounded border border-zinc-700 transition">
              🍎 Подписка iOS (Streisand / OneXray / v2RC)
            </button>
          </div>
          <div id="nodesList" class="space-y-2 text-sm"></div>
        </div>

        <div class="bg-zinc-900 p-5 rounded-xl border border-zinc-800">
          <h3 class="font-bold mb-3">Активные устройства</h3>
          <div id="devicesList" class="space-y-2 text-sm"></div>
        </div>
      </div>
      <div id="chatBox" class="bg-zinc-900 p-5 rounded-xl border border-zinc-800">
        <div class="flex justify-between items-center mb-3">
          <h3 class="font-bold">Общий чат сообщества</h3>
          <span class="text-xs text-zinc-500">Доступен при активной подписке</span>
        </div>
        <div id="chatLockedMsg" class="hidden text-sm text-zinc-400 bg-zinc-950 p-4 rounded border border-zinc-800">
          Чат доступен только пользователям с активной подпиской.
        </div>
        <div id="chatActiveArea" class="hidden space-y-3">
          <div id="chatMessages" class="h-72 overflow-y-auto space-y-2 bg-zinc-950 p-3 rounded border border-zinc-800 text-sm">
            <div class="text-xs text-zinc-500">Загрузка сообщений...</div>
          </div>
          <div id="chatBannedNotice" class="hidden text-xs text-red-400 bg-red-950/40 border border-red-900/60 p-2.5 rounded">
            Вам ограничена отправка сообщений в чате администратором.
          </div>
          <div id="chatForm" class="flex gap-2">
            <input id="chatInput" type="text" maxlength="1000" placeholder="Написать сообщение..." onkeyup="if(event.key==='Enter') sendChatMsg()" class="w-full bg-zinc-950 border border-zinc-800 rounded px-3 py-2 text-sm focus:outline-none focus:border-red-600" />
            <button onclick="sendChatMsg()" class="bg-red-700 hover:bg-red-600 font-bold px-4 py-2 rounded text-sm shrink-0 transition">
              Отправить
            </button>
          </div>
        </div>
      </div>
      
      <div id="adminBox" class="hidden border-t-2 border-red-900/60 pt-6 space-y-6">
        <h2 class="text-xl font-black text-red-500">Панель администратора</h2>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          <div class="bg-zinc-900 p-4 rounded-xl border border-zinc-800 space-y-2">
            <h3 class="font-bold text-sm">1. Добавить 3x-ui ноду</h3>
            <input id="nName" placeholder="Название (например, FI-1)" class="w-full bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            <input id="nUrl" placeholder="URL панели (https://ip:2053/path)" class="w-full bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            <input id="nToken" placeholder="Логин:Пароль или Bearer токен 3x-ui" class="w-full bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            <div class="grid grid-cols-3 gap-2">
              <input id="nInb" type="number" placeholder="Inbound ID" class="bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
              <input id="nDom" placeholder="Домен / IP" class="bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
              <input id="nPort" type="number" value="443" placeholder="Порт" class="bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            </div>
            <label class="flex items-center gap-2 text-xs text-zinc-400">
              <input id="nTls" type="checkbox" checked /> Проверять TLS сертификат панели
            </label>
            <button onclick="addNode()" class="w-full bg-red-700 hover:bg-red-600 py-1.5 rounded text-xs font-bold transition">Добавить ноду</button>
          </div>

          <div class="bg-zinc-900 p-4 rounded-xl border border-zinc-800 space-y-2">
            <h3 class="font-bold text-sm">2. Создать тариф</h3>
            <input id="pTitle" placeholder="Название (30 дней / 100 ГБ)" class="w-full bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            <div class="grid grid-cols-3 gap-2">
              <input id="pDays" type="number" value="30" placeholder="Дней" class="bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
              <input id="pGb" type="number" value="100" placeholder="ГБ (0=∞)" class="bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
              <input id="pPrice" type="number" value="199" placeholder="Цена ₽" class="bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            </div>
            <button onclick="addPlan()" class="w-full bg-red-700 hover:bg-red-600 py-1.5 rounded text-xs font-bold transition">Создать тариф</button>
            <div id="adminPlans" class="pt-2 space-y-1 text-xs"></div>
          </div>

          <div class="bg-zinc-900 p-4 rounded-xl border border-zinc-800 space-y-2">
            <h3 class="font-bold text-sm">3. Создать пользователя</h3>
            <input id="cuLogin" placeholder="Логин" class="w-full bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            <input id="cuPass" placeholder="Пароль" class="w-full bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            <div class="grid grid-cols-2 gap-2">
              <input id="cuDays" type="number" value="30" placeholder="Дней" class="bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
              <input id="cuGb" type="number" value="100" placeholder="ГБ (0=∞)" class="bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            </div>
            <input id="cuNodes" placeholder="ID нод через запятую (пусто = все)" class="w-full bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            <button onclick="addUser()" class="w-full bg-red-700 hover:bg-red-600 py-1.5 rounded text-xs font-bold transition">Создать и Sync</button>
          </div>

          <div class="bg-zinc-900 p-4 rounded-xl border border-zinc-800 space-y-2">
            <h3 class="font-bold text-sm">4. Настройки клиентов и чата</h3>
            <input id="sWin" placeholder="Ссылка Windows (.exe / .zip)" class="w-full bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            <input id="sAndroid" placeholder="Ссылка Android (.apk)" class="w-full bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            <input id="sIos" placeholder="Ссылка iOS (App Store / TestFlight)" class="w-full bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            <div class="grid grid-cols-2 gap-2 pt-1">
              <input id="sChatDays" type="number" min="0" placeholder="Чат: дней (30)" title="Сколько дней хранить сообщения (0 = бессрочно)" class="bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
              <input id="sChatMax" type="number" min="0" placeholder="Чат: макс. сообщ. (500)" title="Максимум сообщений в истории (0 = без лимита)" class="bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1.5 text-xs" />
            </div>
            <button onclick="saveSettings()" class="w-full bg-red-700 hover:bg-red-600 py-1.5 rounded text-xs font-bold transition">Сохранить настройки</button>
          </div>
        </div>

        <div class="bg-zinc-900 p-5 rounded-xl border border-zinc-800">
          <h3 class="font-bold mb-3">Подключённые серверы (3x-ui)</h3>
          <div id="adminNodes" class="space-y-2 text-xs"></div>
        </div>

        <div class="bg-zinc-900 p-5 rounded-xl border border-zinc-800">
          <div class="flex flex-col sm:flex-row justify-between sm:items-center gap-3 mb-3">
            <h3 class="font-bold">Пользователи и синхронизация</h3>
            <div class="flex gap-2">
              <input id="adminSearchInput" type="text" placeholder="Поиск по логину..." onkeyup="if(event.key==='Enter') searchAdminUsers()" class="bg-zinc-950 border border-zinc-800 rounded px-2.5 py-1 text-xs focus:outline-none focus:border-red-600" />
              <button onclick="searchAdminUsers()" class="bg-zinc-800 hover:bg-zinc-700 px-3 py-1 rounded text-xs transition">Найти</button>
            </div>
          </div>
          <div id="adminUsers" class="space-y-2 text-xs"></div>
          <div class="flex justify-between items-center mt-4 pt-3 border-t border-zinc-800 text-xs text-zinc-400">
            <span id="adminUsersPageInfo">Стр. 1</span>
            <div class="flex gap-2">
              <button onclick="changeAdminUsersPage(-1)" class="bg-zinc-800 hover:bg-zinc-700 px-3 py-1 rounded transition">← Назад</button>
              <button onclick="changeAdminUsersPage(1)" class="bg-zinc-800 hover:bg-zinc-700 px-3 py-1 rounded transition">Вперед →</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
    <!-- МОДАЛЬНОЕ ОКНО ВВОДА EMAIL ПЕРЕД ОПЛАТОЙ -->
    <div id="payModal" class="hidden fixed inset-0 z-50 bg-black/80 flex items-center justify-center p-4">
      <div class="bg-zinc-900 border border-zinc-800 rounded-xl max-w-md w-full p-6 space-y-4">
        <div class="flex justify-between items-center">
          <h3 class="text-lg font-bold text-white">Оформление оплаты</h3>
          <button onclick="closePayModal()" class="text-zinc-400 hover:text-white text-xl leading-none">&times;</button>
        </div>
        <p class="text-xs text-zinc-300 leading-relaxed bg-zinc-950 p-3 rounded border border-zinc-800">
          Укажите ваш <strong>email</strong> — он необходим для получения электронного чека об оплате.
          В соответствии с <a href="/privacy" target="_blank" class="text-red-400 hover:underline">Политикой конфиденциальности</a>,
          мы <strong>не сохраняем</strong> ваш email в базе данных сервиса и передаём его исключительно платёжному оператору во время оплаты.
        </p>
        <div>
          <input id="payEmailInput" type="email" placeholder="name@example.ru" onkeydown="if(event.key==='Enter') confirmBuyPlan()" class="w-full bg-zinc-950 border border-zinc-700 rounded px-3 py-2 text-sm focus:outline-none focus:border-red-600" />
          <div id="payEmailErr" class="text-red-400 text-xs mt-1.5"></div>
        </div>
        <div class="flex gap-2 pt-1">
          <button onclick="closePayModal()" class="w-1/2 bg-zinc-800 hover:bg-zinc-700 py-2 rounded text-sm transition">
            Отмена
          </button>
          <button id="btnConfirmPay" onclick="confirmBuyPlan()" class="w-1/2 bg-red-700 hover:bg-red-600 font-bold py-2 rounded text-sm transition">
            Перейти к оплате
          </button>
        </div>
      </div>
    </div>
  </div>
  __FOOTER__

<script>
let token = localStorage.getItem('omc_token') || '';
let isRegisterMode = false;
let isCurrentAdmin = false;
let chatPollTimer = null;
const fmtBytes = b => b === 0 ? '0 Б' : (b / (1024 ** 3)).toFixed(2) + ' ГБ';

let adminUsersPage = 0;
const adminUsersLimit = 20;
let adminUsersSearch = "";
let adminUsersTotal = 0;

function checkPayBanner() {
  const params = new URLSearchParams(location.search);
  const p = params.get('pay');
  const el = document.getElementById('payBanner');
  if (p === 'success') {
    el.className = 'mb-4 p-3 rounded-lg border border-green-700 bg-green-950/60 text-green-300 text-sm';
    el.innerText = 'Оплата принята! Подписка обновится в течение нескольких секунд.';
  } else if (p === 'fail') {
    el.className = 'mb-4 p-3 rounded-lg border border-red-700 bg-red-950/60 text-red-300 text-sm';
    el.innerText = 'Оплата не завершена или отменена.';
  }
  if (!token && (params.get('mode') === 'register' || params.get('plan')) && !isRegisterMode) {
    toggleAuth();
  }
}

async function api(path, opts = {}, retry = true) {
  opts.headers = Object.assign({ 'Content-Type': 'application/json' }, opts.headers || {});
  if (token) opts.headers['Authorization'] = 'Bearer ' + token;
  const r = await fetch('/api/v1' + path, opts);
  if (r.status === 401 && retry) {
    const rt = localStorage.getItem('omc_refresh');
    const devId = localStorage.getItem('omc_dev');
    if (rt && devId) {
      try {
        const refreshRes = await fetch('/api/v1/auth/refresh', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({ refresh_token: rt, device_id: devId })
        });
        if (refreshRes.ok) {
          const data = await refreshRes.json();
          token = data.access_token;
          localStorage.setItem('omc_token', token);
          localStorage.setItem('omc_refresh', data.refresh_token);
          opts.headers['Authorization'] = 'Bearer ' + token;
          return api(path, opts, false);
        }
      } catch (e) { console.error('Refresh failed', e); }
    }
    localStorage.removeItem('omc_token');
    localStorage.removeItem('omc_refresh');
    location.reload();
    throw new Error('Сессия истекла');
  }
  const data = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(data.detail || 'Ошибка ' + r.status);
  return data;
}

function toggleAuth() {
  isRegisterMode = !isRegisterMode;
  document.getElementById('loginFields').classList.toggle('hidden', isRegisterMode);
  document.getElementById('registerFields').classList.toggle('hidden', !isRegisterMode);
  document.getElementById('authTitle').innerText = isRegisterMode ? 'Регистрация' : 'Вход в личный кабинет';
  document.getElementById('btnAuth').innerText = isRegisterMode ? 'Создать аккаунт' : 'Войти';
  document.getElementById('toggleAuthText').innerText = isRegisterMode ? 'Уже есть аккаунт? Войти' : 'Нет аккаунта? Зарегистрироваться';
  document.getElementById('loginErr').innerText = '';
  if (isRegisterMode) loadCaptcha();
}

async function loadCaptcha() {
  try {
    const res = await fetch('/api/v1/auth/captcha');
    if (!res.ok) throw new Error('Ошибка загрузки капчи');
    const blob = await res.blob();
    document.getElementById('captchaImage').src = URL.createObjectURL(blob);
    window.currentCaptchaId = res.headers.get('X-Captcha-Id');
  } catch (e) {
    document.getElementById('loginErr').innerText = 'Не удалось загрузить капчу. Обновите страницу.';
  }
}

async function doAuth() {
  const errEl = document.getElementById('loginErr');
  errEl.innerText = '';
  try {
    if (isRegisterMode) {
      if (!window.currentCaptchaId) throw new Error('Обновите капчу');
      const captchaAnswer = document.getElementById('regCaptcha').value.trim();
      if (!captchaAnswer) throw new Error('Введите код с картинки');
      const regLogin = document.getElementById('regLogin').value.trim();
      const regPass = document.getElementById('regPass').value;

      await api('/auth/register', {
        method: 'POST',
        body: JSON.stringify({
          login: regLogin,
          password: regPass,
          captcha_id: window.currentCaptchaId,
          captcha_answer: captchaAnswer
        })
      });
      document.getElementById('inpLogin').value = regLogin;
      document.getElementById('inpPass').value = regPass;
      toggleAuth();
      await doAuth();
    } else {
      let devId = localStorage.getItem('omc_dev');
      if (!devId) {
        devId = 'web-' + Math.random().toString(36).slice(2, 12);
        localStorage.setItem('omc_dev', devId);
      }
      const res = await api('/auth/login', {
        method: 'POST',
        body: JSON.stringify({
          login: document.getElementById('inpLogin').value.trim(),
          password: document.getElementById('inpPass').value,
          device_id: devId,
          device_name: 'Web Browser',
          platform: 'web'
        })
      });
      token = res.access_token;
      localStorage.setItem('omc_token', token);
      localStorage.setItem('omc_refresh', res.refresh_token);
      await loadCabinet();
    }
  } catch (e) {
    errEl.innerText = e.message;
    if (isRegisterMode) loadCaptcha();
  }
}

async function logout() {
  const rt = localStorage.getItem('omc_refresh');
  if (rt) {
    try {
      await fetch('/api/v1/auth/logout', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ refresh_token: rt })
      });
    } catch(e) {}
  }
  localStorage.removeItem('omc_token');
  localStorage.removeItem('omc_refresh');
  location.reload();
}

let pendingPlanId = null;

function buyPlan(planId) {
  pendingPlanId = planId;
  document.getElementById('payEmailErr').innerText = '';
  document.getElementById('payModal').classList.remove('hidden');
  setTimeout(() => document.getElementById('payEmailInput').focus(), 50);
}

function closePayModal() {
  pendingPlanId = null;
  document.getElementById('payModal').classList.add('hidden');
}

async function confirmBuyPlan() {
  if (!pendingPlanId) return;
  const email = document.getElementById('payEmailInput').value.trim();
  const errEl = document.getElementById('payEmailErr');
  errEl.innerText = '';

  if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    errEl.innerText = 'Введите корректный email для получения чека';
    return;
  }

  const btn = document.getElementById('btnConfirmPay');
  btn.disabled = true;
  btn.innerText = 'Создание платежа...';
  try {
    const res = await api('/payments', {
      method: 'POST',
      body: JSON.stringify({ plan_id: pendingPlanId, email })
    });
    if (res.redirect_url) {
      window.location.href = res.redirect_url;
    }
  } catch (e) {
    errEl.innerText = e.message;
  } finally {
    btn.disabled = false;
    btn.innerText = 'Перейти к оплате';
  }
}

function copySubUrl(platform) {
  if (!window.currentSubToken) return alert('Токен подписки не загружен');
  const base = `${location.origin}/api/v1/sub/${window.currentSubToken}`;
  const url = platform === 'ios' ? `${base}?format=json` : base;
  const label = platform === 'ios' ? 'iOS (Streisand / OneXray / v2RC)' : 'Android (v2rayNG)';
  navigator.clipboard.writeText(url)
    .then(() => alert(`Ссылка подписки для ${label} скопирована!`))
    .catch(() => prompt('Скопируйте ссылку вручную:', url));
}

async function rotateSubUrl() {
  if (!confirm('Старая ссылка JSON-подписки перестанет работать. Выпустить новую?')) return;
  try {
    const res = await api('/me/sub-token/rotate', { method: 'POST' });
    window.currentSubToken = res.sub_token;
    alert('Новая ссылка JSON-подписки выпущена!');
  } catch (e) { alert(e.message); }
}

async function removeDevice(id) {
  if (!confirm('Отвязать это устройство?')) return;
  try {
    await api('/me/devices/' + id, { method: 'DELETE' });
    await loadCabinet();
  } catch (e) { alert(e.message); }
}

async function loadCabinet() {
  checkPayBanner();
  if (!token) return;
  try {
    const me = await api('/me');
    document.getElementById('loginBox').classList.add('hidden');
    document.getElementById('userBox').classList.remove('hidden');
    document.getElementById('btnLogout').classList.remove('hidden');

    document.getElementById('uLogin').innerText = me.login;
    window.currentSubToken = me.sub_token || '';
    document.getElementById('uStatus').innerText = me.active ? 'АКТИВНА' : 'НЕ АКТИВНА';
    document.getElementById('uStatus').className = 'text-xl font-bold mt-1 ' + (me.active ? 'text-green-500' : 'text-red-500');
    document.getElementById('uExpires').innerText = me.expires_at ? 'До: ' + new Date(me.expires_at).toLocaleString() : 'Бессрочно';
    document.getElementById('uTraffic').innerText = fmtBytes(me.traffic_used);
    document.getElementById('uLimit').innerText = me.traffic_limit ? 'Лимит: ' + fmtBytes(me.traffic_limit) : 'Безлимит';
    document.getElementById('uDevices').innerText = me.devices.length + ' / ' + me.max_devices;

    const linksData = await api('/settings');
    document.getElementById('downloadLinks').innerHTML = `
      <a href="${linksData.download_win || '#'}" target="_blank" class="bg-zinc-800 hover:bg-zinc-700 px-4 py-2 rounded border border-zinc-700 flex items-center gap-2 transition cursor-pointer">🪟 Windows</a>
      <a href="${linksData.download_android || '#'}" target="_blank" class="bg-zinc-800 hover:bg-zinc-700 px-4 py-2 rounded border border-zinc-700 flex items-center gap-2 transition cursor-pointer">🤖 Android</a>
      <a href="${linksData.download_linux || '#'}" target="_blank" class="bg-zinc-800 hover:bg-zinc-700 px-4 py-2 rounded border border-zinc-700 flex items-center gap-2 transition cursor-pointer">🍎 iOS</a>
    `;

    document.getElementById('nodesList').innerHTML = me.nodes.map(n =>
      `<div class="flex justify-between bg-zinc-950 p-3 rounded border border-zinc-800">
        <span class="font-semibold">${n.name} <span class="text-xs text-zinc-500 uppercase">(${n.protocol})</span></span>
        <span class="text-zinc-400">↑ ${fmtBytes(n.up)} / ↓ ${fmtBytes(n.down)}</span>
      </div>`
    ).join('') || 'Нет привязанных серверов';

    document.getElementById('devicesList').innerHTML = me.devices.map(d =>
      `<div class="flex justify-between items-center bg-zinc-950 p-3 rounded border border-zinc-800">
        <div>
          <div class="font-semibold">${d.device_name} <span class="text-xs text-zinc-500">(${d.platform})</span></div>
          <div class="text-xs text-zinc-500">${new Date(d.last_seen_at).toLocaleString()}</div>
        </div>
        <button onclick="removeDevice(${d.id})" class="text-xs bg-zinc-800 hover:bg-red-800 px-2.5 py-1 rounded transition">Удалить</button>
      </div>`
    ).join('') || 'Нет устройств';

    const selectedPlanId = new URLSearchParams(location.search).get('plan');
    const plans = await api('/plans');
    document.getElementById('plansGrid').innerHTML = plans.map(p => {
      const isSelected = String(p.id) === selectedPlanId;
      return `
      <div class="bg-zinc-950 p-4 rounded-lg border ${isSelected ? 'border-red-500 ring-1 ring-red-500' : 'border-zinc-800'} flex flex-col justify-between">
        <div>
          <div class="font-bold text-base text-white">${p.title}</div>
          <div class="text-xs text-zinc-400 mt-1">${p.days} дн. · ${p.traffic_gb ? p.traffic_gb + ' ГБ' : 'Безлимит'}</div>
        </div>
        <button onclick="buyPlan(${p.id})" class="mt-4 w-full bg-red-700 hover:bg-red-600 py-1.5 rounded font-bold text-sm transition">
          Оплатить ${p.price} ₽
        </button>
      </div>`;
    }).join('') || 'Тарифы пока не добавлены администратором';

    isCurrentAdmin = !!me.is_admin;
    await initChat(me.active || me.is_admin);

    if (me.is_admin) {
      await loadAdmin();
    }
  } catch (e) {
    if (e.message !== 'Сессия истекла') console.error(e);
  }
}

const escHtml = s => String(s).replace(/[&<>"']/g, c => ({
  '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
}[c]));

async function initChat(hasAccess) {
  if (!hasAccess) {
    document.getElementById('chatLockedMsg').classList.remove('hidden');
    document.getElementById('chatActiveArea').classList.add('hidden');
    return;
  }
  document.getElementById('chatLockedMsg').classList.add('hidden');
  document.getElementById('chatActiveArea').classList.remove('hidden');
  await loadChatMessages(true);
  if (!chatPollTimer) {
    chatPollTimer = setInterval(() => {
      if (!document.hidden) loadChatMessages(false);
    }, 5000);
  }
}

async function loadChatMessages(scrollToBottom = false) {
  try {
    const res = await api('/chat/messages');
    document.getElementById('chatBannedNotice').classList.toggle('hidden', res.can_write);
    document.getElementById('chatForm').classList.toggle('hidden', !res.can_write);

    const box = document.getElementById('chatMessages');
    const wasAtBottom = box.scrollHeight - box.scrollTop - box.clientHeight < 40;

    if (!res.items.length) {
      box.innerHTML = '<div class="text-xs text-zinc-500">Сообщений пока нет. Напишите первым!</div>';
      return;
    }

    box.innerHTML = res.items.map(m => {
      const time = new Date(m.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
      const adminBadge = m.is_admin
        ? '<span class="ml-1.5 text-[10px] font-bold uppercase px-1.5 py-0.5 rounded bg-red-950 text-red-400 border border-red-800">ADMIN</span>'
        : '';
      const nameClass = m.is_admin ? 'text-red-400 font-bold' : 'text-zinc-200 font-semibold';
      const msgBorder = m.is_admin ? 'border-red-900/50 bg-red-950/10' : 'border-zinc-800/80 bg-zinc-900/60';

      let modBtns = '';
      if (isCurrentAdmin) {
        const banBtn = !m.is_admin
          ? (m.is_banned
              ? `<button onclick="toggleChatBan(${m.user_id}, false)" class="text-[11px] text-emerald-400 hover:underline ml-2">Разбан</button>`
              : `<button onclick="toggleChatBan(${m.user_id}, true)" class="text-[11px] text-amber-400 hover:underline ml-2">Бан</button>`)
          : '';
        modBtns = `
          <span class="ml-2">
            ${banBtn}
            <button onclick="deleteChatMsg(${m.id})" class="text-[11px] text-red-400 hover:underline ml-2" title="Удалить сообщение">Удалить</button>
          </span>`;
      }

      return `
        <div class="p-2.5 rounded border ${msgBorder}">
          <div class="flex justify-between items-center text-xs mb-1">
            <div><span class="${nameClass}">${escHtml(m.login)}</span>${adminBadge}</div>
            <div class="text-zinc-500 flex items-center">${time}${modBtns}</div>
          </div>
          <div class="text-zinc-300 break-words whitespace-pre-wrap">${escHtml(m.text)}</div>
        </div>`;
    }).join('');

    if (scrollToBottom || wasAtBottom) {
      box.scrollTop = box.scrollHeight;
    }
  } catch (e) {
    console.error('Chat error:', e);
  }
}

async function sendChatMsg() {
  const inp = document.getElementById('chatInput');
  const text = inp.value.trim();
  if (!text) return;
  inp.value = '';
  try {
    await api('/chat/messages', { method: 'POST', body: JSON.stringify({ text }) });
    await loadChatMessages(true);
  } catch (e) {
    inp.value = text;
    alert(e.message);
  }
}

async function deleteChatMsg(id) {
  try {
    await api('/chat/messages/' + id, { method: 'DELETE' });
    await loadChatMessages(false);
  } catch (e) { alert(e.message); }
}

async function toggleChatBan(userId, ban) {
  const msg = ban
    ? 'Забанить пользователя в чате и удалить все его сообщения?'
    : 'Разблокировать пользователя в чате?';
  if (!confirm(msg)) return;
  try {
    if (ban) {
      await api(`/chat/ban/${userId}?purge=true`, { method: 'POST' });
    } else {
      await api(`/chat/ban/${userId}`, { method: 'DELETE' });
    }
    await loadChatMessages(false);
    if (typeof loadAdminUsers === 'function') await loadAdminUsers();
  } catch (e) { alert(e.message); }
}

async function loadAdmin() {
  document.getElementById('adminBox').classList.remove('hidden');
  const [nodes, plans, adminSettings] = await Promise.all([
    api('/admin/nodes'),
    api('/admin/plans'),
    api('/admin/settings')
  ]);

  document.getElementById('sWin').value = adminSettings.download_win || '';
  document.getElementById('sAndroid').value = adminSettings.download_android || '';
  document.getElementById('sIos').value = adminSettings.download_linux || '';
  document.getElementById('sChatDays').value = adminSettings.chat_retention_days || '30';
  document.getElementById('sChatMax').value = adminSettings.chat_max_messages || '500';

  document.getElementById('adminPlans').innerHTML = plans.map(p =>
    `<div class="flex justify-between items-center bg-zinc-900 px-2 py-1 rounded">
      <span>${p.title} (${p.price} ₽)</span>
      <button onclick="delPlan(${p.id})" class="text-red-400 hover:text-red-300">Удалить</button>
    </div>`
  ).join('');

  document.getElementById('adminNodes').innerHTML = nodes.map(n =>
    `<div class="bg-zinc-950 p-3 rounded border border-zinc-800 flex flex-col md:flex-row justify-between md:items-center gap-2">
      <div>
        <b>[ID: ${n.id}] ${n.name}</b> · ${n.public_domain}:${n.public_port} · Inbound #${n.inbound_id} (${n.protocol})
        <div class="text-zinc-500 break-all">${n.panel_url}</div>
      </div>
      <div class="flex gap-2 shrink-0">
        <button onclick="testNode(${n.id})" class="bg-zinc-800 hover:bg-zinc-700 px-2.5 py-1 rounded transition">Test 3x-ui</button>
        <button onclick="delNode(${n.id})" class="bg-red-900/60 hover:bg-red-800 px-2.5 py-1 rounded transition">Удалить</button>
      </div>
    </div>`
  ).join('') || 'Ноды не добавлены';

  await loadAdminUsers();
}

async function loadAdminUsers() {
  const res = await api(`/admin/users?search=${encodeURIComponent(adminUsersSearch)}&skip=${adminUsersPage * adminUsersLimit}&limit=${adminUsersLimit}`);
  adminUsersTotal = res.total;
  document.getElementById('adminUsers').innerHTML = res.items.map(u =>
    `<div class="bg-zinc-950 p-3 rounded border border-zinc-800 flex flex-col lg:flex-row flex-wrap justify-between lg:items-center gap-3">
      <div>
        <b>${u.login}</b> (ID: ${u.id}) · ${u.is_active ? 'Активен' : 'Заблокирован'} ${u.chat_banned ? '<span class="text-red-400">[Бан чата]</span>' : ''} · Трафик: ${fmtBytes(u.traffic_used)}
        <div class="text-zinc-500 mt-1">До: ${u.expires_at ? new Date(u.expires_at).toLocaleString() : '∞'} | Ноды: ${u.nodes.map(n => `${n.name} [${n.synced ? 'OK' : n.error || 'Wait'}]`).join(', ') || 'нет'}</div>
      </div>
      <div class="flex flex-wrap gap-2 shrink-0">
        <button onclick="addDays(${u.id}, 30)" class="bg-zinc-800 hover:bg-zinc-700 px-2 py-1 rounded transition">+30д</button>
        ${!u.is_admin ? `<button onclick="toggleChatBan(${u.id}, ${!u.chat_banned})" class="bg-zinc-800 hover:bg-zinc-700 px-2 py-1 rounded transition">${u.chat_banned ? 'Разбан чата' : 'Бан чата'}</button>` : ''}
        <button onclick="editTraffic(${u.id}, ${u.traffic_limit / (1024**3)})" class="bg-zinc-800 hover:bg-zinc-700 px-2 py-1 rounded transition">Трафик</button>
        <button onclick="resyncUser(${u.id})" class="bg-zinc-800 hover:bg-zinc-700 px-2 py-1 rounded transition">Sync</button>
        <button onclick="delUser(${u.id})" class="bg-red-900/60 hover:bg-red-800 px-2 py-1 rounded transition">Удалить</button>
      </div>
    </div>`
  ).join('') || 'Пользователи не найдены';

  const maxPage = Math.max(0, Math.ceil(adminUsersTotal / adminUsersLimit) - 1);
  document.getElementById('adminUsersPageInfo').innerText = `Стр. ${adminUsersPage + 1} из ${maxPage + 1} (Всего: ${adminUsersTotal})`;
}

function searchAdminUsers() {
  adminUsersSearch = document.getElementById('adminSearchInput').value.trim();
  adminUsersPage = 0;
  loadAdminUsers();
}

function changeAdminUsersPage(delta) {
  const maxPage = Math.max(0, Math.ceil(adminUsersTotal / adminUsersLimit) - 1);
  adminUsersPage = Math.max(0, Math.min(adminUsersPage + delta, maxPage));
  loadAdminUsers();
}

async function addNode() {
  try {
    await api('/admin/nodes', {
      method: 'POST',
      body: JSON.stringify({
        name: document.getElementById('nName').value,
        panel_url: document.getElementById('nUrl').value,
        api_token: document.getElementById('nToken').value,
        inbound_id: parseInt(document.getElementById('nInb').value),
        public_domain: document.getElementById('nDom').value,
        public_port: parseInt(document.getElementById('nPort').value),
        verify_tls: document.getElementById('nTls').checked
      })
    });
    await loadAdmin();
  } catch (e) { alert(e.message); }
}

async function testNode(id) {
  try {
    const res = await api(`/admin/nodes/${id}/test`, { method: 'POST' });
    const list = res.inbounds.map(i => `#${i.id}: ${i.remark} (${i.protocol}:${i.port})`).join('\n');
    alert('Связь с 3x-ui установлена!\nДоступные инбаунды:\n' + (list || 'список пуст'));
  } catch (e) { alert('Ошибка связи с 3x-ui: ' + e.message); }
}

async function delNode(id) {
  if (!confirm('Удалить ноду из контроллера?')) return;
  await api(`/admin/nodes/${id}`, { method: 'DELETE' });
  await loadAdmin();
}

async function addPlan() {
  try {
    await api('/admin/plans', {
      method: 'POST',
      body: JSON.stringify({
        title: document.getElementById('pTitle').value,
        days: parseInt(document.getElementById('pDays').value),
        traffic_gb: parseInt(document.getElementById('pGb').value),
        price: parseFloat(document.getElementById('pPrice').value)
      })
    });
    await loadAdmin();
  } catch (e) { alert(e.message); }
}

async function delPlan(id) {
  await api(`/admin/plans/${id}`, { method: 'DELETE' });
  await loadAdmin();
}

async function addUser() {
  try {
    const raw = document.getElementById('cuNodes').value.trim();
    const nIds = raw ? raw.split(',').map(s => parseInt(s.trim())).filter(Boolean) : [];
    const res = await api('/admin/users', {
      method: 'POST',
      body: JSON.stringify({
        login: document.getElementById('cuLogin').value,
        password: document.getElementById('cuPass').value,
        days: parseInt(document.getElementById('cuDays').value),
        traffic_gb: parseInt(document.getElementById('cuGb').value),
        node_ids: nIds
      })
    });
    alert('Создан! Ошибки sync: ' + (res.sync_errors.length ? res.sync_errors.join('; ') : 'нет'));
    await loadAdmin();
  } catch (e) { alert(e.message); }
}

async function addDays(id, days) {
  await api(`/admin/users/${id}`, { method: 'PATCH', body: JSON.stringify({ add_days: days }) });
  await loadAdminUsers();
}

async function editTraffic(id, currentGb) {
  const val = prompt('Введите новый лимит трафика в ГБ (0 = безлимит):', currentGb);
  if (val !== null) {
    try {
      await api(`/admin/users/${id}`, {
        method: 'PATCH',
        body: JSON.stringify({ traffic_gb: parseInt(val) })
      });
      await loadAdminUsers();
    } catch (e) { alert(e.message); }
  }
}

async function resyncUser(id) {
  const res = await api(`/admin/users/${id}/sync`, { method: 'POST' });
  alert('Sync завершён. Ошибки: ' + (res.sync_errors.length ? res.sync_errors.join('; ') : 'нет'));
  await loadAdminUsers();
}

async function delUser(id) {
  if (!confirm('Удалить пользователя и его аккаунты на всех нодах?')) return;
  await api(`/admin/users/${id}`, { method: 'DELETE' });
  await loadAdminUsers();
}

async function saveSettings() {
  try {
    await api('/admin/settings', { method: 'POST', body: JSON.stringify({ key: 'download_win', value: document.getElementById('sWin').value }) });
    await api('/admin/settings', { method: 'POST', body: JSON.stringify({ key: 'download_android', value: document.getElementById('sAndroid').value }) });
    await api('/admin/settings', { method: 'POST', body: JSON.stringify({ key: 'download_linux', value: document.getElementById('sLinux').value }) });
    await api('/admin/settings', { method: 'POST', body: JSON.stringify({ key: 'chat_retention_days', value: document.getElementById('sChatDays').value || '30' }) });
    await api('/admin/settings', { method: 'POST', body: JSON.stringify({ key: 'chat_max_messages', value: document.getElementById('sChatMax').value || '500' }) });
    alert('Настройки сохранены!');
  } catch (e) { alert(e.message); }
}

loadCabinet();
</script>
</body>
</html>
""".replace("__FOOTER__", FOOTER_HTML)


@router.get("/", response_class=HTMLResponse)
async def landing_page():
    return LANDING_HTML


@router.get("/cabinet", response_class=HTMLResponse)
async def cabinet_page():
    return CABINET_HTML


@router.get("/offer", response_class=HTMLResponse)
async def offer_page():
    return OFFER_HTML


@router.get("/privacy", response_class=HTMLResponse)
async def privacy_page():
    return PRIVACY_HTML
