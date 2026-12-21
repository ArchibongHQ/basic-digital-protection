# Work

Work and personal life now share the same phone, the same laptop, and often the same passwords. Attackers know this. A personal account takeover becomes a work breach, and a work breach follows you home. This chapter separates the two, limits access, handles vendors, and protects backups, whether you are an employee, a freelancer, or running a small team.

## Separate work and personal

Separation means a problem in one life does not automatically become a problem in the other.

- Use separate email addresses for work and personal accounts. Never register work tools to a personal email you might lose access to, and never register personal banking to a work email your employer controls.
- Use separate browser profiles, or separate browsers, for work and personal browsing. A browser profile keeps logins, history, and extensions apart.
- Use a work profile on your phone if offered, as chapter 4 mentions. Work apps live in their own space, with their own lock.
- Keep work files in work storage and personal files in personal storage. Do not forward work documents to personal email to read later. That copy escapes every protection your employer has, and may break your contract or the law.
- When you leave a job, return access cleanly. When someone leaves your team, remove their access the same day.

Example: an employee uses one password for personal shopping and work email. The shop leaks. Attackers try the password on work email, get in, and read invoices. They then send a fake invoice from the real mailbox. Separation and unique passwords would have stopped the chain at step one.

![A desk split in two, with work apps and files on one side and personal apps and photos on the other, each with its own lock.](../assets/work-separation.svg)

*Figure: separate work and personal spaces, so one breach cannot cross over.*

Text version: the picture shows a desk divided down the middle. Work email, files, and tools sit on one side with a lock. Personal photos, banking, and messages sit on the other side with a different lock. A problem on one side stays on that side.

## Least access

Least access means each person and each tool gets only the access needed for the job, only for as long as needed. It sounds strict. In practice it is kindness: fewer people can make or suffer a costly mistake.

- Give team members access to the folders and tools their role needs, not everything.
- Prefer view or comment access over edit, and edit over admin. Admin access can change settings, add people, and delete everything.
- Review access monthly. Remove people who changed roles or left. Remove tools nobody uses.
- Require two step verification or passkeys for work accounts, starting with email, file storage, finance, and admin tools.
- Use unique passwords in a team password manager, with shared vaults for shared logins. Never share passwords in chat or email.

For AI tools and agents at work, apply chapter 7 with extra care. Customer data, contracts, and staff records do not belong in tools your organisation has not approved. Least access applies to software too.

## Vendor access

A vendor is an outside company or freelancer who works with you, such as an accountant, a web designer, or a software provider. Vendors need access, and vendor accounts are a favourite attacker path, because one vendor may serve many targets.

- Give each vendor their own named account. Never share one login among vendors.
- Limit vendor access to the job, and set an end date. Remove access when the job ends.
- Ask vendors how they protect accounts: two step verification, unique passwords, and who on their side can see your data.
- Be careful with payment change requests. If a vendor emails new bank details, verify by calling a known number. Invoice fraud, where criminals impersonate a vendor to redirect payment, is common and costly.
- Keep a simple list of who has access to what. Review it monthly, as chapter 11 suggests.

Payment rules depend on your country and bank. Large payments deserve a call back and a second approver, as chapter 7 explains.

## Backups and recovery at work

Ransomware and simple mistakes both delete work. Backups decide whether that is a bad day or the end of the business.

- Back up work files automatically, following the 3-2-1 rule in chapter 4.
- Keep one copy offline or protected from deletion, so ransomware or a compromised admin account cannot erase every copy.
- Test restores. Pick a file, restore it, open it. Do this quarterly.
- Protect backup accounts with passkeys or hardware keys and separate passwords. Attackers target backups first, because good backups ruin ransom demands.
- Write a one page recovery plan: who to call, in what order, and where recovery codes live. Keep a printed copy away from the office.

Warning: never pay a ransom without expert and legal advice, and never assume payment restores files. Payment may also break sanctions or other laws, depending on your country and who receives it. Chapter 10 gives first hour steps.

### Advanced note

A network monitor watches traffic leaving your office or home office and flags unusual destinations, volumes, or hours. It can catch a compromised device sending data out at 3 in the morning. It also records detailed habits, so limit who can see its logs, keep them only as long as needed, and tell your team it exists. Monitoring staff may be regulated in your country. Get local advice before monitoring people, as opposed to devices.
