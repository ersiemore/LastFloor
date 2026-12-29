<h1 align="center">Last Floor</h1>

<p align="center">
  Пиксельный психологический хоррор о ночном звонке и лифте, который везёт не туда.
</p>
<p align="center">
  <a href="https://github.com/ersiemore/LastFloor/releases/latest/download/LastFloor.exe"><strong>Скачать игру для Windows x64 ↓</strong></a>
  &nbsp; · &nbsp;
  <a href="#об-игре">Об игре</a>
  &nbsp; · &nbsp;
  <a href="#управление">Управление</a>
  &nbsp; · &nbsp;
  <a href="#запуск">Запуск</a>
  &nbsp; · &nbsp;
  <a href="#как-это-устроено">Как это устроено</a>
</p>

![Главное меню Last Floor: тёмный коридор и открытый лифт с красным светом](screenshots/menu.png)

## Об игре

Ночью звонит телефон. На том конце — незнакомый голос, а вместо двери в комнате может оказаться лифт. На каждом этаже за дверями кто-то ждёт. Слушай внимательно: потом Неизвестная позвонит и спросит, что ты видел.

| Ночной звонок | Первый этаж |
| :---: | :---: |
| [![Рука с телефоном в тёмной спальне, на экране входящий вызов](screenshots/call.png)](screenshots/call.png) | [![Двери лифта открыты, в подъезде стоит мужчина в чёрном костюме](screenshots/floor1.png)](screenshots/floor1.png) |
| **Девочка с шариком** | **Вопрос по телефону** |
| [![Девочка в жёлтом плаще держит красный шарик в школьном коридоре](screenshots/floor2.png)](screenshots/floor2.png) | [![Телефон в руке и два варианта ответа](screenshots/question.png)](screenshots/question.png) |

- Три этажа, и на каждом свой персонаж.
- Ошибки копятся: от них зависит, какая из **двух концовок** тебя ждёт.
- Все реплики озвучены на русском, есть субтитры.

> [!WARNING]
> В игре есть скримеры, резкие звуки и мигающий свет.

## Управление

| Клавиши | Действие |
| --- | --- |
| Левая кнопка мыши | Ответить на звонок, поговорить, выбрать ответ, нажать кнопку лифта |
| `Esc` | Поставить игру на паузу |
| `R` | Вернуться в меню после смерти |

Лучше играть в наушниках.

## Запуск

На Windows скачай [LastFloor.exe](https://github.com/ersiemore/LastFloor/releases/latest/download/LastFloor.exe) и открой его. Python ставить не нужно, всё уже внутри. У файла нет цифровой подписи, поэтому Windows может показать предупреждение.

### Из исходников

Нужны **Python 3.10** или новее и **pygame-ce 2.5.9**. Проверено на Linux с Python 3.14.

```bash
git clone https://github.com/ersiemore/LastFloor.git
cd LastFloor
```

<details>
<summary><strong>Windows · PowerShell</strong></summary>

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

</details>

<details>
<summary><strong>Linux · Bash</strong></summary>

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

</details>

<details>
<summary><strong>Сборка EXE · Windows x64</strong></summary>

Создай виртуальное окружение, как в инструкции для Windows, и выполни в PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-build.txt
.\.venv\Scripts\python.exe -m PyInstaller --clean LastFloor.spec
```

Готовый файл появится в `dist\LastFloor.exe`. То же самое делает [GitHub Actions](.github/workflows/windows.yml).

</details>

## Как это устроено

- [main.py](main.py) — запуск и главный цикл: какая сцена сейчас на экране и куда передать нажатие.
- [game.py](game.py) — переменные игры: сцена, этаж, ошибки, таймеры.
- [scenes/](scenes) — сюжет. У каждого этажа свой файл, отдельно лежат меню, спальня, кабина лифта, ранняя смерть и концовки.
- [core/](core) — окно, картинки, кнопки, звуки, персонажи, телефон и общие действия вроде затемнения и дверей лифта.
- [imagebutton.py](imagebutton.py) — кнопки и панель лифта.
- [subtitle_fx.py](subtitle_fx.py) показывает субтитры, а их текст и время лежат в [subtitles.json](subtitles.json).
- [interaction_fx.py](interaction_fx.py) — подсветка персонажей и подсказки.
- [background_fx.py](background_fx.py) — дождь за окном.
- [menu_fx.py](menu_fx.py) — пауза, экран «Об игре» и титры.

Картинки лежат в `backgrounds/`, `sprites/`, `ui/`, `buttons/` и `icons/`. Чтобы заменить рисунок, сохрани новый под тем же именем и в том же размере.

## Звуки и голоса

Реплики озвучены в [Fish Audio](https://fish.audio). Часть звуковых эффектов взята с zvukbox.ru, sounds-mp3.com, noisefx.ru и у Bruni AFX, права на них принадлежат их авторам.

---

Автор игры — [@ersiemore](https://github.com/ersiemore)
