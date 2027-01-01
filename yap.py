"""Builds index.html and privacy-policy/index.html. Run: python3 yap.py"""
import html,pathlib
B='https://hasan-elarslan.github.io/digitallbox-designs-studio/';N='DigitallBox Designs Studio';SHOP='https://www.etsy.com/shop/Digitalldowland'
G=[('mahjong','Mahjong night party kit','Invitations, signs and game sheets in three styles.','4653380052/mahjong-night-party-kit-printable'),
('home-planner','Home management binder','An undated house planner you can type in or print.','4649385655/home-management-binder-undated-house'),
('dachshund','Dachshund shirt designs','Thirty PNG designs for people who print their own shirts.','4650501236/dachshund-png-bundle-30-doxie-shirt'),
('job-costing','Contractor job costing','A spreadsheet that compares the price of a job with its real cost.','4651232750/contractor-job-costing-spreadsheet'),
('bridal-shower','Cherry bridal shower games','Ten printable games. Type the names once and print.','4649451796/bridal-shower-games-bundle-printable'),
('nursery','Sleepy animals wall art','Six prints for a child’s room.','4649461173/sleepy-animals-nursery-wall-art-set-of-6'),
('care-planner','Caregiver binder','One planner for everyone helping an aging parent.','4649376916/caregiver-binder-for-aging-parents'),
('egg-hunt','Easter egg hunt clues','Twenty-four rhyming clues for inside and outside.','4649451638/easter-egg-hunt-clues-for-kids-printable'),
('open-house','Open house kit','Signs, sign-in sheets and follow-up pages for real estate agents.','4649451926/open-house-kit-for-real-estate-agents')]
def page(r,url,title,desc,body):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{B}img/mahjong.jpg">
<link rel="icon" href="{r}icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}style.css">
</head>
<body>
<header><nav class="in" aria-label="Main"><a class="name" href="{r or './'}">{N}</a><div><a href="{r or './'}#products">Products</a><a href="{r or './'}#pinterest">Pinterest</a><a href="{r}privacy-policy/">Privacy Policy</a></div></nav></header>
{body}
<footer><div class="in"><p><strong>{N}</strong></p><p><a href="{r or './'}">Home</a><a href="{r}privacy-policy/">Privacy Policy</a><a href="{SHOP}">Etsy shop</a></p><p>The term “Etsy” is a trademark of Etsy, Inc. Pinterest is a trademark of Pinterest, Inc. This site is not endorsed or certified by either company.</p></div></footer>
</body>
</html>
'''
goods=''.join(f'<li><a href="https://www.etsy.com/listing/{u}"><img src="img/{i}.jpg" width="1000" height="750" loading="lazy" alt="Cover image: {t}"><h3>{t}</h3><p>{d}</p></a></li>' for i,t,d,u in G)
wall=''.join(f'<img src="img/{i}.jpg" width="1000" height="750" alt="{a}">' for i,a in(('mahjong','Printable mahjong night kit on a pink table'),('home-planner','Open home planner on a yellow desk'),('dachshund','Three shirts with dachshund designs'),('care-planner','Open caregiver binder on a lilac desk')))
home=f'''<main>
<div style="background:var(--lilac)"><div class="hero"><div><h1>Printables, planners and templates, ready to download</h1><p>{N} designs digital files for parties, homes, shirts and small businesses. Our products are sold in our Etsy shop, Digitalldowland.</p><a class="btn" href="{SHOP}">Visit the Etsy shop</a></div><div class="wall">{wall}</div></div></div>
<section class="band" id="products"><div class="in"><h2>A few things we make</h2><p>Every product is a digital file. Nothing is shipped. Each link opens the listing on Etsy, where you can see all the pages and the price.</p><ul class="goods">{goods}</ul></div></section>
<section class="band dark" id="pinterest"><div class="in two"><div><h2>How we use Pinterest</h2><p>We are preparing a small in-house tool that works with the official Pinterest API. It is for our own Pinterest business account only.</p></div><dl>
<div><dt>Publish our own Pins</dt><dd>The tool will post images and videos of our own products to our own boards, each with a link to the product.</dd></div>
<div><dt>Organize our own boards</dt><dd>It will read the list of our boards so each Pin goes to the right place.</dd></div>
<div><dt>Read our own results</dt><dd>It will read the statistics of our own Pins so we can see which ideas people find useful.</dd></div>
<div><dt>Nobody else’s account</dt><dd>The tool has no public sign-in. It does not collect profiles, follow people, or save, like or comment for anyone.</dd></div></dl></div></section>
<section class="band" id="about"><div class="in two"><h2>About the studio</h2><div><p>We are a small independent studio. We look for everyday jobs that a good file can make easier, then design it, test it and sell it as a download.</p><p>Some of our artwork and text is made with the help of AI tools, under our direction.</p><h3>Contact</h3><p>Send us a message through <a href="{SHOP}">our Etsy shop</a>. Use the shop’s message button for product questions, custom names and privacy requests.</p></div></div></section>
</main>'''
pp=f'''<main class="legal">
<h1>Privacy Policy</h1>
<p><strong>{N}</strong><br>Effective January 2, 2027</p>
<div class="sum"><p><strong>In short:</strong> this website has no cookies, forms or analytics of ours. Our Pinterest tool connects only to our own Pinterest business account. We do not sell personal data.</p></div>
<h2>Who we are</h2>
<p>{N} (“we”, “us”) designs digital products and sells them in the Etsy shop <a href="{SHOP}">Digitalldowland</a>. We are responsible for the personal data described here. This policy covers this website, our planned use of the Pinterest API, and the messages and orders we receive.</p>
<h2>This website</h2>
<p>We set no cookies and run no analytics, advertising or tracking code. There are no forms or accounts. Fonts and images load from this site itself.</p>
<p>The site is hosted on GitHub Pages. GitHub logs visitors’ IP addresses for security purposes. We do not receive those logs. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub Privacy Statement</a>.</p>
<h2>Our use of the Pinterest API</h2>
<p>We plan to use the official Pinterest API through an in-house tool. The only account it will connect to is the Pinterest business account we own. The tool is not offered to the public, and other people cannot sign in to it.</p>
<h3>What the tool will access</h3>
<ul><li><strong>Our account:</strong> basic details, to confirm that the right account is connected.</li><li><strong>Our boards:</strong> names and IDs, to choose where a Pin goes.</li><li><strong>Our Pins:</strong> to publish our own images, videos, titles, descriptions and product links.</li><li><strong>Our results:</strong> statistics for our own account and Pins, such as impressions, saves and clicks.</li></ul>
<h3>What it will not do</h3>
<ul><li>Collect the profiles, boards, Pins, messages or contact details of other Pinterest users.</li><li>Follow, save, like, comment or message.</li><li>Ask for anyone’s Pinterest password. We approve access on Pinterest’s own sign-in page (OAuth).</li><li>Sell Pinterest data, pass it to advertisers or data brokers, or combine it with data about individual people.</li><li>Use Pinterest data to train artificial intelligence models.</li></ul>
<h3>Storage and deletion</h3>
<p>The tool will request information from Pinterest when it is needed and will not keep a copy, except for statistics about our own account where Pinterest’s terms allow it. We keep our own record of which products we have posted and when.</p>
<p>The access tokens for our account will be stored encrypted on a computer we control. They will not be placed on this website or in public code. We can withdraw access in our Pinterest settings at any time. If we stop using the API, we will delete the tokens and any statistics we kept.</p>
<p>When you view one of our Pins on Pinterest, Pinterest handles your data under its own <a href="https://policy.pinterest.com/en/privacy-policy">Privacy Policy</a>.</p>
<h2>Messages and orders</h2>
<p>When you buy from us or write to us on Etsy, Etsy shows us the details needed for your order, such as your name or username, what you bought and your messages. If you ask for a personalized file, we also receive the names, dates or photos you send. Etsy handles the payment, and we do not receive your full card details.</p>
<p>We use this information to deliver and personalize your order, answer you, and meet legal duties such as tax records. We never send it to Pinterest or show it in our Pins. Etsy’s own <a href="https://www.etsy.com/legal/privacy/">Privacy Policy</a> applies to its marketplace.</p>
<h2>Legal grounds</h2>
<p>Where data protection law requires a legal ground, we rely on the contract with you for orders, legal duties for records, and our legitimate interest in answering messages and promoting our own products.</p>
<h2>Sharing</h2>
<p>We do not sell or rent personal data. We share it only with the services needed for the purposes above, such as Etsy, or when the law requires it. These services may process data in countries other than yours under their own safeguards.</p>
<h2>How long we keep data</h2>
<p>We keep order information and messages only as long as needed for the order, for support, or for legal duties. You can ask us to delete names or photos you sent for a personalized file at any time.</p>
<h2>Your rights</h2>
<p>Depending on where you live, you can ask to see, correct, delete or receive a copy of your personal data, or object to how we use it. You can also complain to your local data protection authority.</p>
<h2>Children</h2>
<p>Some of our products are made for children, but they are sold to adults. This website is not directed at children, and we do not knowingly collect their personal data. If you send a child’s name or photo for a personalized file, we use it only for that file.</p>
<h2>Changes</h2>
<p>If our practices change, we will update this page and its effective date. We will do so before the Pinterest tool is used in any new way.</p>
<h2>Contact</h2>
<p>For any privacy question or request, message {N} through our Etsy shop: <a href="{SHOP}">etsy.com/shop/Digitalldowland</a>.</p>
</main>'''
pathlib.Path('index.html').write_text(page('',B,N,f'{N} designs printables, planners, templates and shirt graphics, sold as digital downloads.',home))
pathlib.Path('privacy-policy/index.html').write_text(page('../',B+'privacy-policy/',f'Privacy Policy | {N}',f'How {N} handles personal data, including its use of the Pinterest API.',pp))
