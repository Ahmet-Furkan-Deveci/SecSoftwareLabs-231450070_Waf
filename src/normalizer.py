import re
from urllib.parse import parse_qsl, unquote_plus


def clean(text):
    """Kucuk harfe cevirir ve bosluklari sadelestirir."""
    return re.sub(r"\s+", " ", text.lower()).strip()


def normalize(text):
    """Sıra: 1) URL decode (tek sefer)  2) küçük harf  3) boşluk sadeleştirme"""
    if not text:
        return ""
    decoded = unquote_plus(text, encoding="latin-1")
    return clean(decoded)


def parse_params(text):
    """Query veya form body'yi (ad, deger) ciftlerine ayirir."""
    pairs = parse_qsl(text or "", keep_blank_values=True, encoding="latin-1")
    # parse_qsl zaten bir kez decode eder, tekrar decode edilmez
    return [(clean(name), clean(value)) for name, value in pairs]


def normalize_request(req):
    """Orijinal alanları korur, yanına normalize edilmiş hallerini ekler."""
    return {
        **req,
        "norm_path": normalize(req.get("path", "")),
        "norm_query": normalize(req.get("query", "")),
        "norm_body": normalize(req.get("body", "")),
        "query_params": parse_params(req.get("query", "")),
        "body_params": parse_params(req.get("body", "")),
    }


if __name__ == "__main__":
    ornek = "cantidad=%27%3B+DROP+TABLE+usuarios%3B+SELECT+*+FROM+datos"
    print("Önce :", ornek)
    print("Sonra:", normalize(ornek))
    print("Parametreler:", parse_params("id=1%27+OR+1%3D1--&ad=Ali"))