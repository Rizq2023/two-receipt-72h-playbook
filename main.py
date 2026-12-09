from pathlib import Path

ENTRY = """TWO-RECEIPT RULE: repair one checkout leak, sell it twice.
0-3h Google/Instagram: list 60 Shopify pet stores (site:myshopify.com "dog treats"), owner DM, no WhatsApp/cart capture. AI builds demo Klaviyo flow+WhatsApp button. Script: "I mocked a cart-recovery button for [store]; want the 40-sec demo?"
3-10h DM all 60, follow up once: "It messages shoppers who leave checkout. I install today for $250, paid only when your test order triggers it. Yes/no?" Book 15-min Google Meet; pain: paid traffic leaks at checkout.
10-30h Close 2 owners on Meet at $250: demo, test-order acceptance, PayPal invoice due on completion. 30-HOUR KILL SWITCH: under 2 yes, DM 60 Google Maps dental clinics the same $250 missed-call booking offer/script.
30-60h Build each in 6h with AI: Klaviyo abandoned-checkout emails, WhatsApp click-to-chat, UTM, test order; Loom proof: "Place one test order; no message, you pay $0."
60-72h Owner confirms message, pays $250 PayPal; repeat buyer two. $0 spent: 2×$250=$500"""

def validate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry is empty")
    if len(cleaned) > 1000:
        raise ValueError(f"entry is {len(cleaned)} characters, over the 1000 gate")
    required = ("$250", "$500", "72h", "PayPal", "Script:")
    missing = [term for term in required if term not in cleaned]
    if missing:
        raise ValueError(f"entry misses required terms: {missing}")
    if cleaned.count("$250") < 3:
        raise ValueError("price must repeat at offer, close, and payment")
    return cleaned


def main() -> None:
    text = validate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    read_back = out.read_text(encoding="utf-8")
    if read_back != text:
        raise ValueError("read-back mismatch")
    print(len(read_back))


if __name__ == "__main__":
    main()
