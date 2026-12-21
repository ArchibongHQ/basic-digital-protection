# Accounts and identity

This chapter protects the keys to your life online. The order matters. Email first, because email resets everything. Then a password manager, so every account gets its own password. Then stronger sign in methods, recovery codes, and the traps around phone numbers, security questions, and face or fingerprint unlock.

## Email first

Treat your email account like your house keys, your passport, and your bank card in one.

1. Use a long password you use nowhere else, stored in your password manager.
2. Turn on two step verification. Prefer a passkey or an authenticator app. Use text message codes only if nothing else is offered.
3. Save recovery codes on paper at home.
4. Check recovery addresses and numbers. Remove old ones.
5. Check filters and forwarding rules. A forwarding rule sends copies of your mail to another address. Attackers who get in often add one quietly, so they keep reading your mail after you change the password. Delete any rule you did not make.
6. Check signed in devices and sessions. A session is a signed in visit that stays open. Sign out anything you do not recognise.

Email aliases help too. An alias is an extra address that delivers to your real inbox. Give a different alias to each shop or newsletter. If one alias starts getting spam or scam mail, you know who leaked it, and you can turn that alias off without changing your real address. Some email providers offer aliases free. Others offer them in paid plans. Chapter 6 shows how aliases also cut tracking.

![One real inbox receiving mail through several labelled alias addresses, with one alias switched off.](../assets/email-alias-address.svg)

*Figure: aliases let you see who leaked your address, and switch that door off.*

Text version: the picture shows one inbox in the middle. Arrows arrive from several alias addresses, each labelled for a different shop. One arrow is crossed out, because that alias was switched off after spam arrived.

## A password manager

A password manager is a safe for passwords. You remember one main password. The manager remembers the rest, makes long random passwords for you, and fills them in only on the real website. That last part matters. If a fake bank page asks for your password, the manager will not offer to fill it, because the address is wrong. That silence is a warning.

How to choose:

- Pick a well known manager with a good record, from the official app store or the maker website. Never install one from a link in a message.
- Free plans are fine to start. Paid plans often add sharing with family and extra recovery options.
- Check that it works on your phone and your computer, if you use both.
- Check how recovery works before you depend on it. If you forget the main password, most managers cannot recover your vault for you. That is by design. Your paper copy of the main password is your safety net.

A vault is the locked store where the manager keeps your passwords. Keep the main password long, unique, and written on paper at home until you know it well. Never use the main password anywhere else.

Example: you sign up for a new shop. The manager makes a password like a long string of random words and symbols. You never see it, never type it, and never reuse it. A breach at that shop gives attackers nothing they can use elsewhere.

![A locked vault holding many different keys, opened by one main key held by the owner.](../assets/password-manager.svg)

*Figure: one main password guards many different passwords, one per account.*

Text version: the picture shows a vault full of different keys. One main key opens the vault. Each account gets its own key inside, so losing one key does not open the rest.

## Passkeys and hardware keys

A passkey is a modern sign in method with no password to type or steal. Your phone or computer holds a private key, which is a secret that never leaves your device. The website holds a matching public part. When you sign in, your device proves it holds the secret, usually after you unlock it with your face, fingerprint, or code. A fake website cannot use a passkey made for the real website, so phishing mostly stops working.

A hardware key is a small physical device, often shaped like a USB stick, that you tap or plug in to prove it is you. It is the strongest common option, and it works even if your phone is lost, as long as you keep the key safe.

Practical advice:

- Turn on passkeys where your email, bank, and big accounts offer them. Keep your password and recovery codes as backup while you learn.
- If you buy a hardware key, buy two if you can. Register both on your important accounts. Keep one with you and one at home. Losing your only key can lock you out.
- What is offered depends on your provider, your device, and your country. If passkeys are not offered, an authenticator app is a strong second choice.

![A phone showing a passkey prompt beside a small hardware key being tapped to sign in.](../assets/passkey-and-key.svg)

*Figure: a passkey on your device, or a physical key you tap, beats a typed code.*

Text version: the picture shows two ways to sign in without a password. On the left, a phone asks for a face or fingerprint check. On the right, a small hardware key is tapped against a device. Both prove it is you without a code someone can steal.

## Authenticator codes and text message codes

