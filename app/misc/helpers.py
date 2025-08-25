# Python 3.3.x
from decimal import Decimal
from colorama import init, Fore, Style
from prettytable import PrettyTable

# Включаем поддержку ANSI (на Windows тоже)
init(autoreset=False)

def to_plain(x):
    # примитивы
    if isinstance(x, (str, int, float, bool)) or x is None:
        return x

    # числа Decimal → int/float
    if isinstance(x, Decimal):
        try:
            if x == x.to_integral_value():
                return int(x)
        except Exception:
            pass
        return float(x)

    # обычные контейнеры
    if isinstance(x, dict):
        return dict((to_plain(k), to_plain(v)) for k, v in x.items())
    if isinstance(x, (list, tuple, set)):
        return [to_plain(i) for i in x]

    # dict-подобные
    if hasattr(x, 'items'):
        try:
            return dict((to_plain(k), to_plain(v)) for k, v in x.items())
        except Exception:
            pass

    # типичные методы/поля обёрток
    for name in ('to_dict', 'as_dict', 'to_native', 'to_python', 'dict'):
        if hasattr(x, name):
            try:
                return to_plain(getattr(x, name)())
            except Exception:
                pass
    for name in ('value', 'data', '_value', '_data', 'raw'):
        if hasattr(x, name):
            try:
                return to_plain(getattr(x, name))
            except Exception:
                pass

    # крайний случай — строковое представление
    return str(x)

def bold(text: str) -> str:
    return f"{Style.BRIGHT}{text}{Style.RESET_ALL}"

def color_status(status: str) -> str:
    s = str(status).strip().upper()
    palette = {
        "RUNNING":  Fore.GREEN,
        "STOPPED":  Fore.RED,
        "STARTING": Fore.YELLOW,
        "RESTORING": Fore.CYAN,
        "MIGRATING": Fore.MAGENTA,
        "ERROR":    Fore.RED,
    }
    color = palette.get(s, "")
    return f"{color}{status}{Style.RESET_ALL}" if color else status

def print_vps_table(data, show_ssh_keys=False):
    """
    Печатает таблицу с полями:
      id | display_name | status | ssh_keys (id, name) | date_create | ip_address

    data может быть:
      - словарём с ключом "vps": {"vps": [ {...}, ... ]}
      - списком таких словарей
      - списком самих VPS-элементов
    """
    # Нормализуем во flat-список VPS-объектов
    vps_list = []
    if isinstance(data, dict):
        if isinstance(data.get("vps"), list):
            vps_list.extend(data["vps"])
        else:
            vps_list.append(data)
    elif isinstance(data, list):
        for item in data:
            if isinstance(item, dict) and isinstance(item.get("vps"), list):
                vps_list.extend(item["vps"])
            else:
                vps_list.append(item)
    else:
        raise TypeError("Ожидался dict или list.")

    if show_ssh_keys:
        headers = ["ID", "Display_name", "Status", "ssh_keys (id, name)", "Date create", "ip address"]
    else:
        headers = ["ID", "Display name", "Status", "Date_create", "ip address"]

    bold_headers = [bold(h) for h in headers]
    table = PrettyTable(bold_headers)

    # выравнивание для колонки ssh_keys
    if show_ssh_keys:
        table.align[bold_headers[3]] = "l"

    for v in vps_list:
        status_colored = color_status(v.get("status", ""))

        if show_ssh_keys:
            ssh_keys = v.get("ssh_keys") or []
            if ssh_keys:
                lines = []
                for k in ssh_keys:
                    kid = k.get("id", "")
                    kname = k.get("name", "")
                    lines.append(f"{kid}, {kname}")
                ssh_text = "\n".join(lines)
            else:
                ssh_text = "—"

            table.add_row([
                v.get("id", ""),
                v.get("display_name", ""),
                status_colored,
                ssh_text,
                v.get("date_create", ""),
                v.get("ip_address", ""),
            ])
        else:
            table.add_row([
                v.get("id", ""),
                v.get("display_name", ""),
                status_colored,
                v.get("date_create", ""),
                v.get("ip_address", ""),
            ])

    print(table)

