from datetime import datetime


def require_non_empty(value: str, field_label: str) -> str:
    val = str(value or "").strip()
    if not val:
        raise ValueError(f"El campo '{field_label}' es obligatorio.")
    return val


def parse_int(value: str, field_label: str, allow_empty: bool = False):
    val = str(value or "").strip()
    if val == "":
        if allow_empty:
            return None
        raise ValueError(f"El campo '{field_label}' es obligatorio y debe ser un número entero.")
    try:
        return int(val)
    except ValueError:
        raise ValueError(f"El campo '{field_label}' debe ser un número entero válido.")


def parse_float(value: str, field_label: str, allow_empty: bool = False):
    val = str(value or "").strip().replace(",", ".")
    if val == "":
        if allow_empty:
            return None
        raise ValueError(f"El campo '{field_label}' es obligatorio y debe ser numérico.")
    try:
        return float(val)
    except ValueError:
        raise ValueError(f"El campo '{field_label}' debe ser un valor numérico válido.")


def parse_date_str(value: str, field_label: str, allow_empty: bool = True):
    val = str(value or "").strip()
    if val == "":
        if allow_empty:
            return None
        raise ValueError(f"El campo '{field_label}' es obligatorio (formato YYYY-MM-DD).")
    for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            dt = datetime.strptime(val, fmt)
            return dt.strftime("%Y-%m-%d")
        except ValueError:
            continue
    raise ValueError(f"El campo '{field_label}' debe tener formato YYYY-MM-DD.")


def parse_datetime_str(value: str, field_label: str, allow_empty: bool = True):
    val = str(value or "").strip()
    if val == "":
        if allow_empty:
            return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        raise ValueError(f"El campo '{field_label}' es obligatorio (YYYY-MM-DD HH:MM:SS).")
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(val, fmt)
            return dt.strftime("%Y-%m-%d %H:%M:%S")
        except ValueError:
            continue
    raise ValueError(f"El campo '{field_label}' debe tener formato YYYY-MM-DD HH:MM:SS.")
