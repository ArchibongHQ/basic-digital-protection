#!/usr/bin/env python3
"""Generate original SVG visuals for Basic Digital Protection.

One consistent system: dark navy panel, sky blue accent, white text,
rounded cards, numbered flow arrows. No copied artwork, no brand logos.
Run: python3 generate_visuals.py
"""
from pathlib import Path
from xml.sax.saxutils import escape
import textwrap

OUT = Path(__file__).resolve().parent
BG = "#0E1E3A"
CARD = "#1B3462"
CARD_LINE = "#2E96FF"
ACCENT = "#2E96FF"
LIGHT = "#BFE0FF"
WHITE = "#FFFFFF"
MUTED = "#D6E6F7"
GREEN = "#3DD68C"
AMBER = "#FFC24B"

# file, title, subtitle, icon, steps[(label, detail)], caption, alt
ITEMS = [
 ("threat-model.svg","Start with your threat model","Who might target you, and what matters most?","shield",
  [("What you protect","Money, photos,\naccounts, work"),("Who might attack","Thief, scammer,\nstranger online"),("What they can do","Guess, trick,\nor steal a device"),("Your first fixes","Lock the easiest\ndoors first")],
  "Name what you protect before you buy any tool.",
  "Four steps: name what you protect, who might attack, what they can do, then fix the easiest doors first."),
 ("password-manager.svg","Use a password manager","One strong password guards many unique ones.","lock",
  [("One master password","Long, unique,\nonly in your head"),("Vault stores the rest","A different password\nfor every site"),("It fills them in","No typing, no reuse,\nno sticky notes")],
  "One strong master password replaces dozens of reused ones.",
  "A password manager vault stores a different password for every site, opened by one long master password."),
 ("passkey-and-key.svg","Passkeys and security keys","Prove it is you without a password to steal.","key",
  [("Passkey on device","Face, finger or PIN\nunlocks it"),("Site checks proof","No password travels\nto be copied"),("Security key backup","A small physical key\nfor key accounts")],
  "Passkeys remove the password a fake site tries to steal.",
  "A passkey unlocked by face, finger or PIN proves identity to a site, with a physical security key as backup."),
 ("sim-swap.svg","Stop a SIM swap","A thief moves your number to their phone.","phone",
  [("Attacker asks carrier","They pretend\nto be you"),("Your number moves","Texts and codes\ngo to them"),("You defend early","Carrier PIN, app codes,\npasskeys instead")],
  "Protect your phone number like a bank account.",
  "In a SIM swap an attacker moves your number to their phone, so defend with a carrier PIN and app codes or passkeys."),
 ("recovery-codes.svg","Save recovery codes","Your spare keys when the phone is gone.","code",
  [("Get codes at setup","Shown once when\nyou turn on 2-step"),("Store them offline","Print or write them,\nkeep somewhere safe"),("Use once, replace","Each code works\none time only")],
  "Recovery codes get you back in when your phone cannot.",
  "Recovery codes are shown once at setup, stored offline in a safe place, and each works one time only."),
 ("disk-encryption.svg","Encrypt your disk","A stolen laptop stays a locked box.","disk",
  [("Turn it on","Built into most\nphones and laptops"),("Data is scrambled","Without your login\nit reads as noise"),("Keep the key safe","Store the recovery\nkey offline")],
  "Disk encryption makes a stolen device useless to a thief.",
  "Disk encryption scrambles stored data so a stolen laptop reads as noise without the login and recovery key."),
 ("backups-321.svg","Backups: the 3-2-1 rule","Copies that survive theft, fire and mistakes.","backup",
  [("3 copies","The original\nplus two backups"),("2 kinds of storage","For example drive\nand cloud"),("1 copy elsewhere","Away from home,\nso one event cannot take all")],
  "Three copies, two kinds of storage, one kept elsewhere.",
  "The 3-2-1 backup rule: three copies, on two kinds of storage, with one copy kept away from home."),
 ("phishing-verify.svg","Phishing: pause and verify","Urgency is the trick. Slow down and check.","hook",
  [("Message feels urgent","Act now, account\nclosing, prize waiting"),("Do not tap the link","Open the real app\nor site yourself"),("Check another way","Call a known number\nor ask in person")],
  "Never follow the link in an urgent message. Go direct.",
  "When an urgent message arrives, do not tap its link. Open the real app yourself and check another way."),
 ("ai-scam-code-word.svg","Beat voice scams with a code word","A cloned voice can sound like family.","voice",
  [("Agree a code word","Pick one in person,\nkeep it private"),("Strange urgent call","Money needed now,\nvoice sounds right"),("Ask for the word","No word, no money.\nHang up and call back")],
  "A family code word defeats a cloned voice asking for money.",
  "Agree a private family code word in person, ask for it on any urgent money call, and hang up if it is missing."),
 ("messaging-privacy.svg","Private messaging, done right","Encryption helps. Settings and habits finish it.","chat",
  [("End to end encryption","Only you and the\nreader can read it"),("Check safety numbers","Confirm keys did\nnot silently change"),("Lock the app","PIN or face lock,\npreview off on lock screen")],
  "Encryption plus app lock plus no previews keeps chats private.",
  "Private messaging needs end to end encryption, checked safety numbers, an app lock and hidden lock screen previews."),
 ("browser-tracking.svg","Cut browser tracking","Sites follow you to build a profile.","eye",
  [("Trackers watch","Cookies and fingerprints\nlink your visits"),("Block by default","Tracking protection\non, third party cookies off"),("Separate contexts","Work, banking and\nfun in different profiles")],
  "Block trackers and keep banking separate from browsing.",
  "Browser trackers link your visits, so turn on tracking protection and use separate profiles for banking and fun."),
 ("virtual-cards.svg","Use virtual cards online","A card number you can pause or delete.","card",
  [("Create a card","One number for\none shop or trial"),("Set a limit","Cap the amount\nit can spend"),("Freeze or delete","Leaked or done?\nKill the number")],
  "Virtual cards limit the damage when a shop leaks data.",
  "A virtual card gives one number per shop with a spending limit, and you can freeze or delete it if it leaks."),
 ("email-alias-address.svg","Hide behind email aliases","One real inbox, many front doors.","mail",
  [("Alias per service","A unique address\nfor each signup"),("Mail still arrives","It forwards to\nyour real inbox"),("Spam tells you who","Turn off the alias\nthat leaked")],
  "An alias per service shows who leaked your address.",
  "Email aliases forward to your real inbox, one per service, so spam reveals the leak and that alias can be turned off."),
 ("vpn-dns.svg","VPN and DNS, honestly","Useful tools with clear limits.","tunnel",
  [("VPN hides traffic","Your network sees\na tunnel, not sites"),("DNS is the phone book","A trusted resolver\ncan block bad domains"),("Neither makes you safe","Logged in accounts\nstill know it is you")],
  "A VPN hides traffic from the local network, nothing more.",
  "A VPN hides traffic from the local network and trusted DNS can block bad domains, but logged in accounts still know you."),
 ("smart-home.svg","Secure the smart home","Every gadget is a small computer.","home",
  [("Change defaults","New password for\nrouter and devices"),("Update firmware","Turn on automatic\nupdates where offered"),("Separate network","Guests and gadgets\naway from your laptop")],
  "Change defaults, update firmware, separate the gadgets.",
  "Smart home safety: change default passwords, update firmware, and put gadgets on a separate network."),
 ("work-separation.svg","Keep work and personal apart","One breach should not take both lives.","split",
  [("Separate accounts","Work mail and files\nstay in work accounts"),("Separate profiles","Browser and device\nprofiles per role"),("Leave cleanly","Hand back work data\nwithout your photos")],
  "Separate accounts and profiles keep one breach contained.",
  "Keeping work and personal accounts and profiles separate means one breach does not take both, and leaving stays clean."),
 ("first-hour.svg","The first hour after a breach","Speed beats perfection. Do these in order.","clock",
  [("Lock accounts","Change passwords,\nsign out all devices"),("Call the bank","Freeze cards,\nflag strange payments"),("Tell people","Warn contacts the\nscammer may message"),("Save evidence","Screenshots, times,\nmessage headers")],
  "Lock, call the bank, warn people, save evidence. In that order.",
  "First hour after a breach: lock accounts, call the bank, warn contacts, and save evidence with times."),
 ("checklist-cadence.svg","A checklist you can keep","Small checks on a steady rhythm.","check",
  [("Weekly","Updates installed,\nbackups finished"),("Monthly","Review logins,\nremove old apps"),("Every few months","Test a restore,\nrefresh recovery codes"),("Once a year","Full account list,\nclose what you left")],
  "Weekly, monthly and yearly checks keep protection alive.",
  "A steady cadence: weekly updates and backups, monthly login review, restore tests, and a yearly account clean out."),
]

