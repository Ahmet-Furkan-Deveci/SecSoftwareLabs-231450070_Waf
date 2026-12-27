import re

from src.detector import scan
from src.normalizer import normalize

# SQLI-003'un iyilestirmeden onceki hali (sadece karsilastirma icin)
OLD_RULE = re.compile(r";\s*(drop|delete|insert|update|truncate)\s+\w+", re.IGNORECASE)

ORNEKLER = [
    ("NORMAL yorum",
     {"method": "POST", "path": "/tienda1/publico/comentario.jsp", "query": "",
      "body": "comentario=Great+product%3B+update+me+when+it+is+back+in+stock"}),
    ("GERCEK saldiri",
     {"method": "GET", "path": "/tienda1/publico/anadir.jsp",
      "query": "id=1%3B+DROP+TABLE+usuarios", "body": ""}),
]


def old_result(req):
    """Eski SQLI-003 kuralinin sonucunu dondurur."""
    text = normalize(req["query"] or req["body"])
    return "SALDIRI (SQLI-003)" if OLD_RULE.search(text) else "temiz"


def new_result(req):
    """Guncel imza motorunun sonucunu dondurur."""
    ids = [m["signature_id"] for m in scan(req)]
    return f"SALDIRI ({', '.join(ids)})" if ids else "temiz"


def main():
    for name, req in ORNEKLER:
        print(name, "->", normalize(req["query"] or req["body"]))
        print("   Eski kural:", old_result(req))
        print("   Yeni kural:", new_result(req))
        print()


if __name__ == "__main__":
    main()