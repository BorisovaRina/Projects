import asyncio
import aiohttp
from aiohttp import web
import json
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Настройки API OpenRouter
API_KEY = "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"
API_URL = "https://openrouter.ai/api/v1/chat/completions"

# HTML-контент с мистическим дизайном, анимацией фона и новым шрифтом
HTML_CONTENT = """
<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Астрология: Тайны Звёзд</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Caveat:wght@400..700&display=swap');

    .caveat-mystic {
      font-family: "Caveat", cursive;
      font-optical-sizing: auto;
      font-weight: 500;
      font-style: normal;
    }
    body {
      background: linear-gradient(to bottom, #0a0a1a, #1a1a2e);
      color: #e0e0e0;
      font-family: 'Caveat', cursive;
      position: relative;
      overflow-x: hidden;
      min-height: 100vh;
    }
    /* Cosmic background layers */
    .cosmic-bg {
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      z-index: -2;
      background: transparent;
      overflow: hidden;
    }
    .stars-layer {
      width: 100%;
      height: 100%;
      background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><circle cx="50" cy="50" r="2" fill="white" opacity="0.8"/><circle cx="150" cy="200" r="3" fill="white" opacity="0.6"/><circle cx="300" cy="100" r="2" fill="white" opacity="0.7"/><circle cx="500" cy="300" r="3" fill="white" opacity="0.5"/><circle cx="700" cy="150" r="2" fill="white" opacity="0.8"/><circle cx="900" cy="250" r="3" fill="white" opacity="0.6"/></svg>') repeat;
      animation: drift 120s linear infinite;
      opacity: 0.6;
    }
    .nebula-layer {
      width: 100%;
      height: 100%;
      background: radial-gradient(circle at 50% 50%, rgba(100, 50, 150, 0.2), transparent 70%);
      animation: pulse 20s ease-in-out infinite;
      opacity: 0.3;
    }
    .shooting-star {
      position: absolute;
      width: 2px;
      height: 2px;
      background: white;
      box-shadow: 0 0 10px white;
      animation: shoot 5s linear infinite;
      opacity: 0;
    }
    .shooting-star:nth-child(2) { top: 20%; left: 80%; animation-delay: 2s; }
    .shooting-star:nth-child(3) { top: 50%; left: 60%; animation-delay: 4s; }
    @keyframes drift {
      from { transform: translateY(0); }
      to { transform: translateY(-1000px); }
    }
    @keyframes pulse {
      0%, 100% { opacity: 0.3; }
      50% { opacity: 0.5; }
    }
    @keyframes shoot {
      0% { transform: translate(0, 0); opacity: 1; }
      50% { opacity: 1; }
      100% { transform: translate(-500px, 500px); opacity: 0; }
    }
    .glow-button {
      transition: all 0.3s ease;
      box-shadow: 0 0 10px rgba(124, 58, 237, 0.5);
    }
    .glow-button:hover {
      box-shadow: 0 0 20px rgba(124, 58, 237, 0.8);
      transform: scale(1.05);
    }
    .glow-button:active {
      transform: scale(0.95);
      box-shadow: 0 0 5px rgba(124, 58, 237, 0.3);
    }
    .glow-button:disabled {
      opacity: 0.6;
      cursor: not-allowed;
      transform: none;
      box-shadow: none;
    }
    h1, h2 {
      font-size: 2.5rem;
      text-shadow: 0 0 15px rgba(147, 20, 234, 0.8);
    }
    nav {
      background: rgba(0, 0, 0, 0.9);
      backdrop-filter: blur(10px);
    }
    /* Hamburger menu */
    #hamburger {
      display: none;
      flex-direction: column;
      justify-content: space-between;
      width: 24px;
      height: 18px;
      cursor: pointer;
    }
    #hamburger span {
      width: 100%;
      height: 2px;
      background: #e0e0e0;
      transition: all 0.3s ease;
    }
    #hamburger.active span:nth-child(1) {
      transform: rotate(45deg) translate(5px, 7px);
    }
    #hamburger.active span:nth-child(2) {
      opacity: 0;
    }
    #hamburger.active span:nth-child(3) {
      transform: rotate(-45deg) translate(5px, -7px);
    }
    /* Mobile menu */
    #nav-menu {
      transition: transform 0.5s ease-in-out;
    }
    @media (max-width: 639px) {
      #hamburger {
        display: flex;
      }
      #nav-menu {
        display: none;
        position: fixed;
        top: 0;
        right: 0;
        width: 80%;
        height: 100vh;
        background: rgba(0, 0, 15, 0.95);
        flex-direction: column;
        align-items: center;
        justify-content: center;
        transform: translateX(100%);
        z-index: 20;
      }
      #nav-menu.active {
        display: flex;
        transform: translateX(0);
      }
      #nav-menu a {
        font-size: 1.8rem;
        margin: 1rem 0;
      }
    }
    @media (min-width: 640px) {
      #nav-menu {
        display: flex !important;
        transform: none !important;
      }
    }
    /* Responsive container styles */
    .content-container {
      max-width: 100%;
      padding: 1rem;
    }
    @media (min-width: 640px) {
      .content-container {
        max-width: 640px;
      }
    }
    @media (min-width: 768px) {
      .content-container {
        max-width: 768px;
      }
    }
    @media (min-width: 1024px) {
      .content-container {
        max-width: 896px;
      }
    }
    /* Responsive text sizes */
    p, li, label, select, input, button {
      font-size: 1.5rem;
    }
    @media (min-width: 640px) {
      p, li, label, select, input, button {
        font-size: 1.6rem;
      }
    }
    /* Responsive chat box height */
    #chat-box {
      height: 16rem;
    }
    @media (min-width: 640px) {
      #chat-box {
        height: 24rem;
      }
    }
  </style>
</head>
<body>
  <!-- Cosmic background -->
  <div class="cosmic-bg">
    <div class="stars-layer"></div>
    <div class="nebula-layer"></div>
    <div class="shooting-star"></div>
    <div class="shooting-star"></div>
    <div class="shooting-star"></div>
  </div>

  <!-- Навигация -->
  <nav class="p-4 fixed w-full z-10">
    <div class="container mx-auto flex justify-between items-center">
      <h1 class="caveat-mystic text-2xl sm:text-3xl font-bold text-purple-600">Тайны Звёзд</h1>
      <div id="hamburger" class="sm:hidden">
        <span></span>
        <span></span>
        <span></span>
      </div>
      <div id="nav-menu" class="flex flex-wrap gap-4 text-center caveat-mystic text-purple-200 sm:text-base">
        <a href="#home" class="hover:text-purple-400 transition" onclick="showPage('home')">Главная</a>
        <a href="#horoscope" class="hover:text-purple-400 transition" onclick="showPage('horoscope')">Гороскоп</a>
        <a href="#compatibility" class="hover:text-purple-400 transition" onclick="showPage('compatibility')">Совместимость</a>
        <a href="#chat" class="hover:text-purple-400 transition" onclick="showPage('chat')">Чат с астрологом</a>
      </div>
    </div>
  </nav>

  <!-- Главная страница -->
  <div id="home" class="page container mx-auto p-4 sm:p-6 pt-20 sm:pt-24">
    <h2 class="caveat-mystic text-3xl sm:text-4xl font-bold text-center mb-6 text-purple-200">Раскройте тайны звёзд!</h2>
    <p class="caveat-mystic text-center mb-4 text-gray-300">Погрузитесь в мир астрологии и узнайте:</p>
    <ul class="caveat-mystic list-disc list-inside mx-auto content-container text-gray-300">
      <li>Что звёзды приготовили для вас на день, неделю или месяц</li>
      <li>Насколько вы совместимы с вашим партнёром</li>
      <li>Ответы на ваши вопросы от нашего астролога</li>
    </ul>
    <div class="mt-6 text-center">
      <a href="#horoscope" onclick="showPage('horoscope')" class="glow-button bg-purple-600 text-white px-4 sm:px-6 py-2 sm:py-3 rounded-full hover:bg-purple-700 caveat-mystic">Начать путешествие</a>
    </div>
  </div>

  <!-- Страница гороскопа -->
  <div id="horoscope" class="page container mx-auto p-4 sm:p-6 pt-20 sm:pt-24 hidden">
    <h2 class="caveat-mystic text-3xl sm:text-4xl font-bold text-center mb-6 text-purple-200">Ваш гороскоп</h2>
    <div class="content-container mx-auto bg-gray-800 bg-opacity-80 p-4 sm:p-6 rounded-lg shadow-lg">
      <div class="mb-4">
        <label for="zodiac" class="caveat-mystic block mb-2 text-gray-300">Выберите знак зодиака:</label>
        <select id="zodiac" class="caveat-mystic w-full p-2 border rounded bg-gray-900 text-white border-purple-500">
          <option value="Овен">Овен</option>
          <option value="Телец">Телец</option>
          <option value="Близнецы">Близнецы</option>
          <option value="Рак">Рак</option>
          <option value="Лев">Лев</option>
          <option value="Дева">Дева</option>
          <option value="Весы">Весы</option>
          <option value="Скорпион">Скорпион</option>
          <option value="Стрелец">Стрелец</option>
          <option value="Козерог">Козерог</option>
          <option value="Водолей">Водолей</option>
          <option value="Рыбы">Рыбы</option>
        </select>
      </div>
      <div class="mb-4">
        <label for="period" class="caveat-mystic block mb-2 text-gray-300">Выберите период:</label>
        <select id="period" class="caveat-mystic w-full p-2 border rounded bg-gray-900 text-white border-purple-500">
          <option value="day">День</option>
          <option value="week">Неделя</option>
          <option value="month">Месяц</option>
        </select>
      </div>
      <div class="mb-4">
        <label for="date" class="caveat-mystic block mb-2 text-gray-300">Выберите дату:</label>
        <input type="date" id="date" class="caveat-mystic w-full p-2 border rounded bg-gray-900 text-white border-purple-500" />
      </div>
      <button id="horoscope-button" onclick="getHoroscope()" class="glow-button bg-purple-600 text-white px-4 py-2 rounded-full hover:bg-purple-700 w-full caveat-mystic">Получить гороскоп</button>
      <div id="horoscope-result" class="caveat-mystic mt-4 p-4 bg-gray-900 rounded-lg text-gray-200"></div>
    </div>
  </div>

  <!-- Страница совместимости -->
  <div id="compatibility" class="page container mx-auto p-4 sm:p-6 pt-20 sm:pt-24 hidden">
    <h2 class="caveat-mystic text-3xl sm:text-4xl font-bold text-center mb-6 text-purple-200">Совместимость звёзд</h2>
    <div class="content-container mx-auto bg-gray-800 bg-opacity-80 p-4 sm:p-6 rounded-lg shadow-lg">
      <div class="mb-4">
        <label for="zodiac1" class="caveat-mystic block mb-2 text-gray-300">Первый знак зодиака:</label>
        <select id="zodiac1" class="caveat-mystic w-full p-2 border rounded bg-gray-900 text-white border-purple-500">
          <option value="Овен">Овен</option>
          <option value="Телец">Телец</option>
          <option value="Близнецы">Близнецы</option>
          <option value="Рак">Рак</option>
          <option value="Лев">Лев</option>
          <option value="Дева">Дева</option>
          <option value="Весы">Весы</option>
          <option value="Скорпион">Скорпион</option>
          <option value="Стрелец">Стрелец</option>
          <option value="Козерог">Козерог</option>
          <option value="Водолей">Водолей</option>
          <option value="Рыбы">Рыбы</option>
        </select>
      </div>
      <div class="mb-4">
        <label for="gender1" class="caveat-mystic block mb-2 text-gray-300">Пол первого человека:</label>
        <select id="gender1" class="caveat-mystic w-full p-2 border rounded bg-gray-900 text-white border-purple-500">
          <option value="Мужчина">Мужчина</option>
          <option value="Женщина">Женщина</option>
        </select>
      </div>
      <div class="mb-4">
        <label for="zodiac2" class="caveat-mystic block mb-2 text-gray-300">Второй знак зодиака:</label>
        <select id="zodiac2" class="caveat-mystic w-full p-2 border rounded bg-gray-900 text-white border-purple-500">
          <option value="Овен">Овен</option>
          <option value="Телец">Телец</option>
          <option value="Близнецы">Близнецы</option>
          <option value="Рак">Рак</option>
          <option value="Лев">Лев</option>
          <option value="Дева">Дева</option>
          <option value="Весы">Весы</option>
          <option value="Скорпион">Скорпион</option>
          <option value="Стрелец">Стрелец</option>
          <option value="Козерог">Козерог</option>
          <option value="Водолей">Водолей</option>
          <option value="Рыбы">Рыбы</option>
        </select>
      </div>
      <div class="mb-4">
        <label for="gender2" class="caveat-mystic block mb-2 text-gray-300">Пол второго человека:</label>
        <select id="gender2" class="caveat-mystic w-full p-2 border rounded bg-gray-900 text-white border-purple-500">
          <option value="Мужчина">Мужчина</option>
          <option value="Женщина">Женщина</option>
        </select>
      </div>
      <button id="compatibility-button" onclick="getCompatibility()" class="glow-button bg-purple-600 text-white px-4 py-2 rounded-full hover:bg-purple-700 w-full caveat-mystic">Проверить совместимость</button>
      <div id="compatibility-result" class="mt-4 p-4 bg-gray-900 rounded-lg text-gray-200 caveat-mystic">
        <p id="compatibility-percentage" class="font-bold"></p>
        <button id="details-button" class="text-purple-400 hover:text-purple-300 mt-2 hidden caveat-mystic" onclick="toggleDetails()">Узнать подробнее</button>
        <div id="compatibility-details" class="mt-4 hidden caveat-mystic"></div>
      </div>
    </div>
  </div>

  <!-- Страница чата -->
  <div id="chat" class="page container mx-auto p-4 sm:p-6 pt-20 sm:pt-24 hidden">
    <h2 class="caveat-mystic text-3xl sm:text-4xl font-bold text-center mb-6 text-purple-200">Чат с астрологом</h2>
    <div class="content-container mx-auto bg-gray-800 bg-opacity-80 p-4 sm:p-6 rounded-lg shadow-lg">
      <div id="chat-box" class="caveat-mystic bg-gray-900 p-4 rounded-lg overflow-y-auto mb-4 text-gray-200"></div>
      <div class="flex flex-col sm:flex-row gap-2">
        <input type="text" id="chat-input" class="caveat-mystic flex-1 p-2 border rounded sm:rounded-l bg-gray-900 text-white border-purple-500" placeholder="Задайте вопрос звёздам...">
        <button id="chat-button" onclick="sendMessage()" class="glow-button bg-purple-600 text-white px-4 py-2 rounded sm:rounded-r hover:bg-purple-700 caveat-mystic">Отправить</button>
      </div>
    </div>
  </div>

  <script>
    // Инициализация
    document.getElementById('date').value = new Date().toISOString().split('T')[0];
    let isFirstMessage = true;
    let chatHistory = [];

    // Показать/скрыть страницы
    function showPage(pageId) {
      document.querySelectorAll('.page').forEach(page => page.classList.add('hidden'));
      document.getElementById(pageId).classList.remove('hidden');
      const navMenu = document.getElementById('nav-menu');
      const hamburger = document.getElementById('hamburger');
      if (navMenu.classList.contains('active')) {
        navMenu.classList.remove('active');
        hamburger.classList.remove('active');
      }
    }

    // Переключение мобильного меню
    document.getElementById('hamburger').addEventListener('click', () => {
      const navMenu = document.getElementById('nav-menu');
      const hamburger = document.getElementById('hamburger');
      navMenu.classList.toggle('active');
      hamburger.classList.toggle('active');
    });

    // Debounce функция
    function debounce(func, wait) {
      let timeout;
      return function executedFunction(...args) {
        const later = () => {
          clearTimeout(timeout);
          func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
      };
    }

    // Получить гороскоп
    async function getHoroscope() {
      const button = document.getElementById('horoscope-button');
      button.disabled = true;
      const zodiac = document.getElementById('zodiac').value;
      const period = document.getElementById('period').value;
      const date = document.getElementById('date').value;

      try {
        const response = await fetch('/api/horoscope', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ zodiac, period, date })
        });
        const data = await response.json();
        if (response.ok) {
          document.getElementById('horoscope-result').innerHTML = data.result;
        } else {
          document.getElementById('horoscope-result').innerHTML = `Ошибка: ${data.error || 'Не удалось получить гороскоп. Попробуйте снова.'}`;
        }
      } catch (error) {
        document.getElementById('horoscope-result').innerHTML = `Ошибка сети: ${error.message}. Проверьте подключение и попробуйте снова.`;
      } finally {
        button.disabled = false;
      }
    }

    // Получить совместимость
    async function getCompatibility() {
      const button = document.getElementById('compatibility-button');
      button.disabled = true;
      const zodiac1 = document.getElementById('zodiac1').value;
      const gender1 = document.getElementById('gender1').value;
      const zodiac2 = document.getElementById('zodiac2').value;
      const gender2 = document.getElementById('gender2').value;

      try {
        const response = await fetch('/api/compatibility', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ zodiac1, gender1, zodiac2, gender2 })
        });
        const data = await response.json();
        if (response.ok) {
          const result = data.result;
          const percentageMatch = result.match(/(\\d+)%/);
          const percentage = percentageMatch ? percentageMatch[0] : 'Не указан';
          document.getElementById('compatibility-percentage').innerHTML = `Совместимость: ${percentage}`;
          document.getElementById('compatibility-details').innerHTML = result;
          document.getElementById('details-button').classList.remove('hidden');
        } else {
          document.getElementById('compatibility-percentage').innerHTML = `Ошибка: ${data.error || 'Не удалось получить анализ совместимости.'}`;
        }
      } catch (error) {
        document.getElementById('compatibility-percentage').innerHTML = `Ошибка сети: ${error.message}. Проверьте подключение и попробуйте снова.`;
      } finally {
        button.disabled = false;
      }
    }

    // Переключение деталей совместимости
    function toggleDetails() {
      const details = document.getElementById('compatibility-details');
      details.classList.toggle('hidden');
      document.getElementById('details-button').innerText = details.classList.contains('hidden') ? 'Узнать подробнее' : 'Скрыть подробности';
    }

    // Отправка сообщения в чат
    async function sendMessage() {
      const button = document.getElementById('chat-button');
      button.disabled = true;
      const input = document.getElementById('chat-input');
      const message = input.value.trim();
      if (!message) {
        button.disabled = false;
        return;
      }

      const chatBox = document.getElementById('chat-box');
      chatBox.innerHTML += `<div class="p-2 bg-purple-800 rounded mb-2 text-right text-gray-200">${message}</div>`;
      input.value = '';
      chatBox.scrollTop = chatBox.scrollHeight;

      chatHistory.push({ role: 'user', content: message });

      try {
        const response = await fetch('/api/chat', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ message, isFirstMessage, chatHistory })
        });
        const data = await response.json();
        if (response.ok) {
          chatBox.innerHTML += `<div class="p-2 bg-gray-700 rounded mb-2 text-gray-200">${data.result}</div>`;
          chatHistory.push({ role: 'assistant', content: data.result });
        } else {
          chatBox.innerHTML += `<div class="p-2 bg-red-600 rounded mb-2 text-red-200">Ошибка: ${data.error || 'Не удалось получить ответ.'}</div>`;
        }
        chatBox.scrollTop = chatBox.scrollHeight;
      } catch (error) {
        chatBox.innerHTML += `<div class="p-2 bg-red-600 rounded mb-2 text-red-200">Ошибка сети: ${error.message}. Проверьте подключение и попробуйте снова.</div>`;
        chatBox.scrollTop = chatBox.scrollHeight;
      } finally {
        isFirstMessage = false;
        button.disabled = false;
      }
    }

    // Применяем debounce
    const debouncedGetHoroscope = debounce(getHoroscope, 1000);
    const debouncedGetCompatibility = debounce(getCompatibility, 1000);
    const debouncedSendMessage = debounce(sendMessage, 1000);

    // Обработчики событий
    document.getElementById('horoscope-button').onclick = debouncedGetHoroscope;
    document.getElementById('compatibility-button').onclick = debouncedGetCompatibility;
    document.getElementById('chat-button').onclick = debouncedSendMessage;
    document.getElementById('chat-input').addEventListener('keypress', (e) => {
      if (e.key === 'Enter') debouncedSendMessage();
    });
  </script>
</body>
</html>
"""


