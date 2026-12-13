# Builds the guide pages from _pages/*.html (underscore: Jekyll does not publish it) bodies. Run: python3 make_pages.py
import glob, os, re

PAGES = [  # file, title, description
    ('flight-refund-complaint.html', 'Flight cancelled or refund not received? Your rights and how to complain (India, 2026)',
     'DGCA compensation for cancelled flights (₹5,000 to ₹10,000), denied boarding (up to ₹20,000), refund deadlines, AirSewa and the consumer commission.'),
    ('online-shopping-complaint.html', 'Complaint against Flipkart, Amazon or any online seller: what to do (India, 2026)',
     'Wrong item, no refund, fake product? The 48-hour and one-month grievance deadlines, the National Consumer Helpline, and filing in the consumer commission.'),
    ('bank-complaint.html', 'How to complain against a bank or UPI app: RBI Ombudsman 2026',
     'Wrong charges, failed UPI refunds, card fraud: the 30-day rule, the RBI Ombudsman scheme from July 2026 (up to ₹30 lakh), and when to use the consumer commission instead.'),
    ('builder-delay-complaint.html', 'Builder delayed possession? Consumer commission or RERA (India, 2026)',
     'Refund with interest or compensation for a delayed flat: how to choose between RERA and the consumer commission, which commission to file in, and what to ask for.'),
    ('insurance-claim-rejected.html', 'Insurance claim rejected? Insurance Ombudsman and consumer court guide (India, 2026)',
     'Health, motor or life claim rejected: the 30-day rule, the free Insurance Ombudsman for claims up to ₹50 lakh, and when to go to the consumer commission.'),
    ('coaching-fee-refund.html', 'Coaching institute refund: how to get your fees back (India, 2026)',
     'Left a coaching course midway? The 2024 guidelines on pro-rata refunds within 10 days, consumer commission orders, and how to claim your fees.'),
]
NAV = '<nav class="more"><b>More guides</b>' + ''.join(
    f'<a href="{f}">{t.split(":")[0].split("?")[0]}</a>' for f, t, _ in PAGES) + '<a href="guide.html">How e-Daakhil filing works</a></nav>'

TPL = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Shikayat Kit</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="style.css">
</head>
<body>
<main>
<p class="small"><a href="./">← All tools</a> · <a href="consumer-complaint.html">Complaint builder</a></p>
{body}
<p><a class="cta" href="consumer-complaint.html">Draft my complaint</a></p>
<p class="small">Not legal advice. General information only, last checked December 2026; rules change, so check the official sources before you act. Not affiliated with the Government of India, DGCA, RBI or e-Daakhil.</p>
{nav}
</main>
</body>
</html>
'''

for f, title, desc in PAGES:
    body = open(os.path.join('_pages', f)).read().strip()
    open(f, 'w').write(TPL.format(title=title, desc=desc, body=body, nav=NAV))

urls = ['', 'consumer-complaint.html', 'cheque-bounce-notice.html', 'rent-agreement.html', 'rent-receipt.html', 'guide.html'] + [f for f, _, _ in PAGES]
base = 'https://abhavc-source.github.io/shikayat-kit/'
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{base}{u}</loc><lastmod>2026-12-13</lastmod></url>\n' for u in urls) + '</urlset>\n')
print('built', len(PAGES), 'pages')
