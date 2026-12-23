# Лабораторная работа №1. Сбор информации о системе на Python

## Описание
Скрипт `my_script.py` определяет текущую операционную систему, собирает 15 параметров системы и 2 служебных поля meta
и сохраняет их в файл `system_info.json` рядом со скриптом.
Работает на Windows, Linux и macOS без установки сторонних библиотек.
Внешние утилиты ОС (`uname`, `systeminfo` и т.п.) не вызываются.

## Как запустить
```
python my_script.py
```
Результат появится в `system_info.json` в той же папке, где лежит скрипт.
На Linux и macOS вместо `python` может понадобиться `python3`.

## Собираемые параметры

| Раздел | Параметр | Зачем нужен |
|---|---|---|
| meta | collected_at | Когда сняты данные: отчёт привязан ко времени |
| meta | script_version | Версия скрипта: понятно, какой код дал результат |
| os | os_name | Грубое семейство ОС (`nt` или `posix`) |
| os | system | Название ОС: `Windows`, `Linux`, `Darwin` |
| os | release | Выпуск ОС (`10`, `11`, версия ядра) |
| os | platform_full | Полная строка с версией и архитектурой |
| os | os_extra | Уточнение для своей ОС: редакция Windows, версия macOS или библиотека libc на Linux |
| python | python_version | Версия интерпретатора: от неё зависят возможности языка |
| python | implementation | Реализация (обычно CPython) |
| hardware | machine | Архитектура процессора (`AMD64`, `x86_64`, `arm64`) |
| hardware | processor | Название процессора (на Linux может быть null) |
| hardware | cpu_count | Число логических ядер |
| user_host | username | Имя текущего пользователя |
| user_host | hostname | Имя компьютера в сети |
| user_host | locale | Языковая настройка системы |
| storage | disk_total_gb | Размер диска, на котором лежит скрипт, в ГБ |
| storage | disk_free_gb | Свободное место на этом диске в ГБ |

Если параметр получить не удалось, в JSON записывается `null`.

## Пример system_info.json
```json
{
  "meta": {
    "collected_at": "2026-12-17T14:30:05",
    "script_version": "1.0"
  },
  "os": {
    "os_name": "nt",
    "system": "Windows",
    "release": "11",
    "platform_full": "Windows-11-10.0.22631-SP0",
    "os_extra": "Professional"
  },
  "python": {
    "python_version": "3.12.1",
    "implementation": "CPython"
  },
  "hardware": {
    "machine": "AMD64",
    "processor": "Intel64 Family 6 Model 140 Stepping 1, GenuineIntel",
    "cpu_count": 8
  },
  "user_host": {
    "username": "student",
    "hostname": "DESKTOP-1234",
    "locale": "Russian_Russia"
  },
  "storage": {
    "disk_total_gb": 476.94,
    "disk_free_gb": 210.37
  }
}
```

## Использованные модули
- `platform` — сведения об ОС, архитектуре и версии Python;
- `os` — `os.name`, число ядер, пути;
- `sys` — версия интерпретатора;
- `socket` — имя компьютера;
- `getpass` — имя пользователя;
- `locale` — языковые настройки;
- `shutil` — размер и свободное место на диске;
- `json` — запись результата в файл;
- `datetime` — время сбора.

Стандартной библиотеки хватило для всех параметров. Единственное, чего в ней нет
в переносимом виде, это объём оперативной памяти: для него нужны либо вызовы
утилит ОС (запрещены условиями задания), либо сторонний модуль `psutil`.
Поэтому оперативная память в работу не включена: так скрипт остаётся в рамках
условия «только стандартная библиотека».
