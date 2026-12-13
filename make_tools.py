# Builds tool pages from _tools/<file> bodies (form + script). Run: python3 make_tools.py
import os

TOOLS = [  # file, title, meta description, h1, lead, price (0 = free)
    ('cheque-bounce-notice.html', 'Cheque bounce legal notice (Section 138) maker',
     'Make a Section 138 cheque bounce notice in 5 minutes. Free deadline check (30-day notice, 15-day payment window). Full notice ready to send for ₹99.',
     'Cheque bounce notice maker',
     'For a cheque that came back unpaid. Fill in the details and get a legal demand notice under Section 138 of the Negotiable Instruments Act that you can send yourself.', 99),
    ('rent-agreement.html', '11-month rent agreement maker (India)',
     'Create an 11-month residential rent agreement with deposit, lock-in, notice period and maintenance terms. Free preview; full agreement ready to print for ₹149.',
     'Rent agreement maker',
     'An 11-month residential rent agreement between a landlord and tenant, with the usual clauses filled in from your answers.', 149),
    ('rent-receipt.html', 'Free rent receipt generator for HRA',
     'Generate monthly rent receipts for HRA claims, free. Add landlord PAN, choose months, print or save as PDF.',
     'Rent receipt generator',
     'Monthly rent receipts for your HRA claim. Free: fill in once, print every month at once.', 0),
]

TPL = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Shikayat Kit</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="tool.css">
</head>
<body>
<header>
  <p class="small"><a href="./">← All tools</a></p>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
</header>
<main>
{body}
{pay}
</main>
<footer class="small">
  <p><b>Not legal advice.</b> A self-help drafting tool. Nobody reviews your document; check every line before you use it.</p>
  <p>Not affiliated with any government body. Rules last checked December 2026.</p>
</footer>
</body>
</html>
'''

PAY = '''<section id="pay" class="card hidden">
  <h2 style="margin-top:0">Unlock the full document for ₹{price}</h2>
  <div id="upiBox"></div>
  <label for="utr">After paying, type the 12-digit UPI reference number (UTR) from your payment app</label>
  <input id="utr" inputmode="numeric" maxlength="12" placeholder="12 digits">
  <p><button type="button" id="unlock">Show the full document</button></p>
  <p class="small">This runs on trust. We can't see your payment from here.</p>
</section>
<section id="done" class="card hidden noprint">
  <p><b>Unlocked.</b> Print it, or choose "Save as PDF" as the printer. Check every line first.</p>
  <button type="button" onclick="window.print()">Print or save as PDF</button>
</section>'''

for f, title, desc, h1, lead, price in TOOLS:
    body = open(os.path.join('_tools', f)).read().strip().replace('{PRICE}', str(price))
    pay = PAY.format(price=price) if price else ''
    open(f, 'w').write(TPL.format(title=title, desc=desc, h1=h1, lead=lead, body=body, pay=pay))
print('built', len(TOOLS), 'tools')
