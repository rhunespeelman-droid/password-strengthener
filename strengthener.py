import string
import secrets

SPECIALS = "!@#$%^&*()-_=+[]{};:,.?/"

def analyze_password(pw: str) -> dict:
    score = 0
    tips = []

   
    if len(pw) >= 12:
        score += 2
    elif len(pw) >= 8:
        score += 1
        tips.append("make your password 12+ characters.")
    else:
        tips.append("Too short. Try at least 12 characters.")

   
    has_lower = any(c.islower() for c in pw)
    has_upper = any(c.isupper() for c in pw)
    has_digit = any(c.isdigit() for c in pw)
    has_special = any(c in SPECIALS for c in pw)

    if has_lower: score += 1
    else: tips.append("Add lowercase letters (a-z).")

    if has_upper: score += 1
    else: tips.append("Add capital letters (A-Z).")

    if has_digit: score += 1
    else: tips.append("Add numbers (0-9).")

    if has_special: score += 1
    else: tips.append(f"Add special characters (ex. {SPECIALS[:10]}...).")

    
    common_bad = ["password", "123456", "qwerty", "welkom", "admin"]
    if pw.lower() in common_bad:
        tips.append("This is a very common password. Choose something unique.")
        score = max(0, score - 2)

    if pw.isalpha():
        tips.append("Letters alone are weaker. Add numbers/characters.")
    if pw.isdigit():
        tips.append("Numbers alone are weaker. Add letters/characters.")

    
    if score <= 2:
        label = "weak"
    elif score <= 5:
        label = "Ok"
    else:
        label = "strong"

    return {"score": score, "label": label, "tips": tips}

def strengthen_password(pw: str, target_len: int = 14) -> str:
   
    chars = list(pw)

    
    if not any(c.islower() for c in chars):
        chars.append(secrets.choice(string.ascii_lowercase))
    if not any(c.isupper() for c in chars):
        chars.append(secrets.choice(string.ascii_uppercase))
    if not any(c.isdigit() for c in chars):
        chars.append(secrets.choice(string.digits))
    if not any(c in SPECIALS for c in chars):
        chars.append(secrets.choice(SPECIALS))

    
    all_pool = string.ascii_letters + string.digits + SPECIALS
    while len(chars) < max(target_len, len(chars)):
        chars.append(secrets.choice(all_pool))

    
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)

def main():
    print("=== Password Strengthener  ===")
    pw = input("Put password in: ").strip()

    if not pw:
        print("no input, stopping.")
        return

    result = analyze_password(pw)
    print("\nResultaat:")
    print(f"- Score: {result['score']} (0-6)")
    print(f"- Niveau: {result['label']}")

    if result["tips"]:
        print("\nTips to improve password:")
        for tip in result["tips"]:
            print(f"  - {tip}")

    choice = input("\nWant a stronger suggestion (y/n)? ").strip().lower()
    if choice == "y":
        stronger = strengthen_password(pw)
        print("\nSterkere suggestie:")
        print(stronger)
        print("\nTip: save password in the password manager")

if __name__ == "__main__":
    main()