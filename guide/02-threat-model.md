# Know what you are up against

A threat model sounds technical. It is not. It is three plain questions. Who might attack you? What do they want? How do they usually get in? Once you can answer those, every later chapter makes sense, because each step blocks a real way in.

![Three doors labelled password reuse, rushed click, and stolen code, with a shield in front of each door.](../assets/threat-model.svg)

*Figure: most attackers walk through one of three ordinary doors.*

Text version: the picture shows three doors. The first door is a reused password. The second door is a rushed click on a fake message. The third door is a stolen code, read out or typed into a fake page. A shield in front of each door stands for the habits in this guide.

## Who attacks people like you

Most attackers are not targeting you by name. They run a business. They send the same trick to thousands of people and wait for a few to bite. Think of it like a thief trying every car door on a street. Your job is to be the locked car.

The common attackers are:

- Scam gangs who send fake bank, delivery, tax, or job messages at scale.
- Account thieves who buy leaked passwords and try them on email, banking, and shopping accounts. Trying leaked passwords automatically is called credential stuffing.
- SIM swap fraudsters, who trick your phone company into moving your number to their SIM card. A SIM card is the small chip or built in profile that ties your phone to your number. Chapter 3 covers this in detail.
- Impersonators who copy a real person or company, sometimes with AI made voice or video. Chapter 7 covers this.
- Data brokers, who are legal companies that collect and sell facts about you. They are not criminals, but their files help criminals sound convincing.

A smaller number of people face a named attacker: an abusive partner, a rival, or a state. If that is you, the basics here still help, but also seek help from a trusted local organisation that supports people in your situation. Safety planning for a known attacker is different, and local experts know your laws and options.

## What they want

Attackers want things they can turn into money or control:

- Your email, because it resets everything else.
- Your bank and payment accounts, for direct theft.
- Your phone number, because codes sent by text unlock accounts.
- Your identity details, such as your full name, date of birth, address, and ID numbers, to open accounts in your name.
- Your social accounts, to scam your friends while wearing your face.
- Your photos and private messages, for blackmail.
- Your computer files, held for ransom. Ransomware is software that locks your files and demands payment to unlock them.

Example: a thief takes over a social account with 400 friends. The thief messages those friends asking for an urgent loan. Friends trust the account, so some pay. The account was the product, not the photos in it.

## How they get in

Almost every story starts in one of these ways:

1. A reused password. One site leaks, and the same password opens your email.
2. Phishing. Phishing is a fake message or page that tricks you into typing your password or code. It works by rushing or frightening you.
3. A stolen or guessed code. Text message codes can be stolen by SIM swap. Codes read out over the phone are gone forever.
4. A weak recovery path. Security questions with answers anyone can find, such as your mother maiden name on social media, let strangers reset your account.
5. Old software. A known hole in an app or phone system, left unpatched because updates were off.
6. Physical access. A lost or stolen unlocked phone, with email and banking apps already signed in.
7. Too much shared detail. Your birthday, address, pet name, and school, posted publicly, answer security questions and make scam calls sound real.

Notice what is missing: movie style hacking. Attackers rarely break strong locks. They find open doors.

## Data brokers and breaches: why strangers know so much

A breach is when a company loses customer data. Names, emails, passwords, addresses, and sometimes ID numbers leak, then get sold and resold for years. You cannot undo a breach. You can make leaked data useless by using different passwords everywhere and by treating any message that quotes your real details as still possibly fake.

Data brokers collect facts from public records, shopping, apps, and websites, then sell profiles for advertising and risk scoring. Rules about brokers depend on your country. Some countries let you ask brokers to delete your data. Others do not. Either way, sharing less in public gives brokers and scammers less to work with.

Example: a caller knows your name, your bank, and the last four digits of your card. That sounds like the bank. It may be a scammer reading a breached file. Real details do not prove a real caller. Chapter 6 gives you a safe way to check.

## Your personal threat model, in five minutes

Write down short answers to these questions:

- What would hurt most if I lost it: email, bank, photos, work files, or my number?
- Who depends on me: children, older parents, a small team?
- What do I reuse or share today: one password, one family account, location with many people?
- What is my recovery path if my phone vanishes tonight?

Keep the answers with your one page plan from chapter 1. Revisit them once a year. Your answers decide where to spend effort. A person who runs a shop online needs payment safety early. A person caring for an older parent needs family code words early. Same guide, different order.

### Advanced note

Security professionals draw this as a diagram with assets, attackers, and doors. You can do the same on paper. Draw boxes for email, bank, phone, and home Wi-Fi. Draw arrows for how each one can reset or unlock another. The arrows that point at everything are the ones to protect first. For most people, that arrow starts at email and at the phone number.