An authenticator app makes a fresh six digit code every 30 seconds, from a secret stored on your phone. It works without signal. It is stronger than text messages, because there is no phone number to steal.

Text message codes are better than nothing, but they have a weakness: whoever controls your number receives your codes. That leads to the next section.

Rules for every code, whatever the type:

- Never read a code to anyone who calls, texts, or messages you. Real banks and real support teams do not ask for codes.
- Never type a code into a page you reached from a message link. Open the app or type the address yourself.
- If a code arrives that you did not ask for, someone may be trying to sign in as you. Do not approve anything. Check the account through the official app.

## SIM swap: when your number is stolen

A SIM swap is when a fraudster convinces your phone company to move your number to a SIM card they control. Your phone loses signal. Their phone starts receiving your calls and text codes. Then they reset your email and bank passwords using those codes.

Warning signs: your phone suddenly shows no service in a place that usually has signal, and restarting does not help. Or you get a message about a SIM change you did not ask for.

How to reduce the risk:

- Set a PIN or password on your phone company account, if offered. Ask the company what protection they offer against SIM changes. This depends on your country and provider.
- Move important accounts from text codes to passkeys or an authenticator app, so your number matters less.
- Keep your bank alerts on. A SIM swap often shows up as strange bank activity within the hour.
- If your signal dies without explanation, contact your phone company at once from another phone, and then your bank. Chapter 10 gives the full steps.

![A phone number moving from the owner phone to a fraudster SIM card, with text codes following the number.](../assets/sim-swap.svg)

*Figure: in a SIM swap, your number moves, and your text codes move with it.*

Text version: the picture shows a phone number leaving the owner phone and landing on a fraudster SIM card. Text message codes follow the number, which is why codes sent by text are weaker than passkeys or authenticator apps.

## Security questions: answer with lies you store

Security questions ask things like your first school or your mother maiden name. The problem is that true answers are often public or easy to guess. Social media posts, family trees, and breached data give them away.

Treat every security question like another password. Invent a false answer, and store it in your password manager next to that account. For example, if the question asks for your first pet, answer with a random phrase you made up, and save it. You will never need to remember it. The manager remembers.

Never use a true answer that appears in your public posts. And never reuse the same invented answer across accounts.

## Face and fingerprint unlock

Biometrics means using your body, such as your face or fingerprint, to unlock a device or approve a sign in. It is fast and it stops shoulder surfing, which is someone watching you type a code.

Trade offs to know:

- You can change a password. You cannot change your face. So biometrics work best as a lock on your own device, combined with a strong device code.
- After a restart, or after several failed tries, most phones ask for the code anyway. Keep that code strong and private.
- In some places, laws about being forced to unlock a phone differ for face, fingerprint, and code. This depends on your country. If this worries you, learn how to turn biometrics off quickly on your device, and use a code in risky situations.
- Add only your own face or fingers. A partner or child fingerprint on your phone is full access to your email and bank.

For most beginners, face or fingerprint unlock plus a six digit code is a good balance. It makes locking the phone painless, so you actually lock it.

## Recovery codes and account recovery

Recovery codes are one time spare keys. Each code works once. Providers show them when you turn on two step verification. That moment is your only chance to save them.

![A sheet of recovery codes kept in a drawer at home, separate from the phone.](../assets/recovery-codes.svg)

*Figure: recovery codes on paper at home save you when the phone is gone.*

Text version: the picture shows a paper sheet with rows of codes, kept in a drawer. The phone sits far away. The point is separation: if the phone is lost, the paper still lets you back into your accounts.

Good recovery habits:

- Write codes on paper. Store them at home, not in your wallet and not as a photo.
- Label each set with the account name and the date.
- When you use a code, cross it out. When codes run low, make a fresh set in the account settings.
- Test your recovery path once, calmly. Sign out of one less important account and sign back in using your manager and codes. A tested path beats a hoped path.

Account recovery is the process a provider uses when you are locked out. It can be slow and strict, by design, because attackers abuse it. Keeping your recovery email, number, and codes current is how you stay on the easy path.

### Advanced note

Consider a second email address used only for recovery and banking, never given to shops or newsletters. Keep it quiet, protect it like your main email, and check it monthly. A quiet address receives little phishing, because few people know it exists.
