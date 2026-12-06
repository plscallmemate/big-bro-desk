"""
Big Bro Desk: синхронизация с Яндекс Музыкой из Яндекс Облака (Cloud Functions).
Сервера Облака в России, поэтому Яндекс отдаёт данные без VPN, а мак может быть выключен.

Точка входа: index.handler
Переменные окружения функции:
  YM_WEBAPP_URL   адрес /exec веб-приложения таблицы
  YM_SYNC_SECRET  пароль синхронизации (тот же, что в config.json на маке)
  YM_CACHE_DIR    /tmp
Запуск по расписанию — триггер «Таймер».
"""
import time
import ym_sync


def handler(event, context):
    t0 = time.time()
    try:
        ym_sync.main()
        return {"statusCode": 200, "body": "ok, %d сек" % (time.time() - t0)}
    except SystemExit as e:   # ym_sync сообщает об ошибках через sys.exit — показываем текст в логах
        msg = str(e.code if e.code is not None else "") or "остановлено"
        print("ОШИБКА:", msg)
        return {"statusCode": 500, "body": msg}