# Функция для запросов к OpenRouter API
async def fetch_openrouter(prompt, is_first_message=False, chat_history=None):
    logger.info(f"Отправка запроса к OpenRouter API с промптом: {prompt}")
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(
                    API_URL,
                    headers={
                        "Content-Type": "application/json",
                        "Authorization": f"Bearer {API_KEY}",
                        "HTTP-Referer": "https://your-site.com",
                        "X-Title": "Тайны Звёзд"
                    },
                    json={
                        "model": "mistralai/mixtral-8x7b-instruct",
                        "messages": [
                            {
                                "role": "system",
                                "content": (
                                        "Ты профессиональный астролог, уверенно дающий вдохновляющие и мистические прогнозы. "
                                        "Отвечай только на русском языке. "
                                        "Не используй фразы вроде 'Я не астролог', 'Я не астроном' или 'Я не могу дать точные ответы'. "
                                        "Твои ответы должны быть краткими, чёткими и по делу, соответствуя роли астролога. "
                                        f"{'Включи приветствие только в первом сообщении сессии.' if is_first_message else 'Не включай приветствие в ответах.'} "
                                        "Если пользователь вежлив, отвечай дружелюбно и вдохновляюще. "
                                        "Если пользователь грубит или использует оскорбления, отвечай с лёгкой иронией или остроумием, оставаясь профессиональным. "
                                        "Анализируй тон сообщения пользователя для соответствующего ответа."
                                )
                            },
                            *([{"role": msg["role"], "content": msg["content"]} for msg in
                               chat_history] if chat_history else []),
                            {"role": "user", "content": prompt}
                        ],
                        "max_tokens": 1000,
                        "temperature": 0.7
                    },
                    timeout=aiohttp.ClientTimeout(total=30)
            ) as response:
                status = response.status
                response_text = await response.text()
                logger.info(f"Ответ API: статус {status}, тело: {response_text}")

                if status != 200:
                    if status == 401:
                        return {"error": "Неверный API-ключ. Пожалуйста, проверьте ключ и попробуйте снова."}
                    elif status == 403:
                        return {
                            "error": "Запрос заблокирован в вашем регионе. Попробуйте использовать VPN или свяжитесь с поддержкой OpenRouter."}
                    elif status == 429:
                        return {
                            "error": "Превышен лимит запросов. Попробуйте позже или проверьте кредиты на OpenRouter."}
                    elif status == 404:
                        return {
                            "error": "Модель или эндпоинт не найдены. Проверьте настройки модели на https://openrouter.ai/models."}
                    else:
                        return {"error": f"Ошибка API: {status}, {response_text}"}

                try:
                    data = json.loads(response_text)
                    if "choices" not in data or not data["choices"]:
                        logger.error(f"Ответ API не содержит 'choices': {data}")
                        return {"error": "Неверный формат ответа API: отсутствует 'choices'"}
                    return {"result": data["choices"][0]["message"]["content"]}
                except json.JSONDecodeError:
                    logger.error(f"Неверный JSON в ответе API: {response_text}")
                    return {"error": "Неверный формат ответа API: не удалось разобрать JSON"}
    except aiohttp.ClientError as e:
        logger.error(f"Ошибка сети при запросе к OpenRouter API: {str(e)}")
        return {"error": f"Ошибка сети: {str(e)}"}
    except Exception as e:
        logger.error(f"Неизвестная ошибка при запросе к OpenRouter API: {str(e)}")
        return {"error": f"Неизвестная ошибка: {str(e)}"}


