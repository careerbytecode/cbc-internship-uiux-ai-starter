"""Practice client of the UI/UX Design with AI internship (CareerByteCode). Plain Python 3, nothing to install, offline.
Every set (1-20) is a small business whose app checkout screen loses customers. You redesign that one screen like a real
UX designer: research, persona, flow, heuristics, wireframe, colours, type, tokens, a hi-fi screen, a usability test and a
case study. Draw every screen in Figma (free) or FigJam; the scripts check the parts a computer can check: contrast,
tap sizes, the 8-point grid, test numbers and your case study. llm() is an offline stand-in for an AI writing helper."""
import json, os, random, urllib.request

APPS = ["Anna Bakery", "Kumar Mobiles", "Green Leaf Cafe", "Sri Textiles", "Book Nook", "Fresh Mart", "Spark Electricals",
        "Glow Salon", "Fit Zone", "Paws Pet Store", "Toy Planet", "Sweet Spot", "Print Hub", "Cycle World", "Herbal Care",
        "Pizza Corner", "Shoe Box", "Craft Studio", "Tech Fix", "Flower Bay"]
CITIES = ["Chennai", "Madurai", "Bengaluru", "Coimbatore", "Pune", "Hyderabad", "Kochi", "Mumbai", "Delhi", "Jaipur",
          "Lucknow", "Kolkata", "Ahmedabad", "Mysuru", "Trichy", "Chandigarh", "Indore", "Goa", "Vizag", "Puducherry"]
THEMES = {
    "hidden costs": ["The delivery fee shows only at the end", "I did not know about the extra charge", "Total changed at the last step"],
    "too many steps": ["Why do I need to sign up to pay?", "Too many screens before paying", "I gave up at the address form"],
    "small buttons": ["I keep tapping the wrong button", "The pay button is tiny on my phone", "Hard to press the plus and minus"],
    "unclear text": ["What does 'Proceed' even mean?", "The error said 'invalid' and nothing else", "I could not read the grey text"],
    "trust": ["Is my card safe here?", "No UPI option, so I left", "I want to see the return policy before paying"],
}
HEURISTICS = ["Visibility of system status", "Match with the real world", "User control and freedom", "Consistency and standards",
              "Error prevention", "Recognition rather than recall", "Flexibility and efficiency", "Aesthetic and minimal design",
              "Help users recognise and recover from errors", "Help and documentation"]


def shop(s):
    s = max(1, min(20, int(s))); r = random.Random(8100 + s)
    return {"set": s, "biz": APPS[s - 1], "city": CITIES[s - 1], "kind": "small business app with a checkout that loses customers",
            "drop": r.randint(55, 75), "brand": r.choice(["#E11D48", "#7C3AED", "#0F766E", "#2563EB", "#CA8A04", "#16A34A"])}


def quotes(s):
    """24 interview quotes: (user, quote, theme). Tag them into themes like sticky notes on an affinity map."""
    r = random.Random(8200 + int(s)); out = []
    weights = r.sample(sorted(THEMES), 5)
    for k in range(24):
        t = weights[min(4, int(r.random() ** 1.6 * 5))]
        out.append((f"User {k % 8 + 1}", r.choice(THEMES[t]), t))
    return out


def current_steps(s):
    r = random.Random(8300 + int(s))
    base = ["Open cart", "Tap Proceed", "Sign up", "Verify OTP", "Type address", "Pick delivery slot", "See delivery fee", "Pick payment", "Type card", "Pay"]
    return base[:r.randint(8, 10)] if r.random() < 0.5 else base


def palette(s):
    """The client's colours as they are now. Some text/background pairs fail contrast."""
    b = shop(s)["brand"]
    return {"brand": b, "text": "#111827", "muted": "#9CA3AF", "background": "#FFFFFF", "surface": "#F3F4F6", "on_brand": "#FFFFFF", "warning": "#F59E0B"}


def sessions(s):
    """5 sample usability sessions of the NEW design (task: buy 2 items and pay by UPI): success, seconds, errors and the
    10 SUS answers (1-5). Add your own 3 real users' rows next to these."""
    r = random.Random(8400 + int(s)); out = []
    for k in range(5):
        ok = r.random() < 0.85
        sus = [r.randint(4, 5) if i % 2 == 0 else r.randint(1, 2) for i in range(10)] if ok else [r.randint(2, 4) if i % 2 == 0 else r.randint(2, 4) for i in range(10)]
        out.append({"user": f"P{k + 1}", "success": ok, "seconds": r.randint(35, 70) if ok else r.randint(90, 150), "errors": 0 if ok and r.random() < 0.6 else r.randint(1, 3), "sus": sus})
    return out


def llm(system, user):
    """Offline stand-in for an AI writing helper: short, plain button and error text. Set LLM_API_URL, LLM_API_KEY and LLM_MODEL
    to use a real OpenAI-compatible model instead."""
    if os.environ.get("LLM_API_KEY") and os.environ.get("LLM_API_URL"):
        body = {"model": os.environ.get("LLM_MODEL", ""), "max_tokens": 120, "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
        req = urllib.request.Request(os.environ["LLM_API_URL"], json.dumps(body).encode(), {"Content-Type": "application/json", "Authorization": "Bearer " + os.environ["LLM_API_KEY"]})
        return json.load(urllib.request.urlopen(req, timeout=30))["choices"][0]["message"]["content"].strip()
    table = {"proceed": "Continue to payment", "invalid": "Please enter a 10-digit mobile number", "submit": "Pay now",
             "error": "Payment did not go through. No money was taken. Try UPI or another card.", "empty": "Your cart is empty. Add something you like."}
    for k, v in table.items():
        if k in user.lower():
            return v
    return "Continue"
