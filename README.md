# A/D CTF Practice Arena

Автономный локальный тренировочный Attack/Defense стенд на реальных боевых инструментах (**ForcAD** + **Tulip** + **ModSecurity v3 WAF** + **DestructiveFarm**) с 4 сервисами (`DNK_news`, `DNK_web`, `SMP`, `DNK_blackLine`).

## Быстрый старт
```bash
git clone git@github.com:m273ke55/ad_arena.git
cd ad_arena
docker compose up -d --build
```
*(Первый билд займёт ~3–5 минут из-за компиляции Rust/Go/React; повторные запуски мгновенные.)*

## Адреса после запуска
- **ForcAD Scoreboard:** `http://127.0.0.1:18080/` (Admin: `/admin/`, Flower: `/flower/`, логин/пароль: `admin` / `admin`)
- **ForcAD Attack Data:** `http://127.0.0.1:18080/api/client/attack_data/`
- **DestructiveFarm:** `http://127.0.0.1:18888/` (пароль `1234`, токен `team1-token`)
- **Tulip (PCAP Analyzer):** `http://127.0.0.1:13337/` (читает ротируемые `.pcap` каждые 30 сек из `pcaps/`)

## Топология (`game_net` 10.60.0.0/16)

| Компонент | IP в `game_net` | Адрес на хосте |
| :--- | :--- | :--- |
| **ForcAD (Scoreboard / API / Flags)** | `10.60.0.10` | `http://127.0.0.1:18080/` |
| **ForcAD Celery Checkers** | `10.60.0.11` | `forcad/checkers/*/checker.py` |
| **DestructiveFarm** | `10.60.0.20` | `http://127.0.0.1:18888/` |
| **Tulip** | `tulip_internal` | `http://127.0.0.1:13337/` |
| **Team 1 (OurTeam + ModSecurity WAF)** | `10.60.1.10` | `:13000` (`DNK_news`), `:15000/:15001` (`DNK_web`), `:17000` (`SMP`), `:18180/:18181` (`DNK_blackLine`) |
| **Team 2 (EnemyTeam, уязвимая)** | `10.60.2.10` | `:23000`, `:25000/:25001`, `:27000`, `:28080/:28081` |
| **Enemy Bot** | `10.60.2.20` | Атакует `Team 1` (`SMP`) каждые 30 сек |

## Полезные команды
- **Применить правила ModSecurity (`waf/rules/*.conf`) без даунтайма:**
  ```bash
  docker exec ad_t1_gateway nginx -t && docker exec ad_t1_gateway nginx -s reload
  ```
- **Запустить скрипт из `sploits/` в DestructiveFarm:**
  ```bash
  docker cp sploits/smp_replay.py ad_farm:/tmp/smp_replay.py
  docker exec -it ad_farm python3 /app/client/start_sploit.py -u http://127.0.0.1:5000 --interpreter python3 --attack-period 30 /tmp/smp_replay.py
  ```
- **Пересобрать только пропатченный сервис Team 1 (не затрагивая Team 2):**
  ```bash
  docker compose up -d --build t1-smp
  ```
- **Остановить стенд:**
  ```bash
  docker compose down
  ```