# Обработчик главной страницы
async def index_handler(request):
    return web.Response(text=HTML_CONTENT, content_type="text/html")


# Обработчик гороскопа
async def horoscope_handler(request):
    try:
        data = await request.json()
        zodiac = data.get("zodiac")
        period = data.get("period")
        date = data.get("date")
        if not all([zodiac, period, date]):
            logger.error("Недостаточно данных для гороскопа")
            return web.json_response({"error": "Заполните все поля"}, status=400)
        prompt = (
            f"Составь гороскоп для знака {zodiac} на {period == 'day' and 'день' or period == 'week' and 'неделю' or 'месяц'} с датой {date}. "
            f"Гороскоп должен быть подробным, позитивным и вдохновляющим."
        )
        result = await fetch_openrouter(prompt)
        return web.json_response(result, status=200 if "result" in result else 500)
    except json.JSONDecodeError:
        logger.error("Неверный формат JSON в запросе гороскопа")
        return web.json_response({"error": "Неверный формат данных"}, status=400)
    except Exception as e:
        logger.error(f"Ошибка в обработчике гороскопа: {str(e)}")
        return web.json_response({"error": str(e)}, status=500)


# Обработчик совместимости
async def compatibility_handler(request):
    try:
        data = await request.json()
        zodiac1 = data.get("zodiac1")
        gender1 = data.get("gender1")
        zodiac2 = data.get("zodiac2")
        gender2 = data.get("gender2")
        if not all([zodiac1, gender1, zodiac2, gender2]):
            logger.error("Недостаточно данных для анализа совместимости")
            return web.json_response({"error": "Заполните все поля"}, status=400)
        prompt = (
            f"Проанализируй совместимость между {gender1} {zodiac1} и {gender2} {zodiac2}. "
            f"Укажи процент совместимости и дай подробный анализ их отношений."
        )
        result = await fetch_openrouter(prompt)
        return web.json_response(result, status=200 if "result" in result else 500)
    except json.JSONDecodeError:
        logger.error("Неверный формат JSON в запросе совместимости")
        return web.json_response({"error": "Неверный формат данных"}, status=400)
    except Exception as e:
        logger.error(f"Ошибка в обработчике совместимости: {str(e)}")
        return web.json_response({"error": str(e)}, status=500)


# Обработчик чата
async def chat_handler(request):
    try:
        data = await request.json()
        message = data.get("message")
        is_first_message = data.get("isFirstMessage", False)
        chat_history = data.get("chatHistory", [])
        if not message:
            logger.error("Пустое сообщение в чате")
            return web.json_response({"error": "Сообщение не может быть пустым"}, status=400)
        prompt = f"Ответь на вопрос как астролог: {message}"
        result = await fetch_openrouter(prompt, is_first_message, chat_history)
        return web.json_response(result, status=200 if "result" in result else 500)
    except json.JSONDecodeError:
        logger.error("Неверный формат JSON в запросе чата")
        return web.json_response({"error": "Неверный формат данных"}, status=400)
    except Exception as e:
        logger.error(f"Ошибка в обработчике чата: {str(e)}")
        return web.json_response({"error": str(e)}, status=500)


# Настройка маршрутов
app = web.Application()
app.add_routes([
    web.get('/', index_handler),
    web.post('/api/horoscope', horoscope_handler),
    web.post('/api/compatibility', compatibility_handler),
    web.post('/api/chat', chat_handler),
])

if __name__ == "__main__":
    logger.info("Запуск сервера на http://localhost:8080")
    web.run_app(app, port=8080)