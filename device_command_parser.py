import json

# Симулируем команду, которую устройство получает по MQTT или Serial
raw_command = '''
{
  "device_id": "esp32-terminal-01",
  "command": "show_qr",
  "payload": {
    "qr_data": "https://pay.example.com/order/98765",
    "amount": 1500,
    "currency": "KGS",
    "expires_in": 300
  },
  "timestamp": 1716000000
}
'''

def parse_device_command(raw: str) -> None:
    try:
        cmd = json.loads(raw)

        device_id = cmd.get("device_id", "unknown")
        command   = cmd.get("command", "none")
        payload   = cmd.get("payload", {})
        timestamp = cmd.get("timestamp")

        print(f"=== Команда от устройства ===")
        print(f"Устройство : {device_id}")
        print(f"Команда    : {command}")
        print(f"Время      : {timestamp}")
        print()

        if command == "show_qr":
            qr_data    = payload.get("qr_data")
            amount     = payload.get("amount")
            currency   = payload.get("currency", "USD")
            expires_in = payload.get("expires_in", 0)

            if not qr_data:
                print("ОШИБКА: поле qr_data отсутствует — QR не будет показан")
                return

            print(f"QR-данные  : {qr_data}")
            print(f"Сумма      : {amount} {currency}")
            print(f"Истекает   : через {expires_in} сек")
            print()
            print("→ Передаю команду на рендер QR-кода...")

        elif command == "reboot":
            print("→ Команда перезагрузки устройства")

        else:
            print(f"→ Неизвестная команда: {command}")

    except json.JSONDecodeError as e:
        print(f"ОШИБКА парсинга JSON: {e}")
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")

parse_device_command(raw_command)