def icon(kind, cx, cy):
    s = f'stroke="{ACCENT}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "shield":
        return f'<path d="M{cx} {cy-26} L{cx+24} {cy-16} V{cy+6} C{cx+24} {cy+22} {cx+12} {cy+30} {cx} {cy+34} C{cx-12} {cy+30} {cx-24} {cy+22} {cx-24} {cy+6} V{cy-16} Z" {s}/><path d="M{cx-10} {cy+2} L{cx-3} {cy+10} L{cx+12} {cy-8}" stroke="{GREEN}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    if kind == "lock":
        return f'<rect x="{cx-22}" y="{cy-2}" width="44" height="34" rx="7" fill="{ACCENT}"/><path d="M{cx-13} {cy-2} V{cy-14} a13 13 0 0 1 26 0 V{cy-2}" {s}/><circle cx="{cx}" cy="{cy+15}" r="5" fill="{BG}"/>'
    if kind == "key":
        return f'<circle cx="{cx-12}" cy="{cy}" r="16" {s}/><path d="M{cx} {cy+10} L{cx+26} {cy+26} M{cx+16} {cy+16} L{cx+24} {cy+8} M{cx+24} {cy+24} L{cx+32} {cy+16}" {s}/>'
    if kind == "phone":
        return f'<rect x="{cx-16}" y="{cy-30}" width="32" height="60" rx="7" {s}/><circle cx="{cx}" cy="{cy+20}" r="3.5" fill="{ACCENT}"/><path d="M{cx-8} {cy-14} H{cx+8}" {s}/>'
    if kind == "code":
        return f'<rect x="{cx-30}" y="{cy-22}" width="60" height="44" rx="8" {s}/><text x="{cx}" y="{cy+8}" text-anchor="middle" font-size="22" font-weight="700" fill="{WHITE}" font-family="sans-serif">123</text>'
    if kind == "disk":
        return f'<ellipse cx="{cx}" cy="{cy-18}" rx="28" ry="10" {s}/><path d="M{cx-28} {cy-18} V{cy+18} a28 10 0 0 0 56 0 V{cy-18}" {s}/><path d="M{cx-28} {cy} a28 10 0 0 0 56 0" {s}/>'
    if kind == "backup":
        return f'<rect x="{cx-30}" y="{cy-24}" width="38" height="48" rx="7" {s}/><rect x="{cx-8}" y="{cy-24}" width="38" height="48" rx="7" fill="{CARD}" stroke="{GREEN}" stroke-width="5"/>'
    if kind == "hook":
        return f'<path d="M{cx+14} {cy-30} V{cy+12} a16 16 0 1 1 -32 0" {s}/><path d="M{cx-18} {cy-2} L{cx-18} {cy+14} L{cx-4} {cy+6}" stroke="{AMBER}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    if kind == "voice":
        return f'<path d="M{cx-26} {cy} h8 M{cx-12} {cy-14} v28 M{cx+2} {cy-22} v44 M{cx+16} {cy-12} v24 M{cx+28} {cy-5} v10" {s}/>'
    if kind == "chat":
        return f'<path d="M{cx-30} {cy-22} h60 v36 h-38 l-14 14 v-14 h-8 Z" {s}/><circle cx="{cx-14}" cy="{cy-4}" r="4" fill="{ACCENT}"/><circle cx="{cx}" cy="{cy-4}" r="4" fill="{ACCENT}"/><circle cx="{cx+14}" cy="{cy-4}" r="4" fill="{ACCENT}"/>'
    if kind == "eye":
        return f'<path d="M{cx-32} {cy} C{cx-16} {cy-22} {cx+16} {cy-22} {cx+32} {cy} C{cx+16} {cy+22} {cx-16} {cy+22} {cx-32} {cy} Z" {s}/><circle cx="{cx}" cy="{cy}" r="9" fill="{ACCENT}"/><path d="M{cx-28} {cy+24} L{cx+28} {cy-24}" stroke="{AMBER}" stroke-width="5" stroke-linecap="round"/>'
    if kind == "card":
        return f'<rect x="{cx-34}" y="{cy-22}" width="68" height="44" rx="8" {s}/><path d="M{cx-34} {cy-8} H{cx+34}" {s}/><path d="M{cx-22} {cy+10} h18" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/>'
    if kind == "mail":
        return f'<rect x="{cx-32}" y="{cy-20}" width="64" height="42" rx="7" {s}/><path d="M{cx-30} {cy-16} L{cx} {cy+6} L{cx+30} {cy-16}" {s}/>'
    if kind == "tunnel":
        return f'<circle cx="{cx}" cy="{cy}" r="28" {s}/><circle cx="{cx}" cy="{cy}" r="17" stroke="{GREEN}" stroke-width="5" fill="none"/><circle cx="{cx}" cy="{cy}" r="6" fill="{ACCENT}"/>'
    if kind == "home":
        return f'<path d="M{cx-32} {cy+2} L{cx} {cy-28} L{cx+32} {cy+2}" {s}/><path d="M{cx-22} {cy-6} V{cy+28} h44 V{cy-6}" {s}/><circle cx="{cx}" cy="{cy+12}" r="6" fill="{GREEN}"/>'
    if kind == "split":
        return f'<rect x="{cx-34}" y="{cy-26}" width="30" height="52" rx="7" {s}/><rect x="{cx+4}" y="{cy-26}" width="30" height="52" rx="7" stroke="{GREEN}" stroke-width="5" fill="none"/>'
    if kind == "clock":
        return f'<circle cx="{cx}" cy="{cy}" r="29" {s}/><path d="M{cx} {cy-16} V{cy} L{cx+13} {cy+8}" stroke="{AMBER}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return f'<circle cx="{cx}" cy="{cy}" r="28" {s}/><path d="M{cx-14} {cy} L{cx-4} {cy+11} L{cx+16} {cy-12}" stroke="{GREEN}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'

