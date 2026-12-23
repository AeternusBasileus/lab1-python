import os
import sys
import json
import socket
import getpass
import locale
import shutil
import platform
import datetime

SCRIPT_VERSION = "1.0"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(SCRIPT_DIR, "system_info.json")


# ---------- meta ----------

def get_collected_at():
    try:
        return datetime.datetime.now().isoformat(timespec="seconds")
    except Exception:
        return None


# ---------- os ----------

def get_os_name():
    try:
        return os.name  # 'nt' или 'posix'
    except Exception:
        return None


def get_system():
    try:
        return platform.system()  # 'Windows', 'Linux', 'Darwin'
    except Exception:
        return None


def get_release():
    try:
        return platform.release()
    except Exception:
        return None


def get_platform_full():
    try:
        return platform.platform()
    except Exception:
        return None


def get_os_extra(system_name):
    # Эти функции есть смысл вызывать только на "своей" ОС
    try:
        if system_name == "Windows":
            return platform.win32_edition()
        if system_name == "Darwin":
            return platform.mac_ver()[0] or None
        if system_name == "Linux":
            libc_name, libc_version = platform.libc_ver()
            if libc_name == "":
                return None  # например, musl: версию определить не удалось
            return libc_name + " " + libc_version
        return None
    except Exception:
        return None


# ---------- python ----------

def get_python_version():
    try:
        return sys.version.split()[0]
    except Exception:
        return None


def get_python_implementation():
    try:
        return platform.python_implementation()
    except Exception:
        return None


# ---------- hardware ----------

def get_machine():
    try:
        return platform.machine() or None  # пустая строка -> null
    except Exception:
        return None


def get_processor():
    try:
        return platform.processor() or None  # на Linux часто пусто
    except Exception:
        return None


def get_cpu_count():
    try:
        return os.cpu_count()
    except Exception:
        return None


# ---------- user_host ----------

def get_username():
    try:
        return getpass.getuser()
    except Exception:
        return None


def get_hostname():
    try:
        return socket.gethostname()
    except Exception:
        return None


def get_locale_name():
    try:
        return locale.getlocale()[0]  # может быть None, это нормально
    except Exception:
        return None


# ---------- storage ----------

def get_disk_total_gb(folder):
    try:
        total = shutil.disk_usage(folder).total
        return round(total / 1024 ** 3, 2)
    except Exception:
        return None


def get_disk_free_gb(folder):
    try:
        free = shutil.disk_usage(folder).free
        return round(free / 1024 ** 3, 2)
    except Exception:
        return None


# ---------- сборка и сохранение ----------

def collect_all():
    system_name = get_system()  # сначала определяем ОС
    data = {
        "meta": {
            "collected_at": get_collected_at(),
            "script_version": SCRIPT_VERSION,
        },
        "os": {
            "os_name": get_os_name(),
            "system": system_name,
            "release": get_release(),
            "platform_full": get_platform_full(),
            "os_extra": get_os_extra(system_name),
        },
        "python": {
            "python_version": get_python_version(),
            "implementation": get_python_implementation(),
        },
        "hardware": {
            "machine": get_machine(),
            "processor": get_processor(),
            "cpu_count": get_cpu_count(),
        },
        "user_host": {
            "username": get_username(),
            "hostname": get_hostname(),
            "locale": get_locale_name(),
        },
        "storage": {
            "disk_total_gb": get_disk_total_gb(SCRIPT_DIR),
            "disk_free_gb": get_disk_free_gb(SCRIPT_DIR),
        },
    }
    return data


def save_json(data, path):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception:
        return False


def main():
    data = collect_all()
    if save_json(data, OUTPUT_FILE):
        print("Готово:", OUTPUT_FILE)
    else:
        print("Не удалось сохранить файл:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