def wrap_lines(text, width):
    lines = []
    for part in text.split("\n"):
        lines.extend(textwrap.wrap(part, width) or [""])
    return lines

def build(item):
    fname, title, subtitle, kind, steps, caption, alt = item
    n = len(steps)
    margin, gap, top, height = 36, 34, 178, 196
    card_w = (800 - 2 * margin - gap * (n - 1)) / n
    label_size = 21 if n == 3 else 19
    detail_size = 17 if n == 3 else 15.5
    chars = 20 if n == 3 else 16
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" role="img" aria-labelledby="t d">',
        f"<title id=\"t\">{escape(title)}</title>",
        f"<desc id=\"d\">{escape(alt)}</desc>",
        f'<rect x="0" y="0" width="800" height="450" fill="{BG}"/>',
        f'<rect x="10" y="10" width="780" height="430" rx="24" fill="none" stroke="{ACCENT}" stroke-width="2" opacity="0.55"/>',
        icon(kind, 716, 78),
        f'<text x="44" y="72" font-family="sans-serif" font-size="35" font-weight="700" fill="{WHITE}">{escape(title)}</text>',
        f'<text x="44" y="112" font-family="sans-serif" font-size="21" fill="{LIGHT}">{escape(subtitle)}</text>',
        f'<rect x="44" y="132" width="120" height="6" rx="3" fill="{ACCENT}"/>',
    ]
    for i, (label, detail) in enumerate(steps):
        x = margin + i * (card_w + gap)
        cx = x + card_w / 2
        if i:
            ax = x - gap / 2
            parts.append(f'<path d="M{ax-11} {top+height/2} H{ax+9} M{ax+1} {top+height/2-8} L{ax+11} {top+height/2} L{ax+1} {top+height/2+8}" stroke="{ACCENT}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        parts.append(f'<rect x="{x:.0f}" y="{top}" width="{card_w:.0f}" height="{height}" rx="18" fill="{CARD}" stroke="{CARD_LINE}" stroke-width="2"/>')
        parts.append(f'<circle cx="{cx:.0f}" cy="{top+38}" r="20" fill="{ACCENT}"/>')
        parts.append(f'<text x="{cx:.0f}" y="{top+46}" text-anchor="middle" font-family="sans-serif" font-size="21" font-weight="700" fill="{WHITE}">{i+1}</text>')
        y = top + 92
        for line in wrap_lines(label, chars):
            parts.append(f'<text x="{cx:.0f}" y="{y}" text-anchor="middle" font-family="sans-serif" font-size="{label_size}" font-weight="700" fill="{WHITE}">{escape(line)}</text>')
            y += label_size + 5
        y += 4
        for line in wrap_lines(detail, chars + 2):
            parts.append(f'<text x="{cx:.0f}" y="{y}" text-anchor="middle" font-family="sans-serif" font-size="{detail_size}" fill="{MUTED}">{escape(line)}</text>')
            y += detail_size + 6
    parts.append(f'<text x="400" y="418" text-anchor="middle" font-family="sans-serif" font-size="19" font-style="italic" fill="{LIGHT}">{escape(caption)}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"

def main():
    rows = ["# Visual assets", "",
            "Original SVG diagrams for Basic Digital Protection. One system: dark navy panel,",
            "sky blue accent, white text, rounded cards, numbered flow arrows. Each file is",
            "800 by 450, carries its own background so it works on light and dark pages, and",
            "includes a title and description for screen readers. Regenerate with:",
            "`python3 generate_visuals.py`", ""]
    for item in ITEMS:
        fname, title, subtitle, kind, steps, caption, alt = item
        (OUT / fname).write_text(build(item), encoding="utf-8")
        rows += [f"## {fname}", "", f"- Concept: {title}. {subtitle}",
                 f"- Alt text: {alt}", f"- Caption: {caption}", ""]
    (OUT / "README.md").write_text("\n".join(rows), encoding="utf-8")
    print(f"wrote {len(ITEMS)} SVGs and README.md")

if __name__ == "__main__":
    main()
