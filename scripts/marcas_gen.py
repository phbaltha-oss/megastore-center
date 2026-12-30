#!/usr/bin/env python3
"""Gera os sites megastorecenter.com/kromus/ e /kyan/ (HTML estático)."""
import json, os, html
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marcas_catalog import KROMUS, KYAN, PRECOS, FRETE_GRATIS_MIN

BASE = 'https://megastorecenter.com'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '_site')
_CP = os.path.join(ROOT, 'config', 'marcas_checkouts.json')
CHK = json.load(open(_CP)) if os.path.exists(_CP) else {}
PIXEL = '2207240820002051'
TRACK = '{"gtm":"","ga4":"G-DZ8C5BZF6V","ads":"AW-18241526725","adsPurchase":"jQYLCP2Uka4dEMW3nvpD","adsCheckout":"vLW0CICVka4dEMW3nvpD","adsWhatsapp":"","meta":"","tiktok":""}'
EMPRESA = 'PH Negócios Digitais Ltda · CNPJ 67.654.951/0001-55 · Rua Joaquim Silva, 11 — Rio de Janeiro/RJ'
E = html.escape

def brl(v):
    return 'R$ ' + f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')

def kits(p):
    tab = PRECOS[p['tipo']]
    u1 = tab[1]
    out = []
    for q, v in tab.items():
        out.append(dict(q=q, preco=v, unit=v / q, desc=round((1 - v / (u1 * q)) * 100) if q > 1 else 0,
                        gratis=v >= FRETE_GRATIS_MIN, url=CHK.get(p['slug'], {}).get(str(q), '')))
    return out

BRANDS = {
    'kromus': dict(
        nome='Kromus Suplementos', curto='Kromus', email='kromussuplementos@outlook.com', social='@kromus_suplementos',
        fonts='family=Barlow+Condensed:ital,wght@0,700;0,800;1,800;1,900&family=Inter:wght@400;500;600;700',
        aviso='Suplemento alimentar. Este produto não é um medicamento e não substitui uma alimentação equilibrada. Consulte a tabela nutricional e o rótulo. Imagens ilustrativas.',
        cats=['Creatinas', 'Pré-treino', 'Termogênicos', 'Energia', 'Linha Femme', 'Controle de peso', 'Saúde da próstata', 'Bem-estar Masculino', 'Articulações', 'Conforto digestivo', 'Equilíbrio da glicose', 'Saúde dos olhos', 'Bem-estar', 'Foco', 'Pele, cabelos e unhas', 'Menopausa', 'Fertilidade', 'Calma e sono', 'Circulação', 'Nervos e mobilidade', 'Audição'],
        nav=['Creatinas', 'Pré-treino', 'Controle de peso', 'Saúde da próstata', 'Bem-estar', 'Foco'],
        produtos=KROMUS, gcat='Health & Beauty > Health Care > Fitness & Nutrition > Vitamins & Supplements', gcat_id='525'),
    'kyan': dict(
        nome='Kyan Cosmetic Technology', curto='Kyan', email='atendimento.phnegociosdigitais@gmail.com', social='@kyancosmetictechnology',
        fonts='family=Jost:wght@300;400;500;600&family=Inter:wght@400;500;600',
        aviso='Produtos cosméticos de uso externo. Não são medicamentos. Evite contato com os olhos. Em caso de irritação, suspenda o uso. Resultados variam de pessoa para pessoa. Imagens ilustrativas.',
        cats=['Rosto', 'Corpo', 'Cabelos'],
        produtos=KYAN, gcat='Health & Beauty > Personal Care > Cosmetics > Skin Care', gcat_id='567'),
}

CSS = {
'kromus': """
:root{--bg:#0b0b0c;--bg2:#151517;--line:#26262a;--ink:#fff;--mute:#a7a7ae;--acc:#e3101b;--acc2:#ff3b45;--card:#151517;--imgbg:#fff;--hd:'Barlow Condensed',sans-serif}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif}
a{color:inherit;text-decoration:none}a:hover{color:var(--acc2)}
*{box-sizing:border-box;min-width:0}img{max-width:100%;display:block}
.wrap{max-width:1280px;margin:0 auto;padding:0 24px}
.bar{background:var(--acc);font-size:13px;font-weight:600;text-align:center;padding:9px 16px}
.hdr{border-bottom:1px solid #222}.hdr .wrap{display:flex;align-items:center;gap:24px;flex-wrap:wrap;padding-top:14px;padding-bottom:14px}
.logo img{height:52px;width:auto}
.search{flex:1 1 260px;display:flex;align-items:center;background:#fff;border-radius:6px;padding:0 14px;height:44px}
.search input{flex:1;border:0;outline:0;font:inherit;font-size:15px;height:42px;background:transparent;color:#111}
.hlinks{display:flex;gap:20px;font-size:13px}.hlinks a{display:flex;gap:8px;align-items:center}
.nav{background:#151517;border-top:1px solid #222}.nav .wrap{display:flex;gap:26px;align-items:center;min-height:46px;font-family:var(--hd);font-weight:700;font-size:17px;letter-spacing:.04em;text-transform:uppercase;overflow-x:auto;white-space:nowrap}
.nav .of{margin-left:auto;background:var(--acc);padding:7px 14px;border-radius:4px}
.h2{font-family:var(--hd);font-style:italic;font-weight:800;font-size:clamp(32px,4vw,44px);text-transform:uppercase;margin:0 0 28px;line-height:1}
.kick{color:var(--acc2);font-weight:700;font-size:13px;letter-spacing:.16em;text-transform:uppercase}
.btn{display:inline-block;background:var(--acc);color:#fff;font-family:var(--hd);font-weight:800;font-size:19px;letter-spacing:.06em;text-transform:uppercase;padding:15px 32px;border-radius:6px;border:0;cursor:pointer;text-align:center}
.btn:hover{color:#fff;filter:brightness(1.1)}.btn.out{background:transparent;border:2px solid #fff;padding:13px 30px}
.hero{background:radial-gradient(circle at 75% 45%,#3a0507 0%,#0b0b0c 62%)}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:32px;align-items:center;padding-top:56px;padding-bottom:44px}
.hero h1{margin:0;font-family:var(--hd);font-style:italic;font-weight:900;font-size:clamp(48px,6.4vw,96px);line-height:.92;text-transform:uppercase;overflow-wrap:anywhere}
.hero h1 span{color:var(--acc)}.hero p{color:#cfcfd4;font-size:18px;max-width:460px}
.hero img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:18px;box-shadow:0 30px 80px rgba(227,16,27,.25)}
.perks{background:var(--bg2);border-top:1px solid #222;border-bottom:1px solid #222}
.perks .wrap{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;padding-top:20px;padding-bottom:20px}
.perk{display:flex;gap:12px;align-items:center;font-size:14px;line-height:1.35}.perk i{width:44px;height:44px;border-radius:50%;background:var(--acc);display:flex;align-items:center;justify-content:center;flex:none}
.perk b{display:block}.perk span{color:var(--mute)}
.cats{display:flex;flex-wrap:wrap;gap:24px;justify-content:center}
.cat{display:flex;flex-direction:column;align-items:center;gap:12px;width:128px;font-family:var(--hd);font-weight:700;font-size:18px;text-transform:uppercase;text-align:center}
.cat span{width:128px;height:128px;border-radius:50%;overflow:hidden;border:3px solid #2a2a2e;background:#fff}.cat img{width:100%;height:100%;object-fit:cover}
.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column;position:relative}
.card .im{background:var(--imgbg);aspect-ratio:1;overflow:hidden}.card .im img{width:100%;height:100%;object-fit:cover;transition:transform .3s}.card:hover .im img{transform:scale(1.05)}
.card .bd{padding:16px;display:flex;flex-direction:column;gap:6px;flex:1}
.card .ct{font-size:11px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--acc2)}
.card h3{margin:0;font-size:15px;line-height:1.3;font-weight:600}
.card .pr{font-family:var(--hd);font-size:28px;font-weight:800;font-style:italic;margin-top:4px}
.card .sm{font-size:12px;color:var(--mute)}
.card .cta{margin-top:10px;border:2px solid var(--acc);text-align:center;font-weight:700;font-size:13px;letter-spacing:.06em;text-transform:uppercase;padding:10px;border-radius:30px}
.rank{position:absolute;top:12px;left:12px;z-index:1;background:var(--acc);color:#fff;font-size:12px;font-weight:800;padding:5px 10px;border-radius:20px;text-transform:uppercase;font-style:italic}
.soldout{position:absolute;top:12px;right:12px;z-index:1;background:#444;color:#fff;font-size:12px;font-weight:700;padding:5px 10px;border-radius:20px;text-transform:uppercase}
.split{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.ban{position:relative;border-radius:18px;overflow:hidden;min-height:420px;display:block}
.ban img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ban div{position:absolute;left:0;right:0;bottom:0;padding:90px 28px 28px;background:linear-gradient(0deg,rgba(0,0,0,.92),rgba(0,0,0,.75) 55%,rgba(0,0,0,0));display:flex;flex-direction:column;gap:8px}
.ban em{font-style:normal;align-self:flex-start;font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;background:var(--acc);padding:4px 10px;border-radius:4px}
.ban strong{font-family:var(--hd);font-style:italic;font-weight:800;font-size:clamp(28px,3vw,40px);text-transform:uppercase;line-height:1}
.kitband{background:var(--acc)}.kitband .wrap{display:flex;gap:32px;align-items:center;flex-wrap:wrap;justify-content:space-between;padding-top:44px;padding-bottom:44px}
.kitband h2{margin:0;font-family:var(--hd);font-style:italic;font-weight:900;font-size:clamp(40px,5vw,56px);line-height:.95;text-transform:uppercase}
.kq{display:flex;gap:10px;flex-wrap:wrap}.kq span{background:#fff;color:#111;border-radius:12px;padding:12px 18px;text-align:center;min-width:80px;font-size:12px;font-weight:700;text-transform:uppercase}.kq b{display:block;font-family:var(--hd);font-size:32px;font-style:italic;line-height:1}
.why{background:#f2f2f4;color:#111}.why .g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.why .it{background:#fff;border-radius:14px;padding:26px;display:flex;flex-direction:column;gap:10px}.why .it b:first-child{font-family:var(--hd);font-style:italic;font-weight:900;font-size:40px;color:var(--acc);line-height:1}
.why .it span{font-size:14px;color:#55555c}
.big{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);border-radius:22px;overflow:hidden;background:linear-gradient(120deg,#1a1206,#000 60%)}
.big .tx{padding:48px;display:flex;flex-direction:column;gap:18px;justify-content:center}
.big h2{margin:0;font-family:var(--hd);font-style:italic;font-weight:900;font-size:clamp(44px,5vw,64px);line-height:.92;text-transform:uppercase}.big h2 span{color:#e9b44c}
.big img{width:100%;height:100%;min-height:380px;object-fit:cover}
.ftr{background:#000;border-top:3px solid var(--acc);color:#b3b3ba;font-size:14px}
.ftr .g{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:28px;padding-top:48px;padding-bottom:28px}
.ftr .g div{display:flex;flex-direction:column;gap:9px}.ftr b{color:#fff}
.legal{border-top:1px solid #1f1f22;font-size:12px;color:#8a8a92;padding-top:18px;padding-bottom:28px}
""",
'kyan': """
:root{--bg:#fff;--bg2:#f5efe9;--line:#ececec;--ink:#141414;--mute:#6b6b6b;--acc:#a5612f;--acc2:#a5612f;--card:#fff;--imgbg:#f7f5f3;--hd:Jost,sans-serif}
body{margin:0;background:#fff;color:var(--ink);font:16px/1.6 Inter,system-ui,sans-serif}
a{color:inherit;text-decoration:none}a:hover{color:var(--acc)}
*{box-sizing:border-box;min-width:0}img{max-width:100%;display:block}
.wrap{max-width:1280px;margin:0 auto;padding:0 24px}
.bar{background:#141414;color:#fff;font-size:13px;letter-spacing:.04em;text-align:center;padding:10px 16px}
.hdr{border-bottom:1px solid var(--line)}.hdr .top{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:16px;padding-top:16px;padding-bottom:12px}
.logo img{height:60px;width:auto}
.search{display:flex;align-items:center;gap:8px;border-bottom:1px solid #141414;max-width:260px;padding:6px 0}
.search input{border:0;outline:0;font:inherit;font-size:14px;width:100%;background:transparent}
.hlinks{display:flex;gap:20px;justify-content:flex-end;font-size:13px}
.nav{display:flex;justify-content:center;gap:36px;padding:4px 24px 16px;font-family:var(--hd);font-size:15px;letter-spacing:.12em;text-transform:uppercase;overflow-x:auto;white-space:nowrap}
.h2{margin:0 0 10px;text-align:center;font-family:var(--hd);font-weight:300;font-size:clamp(32px,4vw,44px);line-height:1.1}
.sub{margin:0 0 36px;text-align:center;color:var(--mute);font-size:15px}
.kick{font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:var(--acc);font-weight:600}
.btn{display:inline-block;background:#141414;color:#fff;padding:16px 34px;font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:600;border:0;cursor:pointer;text-align:center}
.btn:hover{color:#fff;background:#333}.btn.out{background:transparent;color:#141414;border:1px solid #141414;padding:15px 32px}
.hero{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);min-height:600px;background:var(--bg2)}
.hero .ph{position:relative;min-height:420px}.hero .ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero .tx{padding:64px clamp(24px,5vw,80px);display:flex;flex-direction:column;justify-content:center;gap:22px}
.hero h1{margin:0;font-family:var(--hd);font-weight:300;font-size:clamp(44px,5.2vw,76px);line-height:1.04;letter-spacing:-.02em}
.hero p{margin:0;font-size:17px;color:#4a4a4a;max-width:440px}
.cats{display:flex;flex-wrap:wrap;gap:28px;justify-content:center}
.cat{display:flex;flex-direction:column;align-items:center;gap:14px;width:150px;font-family:var(--hd);font-size:16px;letter-spacing:.08em;text-transform:uppercase}
.cat span{width:150px;height:150px;border-radius:50%;overflow:hidden;background:var(--bg2)}.cat img{width:100%;height:100%;object-fit:cover}
.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.card{display:flex;flex-direction:column;gap:8px;position:relative}
.card .im{background:var(--imgbg);aspect-ratio:4/5;overflow:hidden}.card .im img{width:100%;height:100%;object-fit:cover;transition:transform .4s}.card:hover .im img{transform:scale(1.04)}
.card .bd{display:flex;flex-direction:column;gap:6px}
.card .ct{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--acc);font-weight:600;margin-top:4px}
.card h3{margin:0;font-family:var(--hd);font-weight:400;font-size:19px;line-height:1.25}
.card .sm{font-size:13px;color:var(--mute)}
.card .pr{font-size:17px;font-weight:600}
.card .cta{align-self:flex-start;border:1px solid #141414;padding:9px 16px;font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:600;margin-top:4px}
.rank{position:absolute;top:12px;left:12px;z-index:1;background:#fff;font-size:11px;letter-spacing:.12em;text-transform:uppercase;padding:5px 10px;font-weight:600}
.soldout{position:absolute;top:12px;right:12px;z-index:1;background:#141414;color:#fff;font-size:11px;letter-spacing:.12em;text-transform:uppercase;padding:5px 10px;font-weight:600}
.edit{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);background:#141414;color:#fff}
.edit .tx{padding:72px clamp(24px,6vw,96px);display:flex;flex-direction:column;justify-content:center;gap:22px}
.edit h2{margin:0;font-family:var(--hd);font-weight:300;font-size:clamp(40px,4.5vw,56px);line-height:1.05}.edit p{margin:0;color:#c9c9c9;font-size:17px;max-width:460px}
.edit .ph{position:relative;min-height:480px}.edit .ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.r3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
.r3 .im{aspect-ratio:1;overflow:hidden;background:var(--imgbg)}.r3 .im img{width:100%;height:100%;object-fit:cover}
.r3 .n{display:flex;gap:14px;align-items:baseline;margin-top:14px}.r3 .n>b{font-family:var(--hd);font-weight:300;font-size:46px;color:var(--acc);line-height:1}
.split{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.tile{position:relative;display:block;aspect-ratio:1;overflow:hidden;background:var(--bg2)}.tile img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.tile div{position:absolute;left:28px;bottom:28px;background:#fff;padding:22px 26px;max-width:320px}.tile strong{display:block;font-family:var(--hd);font-size:28px;font-weight:400;margin:6px 0}
.act{background:var(--bg2)}.act .g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}.act .it{background:#fff;padding:28px;display:flex;flex-direction:column;gap:10px}.act .it b{font-family:var(--hd);font-size:26px;font-weight:400}.act .it span{font-size:14px;color:#5a5a5a}
.ftr{background:#141414;color:#bdbdbd;font-size:14px}.ftr .g{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:28px;padding-top:56px;padding-bottom:28px}
.ftr .g div{display:flex;flex-direction:column;gap:9px}.ftr b{color:#fff;font-weight:600}
.legal{border-top:1px solid #2a2a2a;font-size:12px;color:#8a8a8a;padding-top:18px;padding-bottom:28px}
""",
}

CSS_COMUM = """
html,body{overflow-x:clip}
.sec{padding-top:64px;padding-bottom:40px}
.row{display:flex;justify-content:space-between;align-items:end;gap:16px;flex-wrap:wrap;margin-bottom:28px}
.sr{position:absolute;left:-9999px}
.crumb{font-size:13px;color:var(--mute);padding-top:20px}
.pdp{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:48px;padding-top:24px;padding-bottom:56px}
.gal .main{background:var(--imgbg);border-radius:14px;overflow:hidden;aspect-ratio:1}.gal .main img{width:100%;height:100%;object-fit:contain}
.thumbs{display:flex;gap:10px;margin-top:12px;flex-wrap:wrap}.thumbs button{width:76px;height:76px;padding:0;border:2px solid transparent;border-radius:8px;overflow:hidden;background:var(--imgbg);cursor:pointer}
.thumbs button[aria-pressed=true]{border-color:var(--acc)}.thumbs img{width:100%;height:100%;object-fit:cover}
.info{display:flex;flex-direction:column;gap:16px}
.info h1{margin:0;font-family:var(--hd);font-size:clamp(30px,3.4vw,44px);line-height:1.05}
.price{font-size:34px;font-weight:700;font-family:var(--hd)}.price small{font-size:14px;font-weight:500;color:var(--mute);font-family:Inter,sans-serif;margin-left:6px}
.kits{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;border:0;padding:0;margin:0}
.kits legend{font-weight:600;margin-bottom:10px;font-size:15px}
.kit{position:relative;border:2px solid var(--line);border-radius:12px;padding:14px;cursor:pointer;display:flex;flex-direction:column;gap:3px;font-size:13px;background:var(--card)}
.kit input{position:absolute;opacity:0}.kit:has(input:checked){border-color:var(--acc);box-shadow:0 0 0 1px var(--acc)}
.kit:has(input:focus-visible){outline:3px solid var(--acc2);outline-offset:2px}
.kit b{font-size:15px}.kit .kv{font-size:17px;font-weight:700}.kit .ks{color:var(--mute)}
.kit .off{position:absolute;top:-10px;right:10px;background:var(--acc);color:#fff;font-size:11px;font-weight:700;padding:2px 8px;border-radius:10px}
.kit .fg{color:#1a9b4b;font-weight:700;font-size:12px}
.ship{font-size:14px;padding:12px 14px;border-radius:10px;background:var(--bg2);border:1px solid var(--line)}
.buy{font-size:20px;padding:18px}
.buy[aria-disabled=true]{background:#777;pointer-events:none}
.ul{margin:0;padding-left:20px}.ul li{margin:4px 0}
.faq details{border-bottom:1px solid var(--line);padding:14px 0}.faq summary{cursor:pointer;font-weight:600}
.note{font-size:12px;color:var(--mute);line-height:1.6}
.doc{max-width:820px;margin:0 auto;padding:40px 24px 64px}.doc h1{font-family:var(--hd)}.doc h2{font-family:var(--hd);font-size:22px;margin-top:28px}
.wa{position:fixed;right:16px;bottom:16px;z-index:9}
.mbar{display:none}
@media (max-width:860px){.hero .wrap,.hero,.split,.big,.edit,.pdp{grid-template-columns:1fr!important}.grid,.why .g,.act .g,.perks .wrap{grid-template-columns:repeat(2,minmax(0,1fr))!important}.r3{grid-template-columns:1fr!important}.ftr .g{grid-template-columns:1fr 1fr!important}.hlinks span{display:none}.hdr .top{grid-template-columns:auto 1fr auto!important}.hdr .top .search{display:none}
.mbar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:10;gap:12px;align-items:center;justify-content:space-between;padding:10px 16px;background:var(--bg);border-top:1px solid var(--line)}.mbar .btn{padding:12px 22px;font-size:15px}body.has-mbar{padding-bottom:72px}}
@media (prefers-reduced-motion: reduce){*{transition:none!important}}
"""

ICON = {
 'truck': 'M3 7h11v9H3zM14 10h4l3 3v3h-7', 'pix': 'M12 3l9 9-9 9-9-9z', 'card': 'M3 6h18v12H3zM3 10h18',
 'shield': 'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z', 'user': 'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21c1-4 4-6 8-6s7 2 8 6',
 'search': 'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM20 20l-4-4', 'mail': 'M3 6h18v12H3zM3 7l9 6 9-6',
}
def svg(name, color='currentColor', size=22, sw=1.8):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" aria-hidden="true"><path d="{ICON[name]}"/></svg>'

def head(b, title, desc, path, extra='', og=None):
    B = BRANDS[b]
    url = f'{BASE}/{b}/{path}'
    ogimg = og or f'{BASE}/{b}/img/home-hero-1400.webp'
    return f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}"><meta name="robots" content="index,follow">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{ogimg}"><meta property="og:url" content="{url}">
<link rel="icon" href="/{b}/img/logo.webp">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{B['fonts']}&display=swap">
<link rel="stylesheet" href="/{b}/site.css">
<script>window.LOJA_ROOT="/";window.LOJA_TRACK={TRACK};</script><script src="/assets/tracking.js"></script>
<script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','{PIXEL}');fbq('track','PageView');</script>
{extra}
</head><body>'''

def header(b):
    B = BRANDS[b]
    bar = 'FRETE GRÁTIS nas compras a partir de R$ 200 · Abaixo disso, frete calculado no checkout · Pix, boleto ou cartão em até 12x'
    if b == 'kromus':
        nav = ''.join(f'<a href="/kromus/#{slug(c)}">{E(c)}</a>' for c in B.get('nav', B['cats'])[:7])
        return f'''<div class="bar">{bar}</div>
<header class="hdr"><div class="wrap">
<a class="logo" href="/kromus/" aria-label="Kromus Suplementos — início"><img src="/kromus/img/logo.webp" alt="Kromus Suplementos" width="126" height="52"></a>
<form class="search" action="/kromus/" role="search"><label class="sr" for="q">Buscar produtos</label><input id="q" name="q" type="search" placeholder="O que você procura? Creatina, pré-treino, magnésio…"><button type="submit" aria-label="Buscar" style="border:0;background:none;cursor:pointer">{svg('search','#111',20,2)}</button></form>
<nav class="hlinks" aria-label="Atendimento"><a href="/kromus/contato.html">{svg('mail','#fff')}<span>Atendimento<br><b>Fale conosco</b></span></a><a href="/kromus/trocas-e-reembolso.html">{svg('shield','#fff')}<span>Garantia<br><b>7 dias</b></span></a></nav>
</div>
<nav class="nav" aria-label="Categorias"><div class="wrap"><a href="/kromus/#produtos">☰ Todos os produtos</a>{nav}<a class="of" href="/kromus/#kits">Monte seu kit</a></div></nav>
</header>'''
    nav = ''.join(f'<a href="/kyan/#{slug(c)}">{E(c)}</a>' for c in B['cats'])
    return f'''<div class="bar">{bar}</div>
<header class="hdr"><div class="wrap top">
<form class="search" action="/kyan/" role="search">{svg('search','#141414',18,1.6)}<label class="sr" for="q">Buscar</label><input id="q" name="q" type="search" placeholder="Buscar sérum, creme…"></form>
<a class="logo" href="/kyan/" aria-label="Kyan — início"><img src="/kyan/img/logo.webp" alt="Kyan Cosmetic Technology" width="130" height="60"></a>
<nav class="hlinks" aria-label="Atendimento"><a href="/kyan/contato.html">{svg('mail','#141414',20,1.6)}<span>Fale conosco</span></a></nav>
</div>
<nav class="nav" aria-label="Categorias"><a href="/kyan/#produtos">Todos</a>{nav}<a href="/kyan/#produtos">Mais vendidos</a></nav>
</header>'''

WA = '5521959157482'
WA_BTN = '''<a id="wa-btn" href="https://wa.me/5521959157482" target="_blank" rel="noopener" aria-label="Tire suas dúvidas pelo WhatsApp" style="position:fixed;right:18px;bottom:18px;z-index:999;display:flex;align-items:center;gap:8px;background:#25D366;color:#fff;font:600 14px/1 Inter,sans-serif;padding:12px 16px;border-radius:999px;box-shadow:0 6px 20px rgba(0,0,0,.25);text-decoration:none"><svg width="22" height="22" viewBox="0 0 32 32" fill="#fff" aria-hidden="true"><path d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.5.7 4.8 2 6.8L3 29l6.8-2.2c1.9 1.1 4 1.6 6.2 1.6 7 0 12.7-5.6 12.7-12.6S23 3 16 3zm0 23c-2 0-3.9-.6-5.5-1.6l-.4-.2-4 1.3 1.3-3.9-.3-.4c-1.1-1.7-1.7-3.6-1.7-5.6C5.4 9.9 10.2 5.2 16 5.2s10.6 4.7 10.6 10.4S21.8 26 16 26zm5.8-7.8c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.4.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.7s1.2 3.2 1.4 3.4c.2.2 2.4 3.6 5.8 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg><span>Dúvidas?</span></a>
<script>(function(){try{var a=document.getElementById('wa-btn');var h=document.querySelector('main h1');var t=h?h.textContent.trim():'';var m='Olá! Vim pelo site da __LOJA__'+(t&&!/^Kromus|^Kyan/.test(t)?' e tenho uma dúvida sobre '+t:' e tenho uma dúvida')+'.';a.href='https://wa.me/5521959157482?text='+encodeURIComponent(m)}catch(e){}})();</script>'''

def footer(b):
    B = BRANDS[b]
    marca = (f'<img src="/kromus/img/logo.webp" alt="Kromus Suplementos" style="height:56px;width:auto;align-self:flex-start">' if b == 'kromus'
             else '<span style="font-family:Jost,sans-serif;font-size:34px;color:#fff;line-height:1">Kyan<small style="display:block;font-size:10px;letter-spacing:.3em;text-transform:uppercase;margin-top:6px">Cosmetic Technology</small></span>')
    cats = ''.join(f'<a href="/{b}/#{slug(c)}">{E(c)}</a>' for c in B['cats'][:5])
    outra = ('<a href="/kyan/">Kyan Cosmetic Technology</a>' if b == 'kromus' else '<a href="/kromus/">Kromus Suplementos</a>')
    return f'''<footer class="ftr"><div class="wrap g">
<div>{marca}<span>{'Suplementos produzidos, rotulados e enviados por nós.' if b=='kromus' else 'Dermocosméticos para rosto, corpo e cabelos.'} Instagram e TikTok: {B['social']}</span></div>
<div><b>Produtos</b>{cats}</div>
<div><b>Institucional</b><a href="/{b}/politica-de-privacidade.html">Política de privacidade</a><a href="/{b}/trocas-e-reembolso.html">Trocas e devoluções</a><a href="/{b}/frete-e-entrega.html">Frete e entrega</a><a href="/{b}/termos-de-uso.html">Termos de uso</a><a href="/{b}/contato.html">Contato</a></div>
<div><b>Atendimento</b><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp (21) 95915-7482</a><span>{B['email']}</span><span>Segunda a sexta, horário comercial</span><b style="margin-top:8px">Conheça também</b>{outra}</div>
</div><div class="wrap legal">{EMPRESA}. {B['aviso']} © 2026 {B['nome']}.</div></footer>''' + WA_BTN.replace('__LOJA__', B['nome'])

def slug(s):
    import unicodedata, re
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def img(b, p, i=1, size=500):
    return f'/{b}/img/{p["slug"]}-{i}-{size}.webp'

def card(b, p, rank=None):
    k = kits(p); k1 = k[0]
    esg = p.get('esgotado')
    badge = f'<span class="rank">{"Nº %d em vendas" % rank if b=="kromus" else rank}</span>' if rank else ''
    so = '<span class="soldout">Esgotado</span>' if esg else ''
    cta = 'Ver produto' if esg else ('Comprar' if b == 'kromus' else 'Ver produto')
    return f'''<article class="card" data-busca="{E((p['nome']+' '+p['cat']).lower())}">{badge}{so}
<a class="im" href="/{b}/{p['slug']}/"><img src="{img(b,p)}" alt="{E(p['nome'])}" loading="lazy" width="500" height="500"></a>
<div class="bd"><span class="ct">{E(p['cat'])}</span><h3><a href="/{b}/{p['slug']}/">{E(p['nome'])}</a></h3><span class="sm">{E(p['destaque'])}</span>
<span class="pr">{'Esgotado' if esg else brl(k1['preco'])}</span><span class="sm">{'Avisaremos quando voltar' if esg else 'Kits com até %d%% de desconto' % k[-1]['desc']}</span>
<a class="cta" href="/{b}/{p['slug']}/">{cta}</a></div></article>'''

SEARCH_JS = '''<script>(function(){var q=new URLSearchParams(location.search).get('q');if(!q)return;q=q.toLowerCase();var n=0;document.querySelectorAll('#produtos .card').forEach(function(c){var ok=c.dataset.busca.indexOf(q)>-1;c.style.display=ok?'':'none';if(ok)n++});var h=document.getElementById('busca-info');if(h){h.textContent=n?('Resultados para “'+q+'”'):('Nenhum produto encontrado para “'+q+'”');h.hidden=false}var s=document.getElementById('produtos');if(s)s.scrollIntoView();var i=document.getElementById('q');if(i)i.value=q})();</script>'''

def home_kromus():
    b = 'kromus'; P = {p['slug']: p for p in KROMUS}
    def C(s): return P[s]
    catimg = {'Creatinas': 'creatina-monohidratada-250g-black', 'Pré-treino': 'energy-power-150g', 'Energia': 'bravix-drink-150g', 'Linha Femme': 'creatine-femme-150g',
              'Bem-estar': 'magnesio-trio-pro', 'Foco': 'neuro-active', 'Cabelo e unhas': 'kerafios-a-z'}
    for c in BRANDS[b]['cats']:
        if c not in catimg:
            ps = [p for p in KROMUS if p['cat'] == c]
            if ps: catimg[c] = ps[0]['slug']
    catimg = {c: catimg[c] for c in BRANDS[b]['cats'] if c in catimg}
    cats = ''.join(f'<a class="cat" href="#{slug(c)}"><span><img src="{img(b,C(s))}" alt="" loading="lazy"></span>{E(c)}</a>' for c, s in catimg.items())
    top = ['creatina-monohidratada-250g-black', 'creatina-red-300g', 'super-treino-150g', 'creatine-femme-150g']
    tops = ''.join(card(b, C(s), i + 1) for i, s in enumerate(top))
    secs = ''
    for c in BRANDS[b]['cats']:
        ps = [p for p in KROMUS if p['cat'] == c]
        if ps:
            secs += f'<h3 id="{slug(c)}" style="font-family:var(--hd);font-style:italic;font-size:28px;text-transform:uppercase;margin:36px 0 16px;scroll-margin-top:20px">{E(c)}</h3><div class="grid">' + ''.join(card(b, p) for p in ps) + '</div>'
    perks = [('truck', 'Frete grátis a partir de R$ 200', 'Abaixo, calculado no checkout'), ('pix', 'Pague com Pix', 'Aprovação imediata'), ('card', 'Até 12x no cartão', 'Parcelamento no checkout'), ('shield', 'Garantia de 7 dias', 'Troca ou devolução fácil')]
    perks = ''.join(f'<div class="perk"><i>{svg(i,"#fff",22,2)}</i><span style="color:inherit"><b>{t}</b><span>{d}</span></span></div>' for i, t, d in perks)
    why = [('01', 'Produção própria', 'Fórmulas produzidas, rotuladas e enviadas pela nossa equipe.'), ('02', 'Rótulo transparente', 'Composição e tabela nutricional na página de cada produto.'),
           ('03', 'Kits de 1 a 5 unidades', 'Escolha a quantidade e pague menos por unidade.'), ('04', 'Compra segura', 'Pagamento processado pela RXPAY, com Pix, boleto e cartão.')]
    why = ''.join(f'<div class="it"><b>{n}</b><b style="font-size:17px">{t}</b><span>{d}</span></div>' for n, t, d in why)
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Kromus Suplementos", "url": f"{BASE}/kromus/", "logo": f"{BASE}/kromus/img/logo.webp", "email": BRANDS[b]['email']}
    h = head(b, 'Kromus Suplementos | Creatina, pré-treino e suplementos', 'Loja oficial Kromus Suplementos: creatinas, pré-treinos, energia e bem-estar em kits de 1 a 5 unidades. Frete grátis a partir de R$ 200.', '',
             f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    return h + header(b) + f'''<main>
<section class="hero"><div class="wrap">
<div style="display:flex;flex-direction:column;gap:22px"><span class="kick">Elite Series</span>
<h1>Creatina<br><span>Monohidratada</span><br>100% pura</h1>
<p>250 g de creatina monohidratada pura, sem sabor, com rótulo holográfico Kromus. A partir de {brl(PRECOS['creatina250'][1])}.</p>
<div style="display:flex;gap:14px;flex-wrap:wrap"><a class="btn" href="/kromus/creatina-monohidratada-250g-black/">Comprar agora</a><a class="btn out" href="#kits">Ver kits</a></div></div>
<img src="/kromus/img/home-hero-1400.webp" alt="Pote da Creatina Monohidratada Kromus 250 g ao lado de anilhas e shaker" width="700" height="700">
</div></section>
<section class="perks"><div class="wrap">{perks}</div></section>
<section class="wrap sec"><h2 class="h2" style="text-align:center">Busque por objetivo</h2><div class="cats">{cats}</div></section>
<section class="wrap sec"><div class="row"><div><div class="kick">Ranking</div><h2 class="h2" style="margin:6px 0 0">Os mais vendidos</h2></div><a href="#produtos" style="font-weight:600;border-bottom:2px solid var(--acc)">Ver todos os produtos</a></div><div class="grid">{tops}</div></section>
<section class="wrap" style="padding-bottom:56px"><div class="split">
<a class="ban" href="/kromus/creatine-femme-150g/"><img src="/kromus/img/home-femme-1400.webp" alt="Creatine Femme Kromus sobre pedestal de mármore" loading="lazy"><div><em style="background:#d6336c">Linha Femme</em><strong>Creatine Femme sabor Blue Ice</strong><span style="font-weight:700">Conhecer →</span></div></a>
<a class="ban" href="/kromus/creatina-red-300g/"><img src="/kromus/img/home-red-1400.webp" alt="Pote da Creatina RED Kromus 300 g" loading="lazy"><div><em>300 g</em><strong>Creatina RED · zero açúcar</strong><span style="font-weight:700">Conhecer →</span></div></a>
</div></section>
<section class="kitband" id="kits"><div class="wrap"><div style="flex:1 1 420px"><h2>Monte seu kit e economize</h2><p style="margin:12px 0 0;font-size:17px;max-width:560px">Cápsulas em kits de 1 a 5 potes, pós e creatinas de 1 a 3. Quanto mais unidades, menor o preço de cada uma, e a partir de R$ 200 o frete é grátis.</p></div>
<div class="kq"><span><b>1</b>pote</span><span><b>2</b>potes</span><span style="background:#111;color:#fff"><b>3</b>potes</span><span><b>4</b>potes</span><span><b>5</b>potes</span></div></div></section>
<section class="wrap sec" id="produtos"><h2 class="h2">Linha completa Kromus</h2><p id="busca-info" class="kick" hidden></p>{secs}</section>
<section class="wrap" style="padding:24px 24px 64px"><div class="big"><div class="tx"><span class="kick" style="color:#e9b44c">Pré-workout</span><h2>Hercules <span>Force</span></h2>
<p style="margin:0;font-size:17px;color:#d3cbbd;max-width:420px">Beta-alanina, taurina e maltodextrina em pote de 200 g para o seu pré-treino.</p>
<a class="btn" href="/kromus/hercules-force-200g/" style="align-self:flex-start;background:#e9b44c;color:#1a1206">Quero o Hercules</a></div>
<img src="/kromus/img/home-hercules-1400.webp" alt="Pote do pré-treino Hercules Force Kromus 200 g" loading="lazy"></div></section>
<section class="why"><div class="wrap sec" style="padding-bottom:64px"><h2 class="h2" style="text-align:center">Por que Kromus?</h2><div class="g">{why}</div></div></section>
</main>''' + footer(b) + SEARCH_JS + '</body></html>'

def home_kyan():
    b = 'kyan'; P = {p['slug']: p for p in KYAN}
    needs = [('Rosto', 'home-renew'), ('Hidratação', 'home-hidrat'), ('Corpo', None), ('Cabelos', None)]
    needimg = {'Rosto': '/kyan/img/home-renew-700.webp', 'Hidratação': '/kyan/img/home-hidrat-700.webp', 'Corpo': img(b, P['klarite-serum-corporal']), 'Cabelos': img(b, P['keraforce-boost']),
               'Pós-depilação': img(b, P['pelo-depil']), 'Firmeza corporal': img(b, P['bumbum-bombom-300g'])}
    tgt = {'Rosto': 'rosto', 'Hidratação': 'rosto', 'Corpo': 'corpo', 'Cabelos': 'cabelos', 'Pós-depilação': 'corpo', 'Firmeza corporal': 'corpo'}
    cats = ''.join(f'<a class="cat" href="#{tgt[n]}"><span><img src="{u}" alt="" loading="lazy"></span>{E(n)}</a>' for n, u in needimg.items())
    order = ['serum-repair-ghk-cu', 'apitox-lift', 'derma-renew-serum', 'k-derm-gold-60g']
    badges = {'serum-repair-ghk-cu': 'Mais vendido', 'apitox-lift': 'Novo'}
    best = ''.join(card(b, P[s], badges.get(s)) for s in order)
    secs = ''
    for c in BRANDS[b]['cats']:
        ps = [p for p in KYAN if p['cat'] == c]
        secs += f'<h3 id="{slug(c)}" style="font-family:var(--hd);font-weight:300;font-size:30px;margin:40px 0 18px;scroll-margin-top:20px">{E(c)}</h3><div class="grid">' + ''.join(card(b, p) for p in ps) + '</div>'
    rit = [('1', 'Limpe', 'Comece com a pele limpa e seca, sem resíduos de maquiagem.', '/kyan/img/home-hidrat-700.webp', 'Mulher tocando o rosto com a pele limpa'),
           ('2', 'Sérum', 'Aplique algumas gotas do sérum e espalhe com leves batidinhas.', img(b, P['serum-repair-ghk-cu']), 'Frasco do Sérum Repair GHK-Cu Kyan'),
           ('3', 'Creme', 'Finalize com o creme para completar a rotina.', img(b, P['k-derm-gold-60g']), 'Bisnaga do creme K-Derm Gold Kyan')]
    rit = ''.join(f'<div><div class="im"><img src="{u}" alt="{a}" loading="lazy"></div><div class="n"><b>{n}</b><div><b style="font-family:var(--hd);font-weight:500;font-size:20px">{t}</b><div style="font-size:14px;color:#5a5a5a;margin-top:4px">{d}</div></div></div></div>' for n, t, d, u, a in rit)
    acts = [('GHK-Cu', 'Tripeptídeo de cobre, ativo do nosso Sérum Repair.', 'serum-repair-ghk-cu'), ('PDRN', 'Polinucleotídeos presentes na linha PDRN e no Apitox Lift.', 'pdrn-cobre-peptideos'),
            ('Exossomos', 'Presentes no Sérum Repair e na linha PDRN.', 'serum-repair-ghk-cu'), ('Peptídeos', 'Cadeias de aminoácidos usadas nas fórmulas faciais Kyan.', 'pdrn-cobre-peptideos')]
    acts = ''.join(f'<div class="it"><b>{t}</b><span>{d}</span><a href="/kyan/{s}/" style="font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:600;color:var(--acc)">Ver produto →</a></div>' for t, d, s in acts)
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Kyan Cosmetic Technology", "url": f"{BASE}/kyan/", "logo": f"{BASE}/kyan/img/logo.webp", "email": BRANDS[b]['email']}
    h = head(b, 'Kyan Cosmetic Technology | Sérum facial, cremes e cuidados', 'Loja oficial Kyan Cosmetic Technology: séruns faciais, cremes, cuidados corporais e capilares. Frete grátis a partir de R$ 200.', '',
             f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    return h + header(b) + f'''<main>
<section class="hero"><div class="ph"><img src="/kyan/img/home-hero-1400.webp" alt="Mulher aplicando o sérum facial Apitox Lift Kyan com conta-gotas" width="700" height="700"></div>
<div class="tx"><span class="kick">Lançamento · Sérum facial</span><h1>Apitox Lift.<br>O seu ritual de cuidado começa aqui.</h1>
<p>Sérum facial com PDRN em frasco de 30 ml com conta-gotas. Algumas gotas na pele limpa, de manhã e à noite.</p>
<div style="display:flex;gap:14px;flex-wrap:wrap"><a class="btn" href="/kyan/apitox-lift/">Comprar</a><a class="btn out" href="#rosto">Conhecer a linha</a></div></div></section>
<section class="wrap sec"><h2 class="h2">Compre por necessidade</h2><p class="sub">Encontre o cuidado certo para cada parte da sua rotina.</p><div class="cats">{cats}</div></section>
<section class="wrap sec"><div class="row"><h2 class="h2" style="text-align:left;margin:0">Os favoritos da Kyan</h2><a href="#produtos" style="font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:600;border-bottom:1px solid #141414">Ver todos</a></div><div class="grid">{best}</div></section>
<section class="edit"><div class="tx"><span class="kick" style="color:#d79a69">Linha PDRN</span><h2>PDRN, exossomos<br>e peptídeos.</h2><p>Sérum facial com PDRN, exossomos e peptídeos em frasco âmbar de 30 ml. Textura leve, para a rotina de manhã e de noite.</p>
<a class="btn" href="/kyan/pdrn-cobre-peptideos/" style="align-self:flex-start;background:#fff;color:#141414">Descobrir</a></div><div class="ph"><img src="/kyan/img/home-pdrn-1400.webp" alt="Frasco âmbar do sérum PDRN Kyan sobre pedra" loading="lazy"></div></section>
<section class="wrap sec" style="padding-top:80px"><h2 class="h2">Seu ritual em 3 passos</h2><p class="sub">Uma rotina simples para manhã e noite.</p><div class="r3">{rit}</div></section>
<section class="wrap" style="padding-bottom:64px"><div class="split">
<a class="tile" href="/kyan/k-derm-gold-60g/"><img src="/kyan/img/home-kderm-1400.webp" alt="Bisnaga do creme K-Derm Gold Kyan 60 g" loading="lazy"><div><span class="kick">Tecnologia coreana</span><strong>K-Derm Gold</strong><span style="font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:600;border-bottom:1px solid #141414">Comprar</span></div></a>
<a class="tile" href="/kyan/bumbum-bombom-300g/"><img src="/kyan/img/home-bumbum-1400.webp" alt="Potes do creme Bumbum Bombom Kyan" loading="lazy"><div><span class="kick">Corpo · 300 g</span><strong>Bumbum Bombom</strong><span style="font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:600;border-bottom:1px solid #141414">Comprar</span></div></a>
</div></section>
<section class="wrap sec" id="produtos" style="padding-top:24px"><h2 class="h2">Todos os produtos</h2><p id="busca-info" class="sub" hidden></p>{secs}</section>
<section class="act"><div class="wrap sec" style="padding-bottom:64px"><h2 class="h2" style="margin-bottom:36px">Ativos que você encontra na Kyan</h2><div class="g">{acts}</div></div></section>
</main>''' + footer(b) + SEARCH_JS + '</body></html>'

def pdp(b, p):
    B = BRANDS[b]; k = kits(p); esg = p.get('esgotado')
    n = len(p['imgs'])
    thumbs = ''.join(f'<button type="button" aria-label="Ver imagem {i}" aria-pressed="{"true" if i==1 else "false"}" data-src="{img(b,p,i,1000)}"><img src="{img(b,p,i,500)}" alt="" loading="lazy"></button>' for i in range(1, n + 1)) if n > 1 else ''
    u1, u2 = p['unidade']
    kitsh = ''
    for x in k:
        lab = f'{x["q"]} {u1 if x["q"]==1 else u2}'
        off = f'<span class="off">-{x["desc"]}%</span>' if x['desc'] else ''
        fg = '<span class="fg">✓ Frete grátis</span>' if x['gratis'] else '<span class="ks">+ frete no checkout</span>'
        kitsh += f'''<label class="kit">{off}<input type="radio" name="kit" value="{x['q']}" data-preco="{x['preco']:.2f}" data-url="{E(x['url'])}" data-gratis="{1 if x['gratis'] else 0}"{' checked' if x['q']==1 else ''}{' disabled' if esg else ''}>
<b>{lab}</b><span class="kv">{brl(x['preco'])}</span><span class="ks">{brl(x['unit'])} / {u1}</span>{fg}</label>'''
    itens = ''.join(f'<li>{E(i)}</li>' for i in p['itens'])
    rel = [q for q in B['produtos'] if q['slug'] != p['slug'] and not q.get('esgotado')]
    rel = ([q for q in rel if q['cat'] == p['cat']] + [q for q in rel if q['cat'] != p['cat']])[:4]
    relh = ''.join(card(b, q) for q in rel)
    offers = [{"@type": "Offer", "sku": f"{p['slug']}-kit{x['q']}", "name": f"Kit {x['q']} {u1 if x['q']==1 else u2}", "price": f"{x['preco']:.2f}", "priceCurrency": "BRL",
               "availability": "https://schema.org/OutOfStock" if esg else "https://schema.org/InStock", "url": f"{BASE}/{b}/{p['slug']}/",
               "itemCondition": "https://schema.org/NewCondition"} for x in k]
    ld = {"@context": "https://schema.org", "@type": "Product", "name": p['nome'], "brand": {"@type": "Brand", "name": B['curto']}, "description": p['desc'],
          "image": [f"{BASE}{img(b,p,i,1000)}" for i in range(1, n + 1)], "sku": f"{p['slug']}-kit1", "category": p['cat'], "offers": offers}
    status = ('<p class="ship" style="font-weight:600">Produto esgotado no momento. Escreva para ' + B['email'] + ' para ser avisado quando voltar.</p>') if esg else ''
    buy = ('<a class="btn buy" aria-disabled="true">Esgotado</a>' if esg else
           f'<a class="btn buy" id="buy" href="{E(k[0]["url"]) or "#"}" rel="noopener"{"" if k[0]["url"] else " aria-disabled=\"true\""}>Comprar agora</a>')
    js = '''<script>(function(){var main=document.getElementById('mainimg');document.querySelectorAll('.thumbs button').forEach(function(t){t.addEventListener('click',function(){main.src=t.dataset.src;document.querySelectorAll('.thumbs button').forEach(function(x){x.setAttribute('aria-pressed',x===t?'true':'false')})})});
var buy=document.getElementById('buy'),pr=document.getElementById('preco'),mp=document.getElementById('mpreco'),sh=document.getElementById('shipmsg');
function brl(v){return 'R$ '+v.toFixed(2).replace('.',',').replace(/\\B(?=(\\d{3})+(?!\\d))/g,'.')}
function upd(){var r=document.querySelector('input[name=kit]:checked');if(!r||!buy)return;var v=parseFloat(r.dataset.preco);pr.textContent=brl(v);if(mp)mp.textContent=brl(v);
sh.innerHTML=r.dataset.gratis==='1'?'<b style="color:#1a9b4b">✓ Frete grátis</b> para todo o Brasil neste kit.':'Frete calculado no checkout pelo seu CEP. <b>Frete grátis a partir de R$ 200</b>.';
if(r.dataset.url){buy.href=r.dataset.url;buy.removeAttribute('aria-disabled');buy.textContent='Comprar agora'}else{buy.href='#';buy.setAttribute('aria-disabled','true');buy.textContent='Em breve'}}
document.querySelectorAll('input[name=kit]').forEach(function(r){r.addEventListener('change',upd)});upd();
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="rxpay.com.br"]');if(!a)return;var r=document.querySelector('input[name=kit]:checked');var v=r?parseFloat(r.dataset.preco):0;
try{fbq('track','InitiateCheckout',{content_name:document.title,currency:'BRL',value:v})}catch(x){}
try{if(window.Track&&Track.beginCheckout){Track.beginCheckout({sku:a.dataset.sku||'',nome:document.querySelector('h1').textContent,preco:v,kit:r?r.value:'1'})}}catch(x){}},true);
try{fbq('track','ViewContent',{content_name:document.querySelector('h1').textContent,currency:'BRL',value:parseFloat((document.querySelector('input[name=kit]')||{dataset:{preco:0}}).dataset.preco)})}catch(x){}
document.body.classList.add('has-mbar')})();</script>'''
    h = head(b, f'{p["nome"]} | {B["nome"]}', f'{p["nome"]} — {p["destaque"]}. Kits a partir de {brl(k[0]["preco"])}. Frete grátis a partir de R$ 200.', f'{p["slug"]}/',
             f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>', og=f'{BASE}{img(b,p,1,1000)}')
    faq = [('Como funciona o frete?', 'Nos kits a partir de R$ 200 o frete é grátis para todo o Brasil. Abaixo disso, o valor é calculado no checkout pelo seu CEP. O envio é rastreado e o código chega por e-mail.'),
           ('Quais as formas de pagamento?', 'Pix, boleto ou cartão de crédito em até 12x. O pagamento é processado pela RXPAY em ambiente seguro.'),
           ('Posso devolver?', 'Sim. Você tem 7 dias corridos a partir do recebimento para desistir da compra, conforme o artigo 49 do Código de Defesa do Consumidor.')]
    faqh = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    return h + header(b) + f'''<main class="wrap">
<nav class="crumb" aria-label="Você está em"><a href="/{b}/">Início</a> › <a href="/{b}/#{slug(p['cat'])}">{E(p['cat'])}</a> › {E(p['nome'])}</nav>
<div class="pdp">
<div class="gal"><div class="main"><img id="mainimg" src="{img(b,p,1,1000)}" alt="{E(p['nome'])}" width="1000" height="1000"></div><div class="thumbs">{thumbs}</div></div>
<div class="info"><span class="kick">{E(p['cat'])}</span><h1>{E(p['nome'])}</h1><span style="color:var(--mute)">{E(p['destaque'])}</span>
{status}
<div class="price" id="preco">{brl(k[0]['preco'])}</div>
<fieldset class="kits"><legend>Escolha o seu kit</legend>{kitsh}</fieldset>
<p class="ship" id="shipmsg">Frete calculado no checkout pelo seu CEP. <b>Frete grátis a partir de R$ 200</b>.</p>
{buy}
<p class="note" style="margin:0">Pix, boleto ou cartão em até 12x · Garantia de 7 dias · Compra segura RXPAY</p>
<div><h2 style="font-family:var(--hd);font-size:22px;margin:12px 0 8px">Sobre o produto</h2><p style="margin:0 0 10px">{E(p['desc'])}</p>{''.join(f'<p style="margin:0 0 10px">{E(t)}</p>' for t in p.get('sobre', []))}{('<p style="margin:0 0 10px"><b>Para quem é:</b> ' + E(p['para']) + '</p>') if p.get('para') else ''}<ul class="ul">{itens}</ul></div>
<div class="faq">{faqh}</div>
<p class="note">{B['aviso']}</p>
</div></div>
<section style="padding-bottom:64px"><h2 class="h2" style="{'text-align:left' if b=='kyan' else ''}">Você também pode gostar</h2><div class="grid">{relh}</div></section>
</main>
<div class="mbar"><div><small style="color:var(--mute)">{E(p['nome'][:28])}</small><br><b id="mpreco">{brl(k[0]['preco'])}</b></div><a class="btn" href="#preco">Escolher kit</a></div>
''' + footer(b) + js + '</body></html>'

def doc(b, slugp, titulo, corpo):
    B = BRANDS[b]
    return head(b, f'{titulo} | {B["nome"]}', f'{titulo} da loja {B["nome"]}.', slugp) + header(b) + f'<main class="doc"><h1>{titulo}</h1>{corpo}</main>' + footer(b) + '</body></html>'

def docs(b):
    B = BRANDS[b]; n = B['nome']; em = B['email']
    return {
     'politica-de-privacidade.html': ('Política de Privacidade', f'''<p>Esta política explica como a {n}, operada por {EMPRESA}, trata os dados pessoais de quem visita este site e compra os nossos produtos.</p>
<h2>Dados que coletamos</h2><p>No checkout (RXPAY) coletamos nome, e-mail, telefone, CPF e endereço de entrega, necessários para processar o pagamento, emitir a nota fiscal e enviar o pedido. No site usamos cookies de medição (Google Analytics, Google Ads e Meta) para entender as visitas e medir os anúncios.</p>
<h2>Como usamos</h2><p>Para processar e entregar pedidos, prestar atendimento, cumprir obrigações legais e, com o seu consentimento, enviar ofertas. Não vendemos dados pessoais.</p>
<h2>Compartilhamento</h2><p>Com a processadora de pagamentos (RXPAY), transportadoras e ferramentas de medição, apenas no necessário para cada finalidade.</p>
<h2>Seus direitos</h2><p>Conforme a LGPD, você pode pedir acesso, correção ou exclusão dos seus dados escrevendo para {em}.</p>'''),
     'trocas-e-reembolso.html': ('Trocas, Devoluções e Reembolso', f'''<p>Você pode desistir da compra em até 7 dias corridos a partir do recebimento, conforme o artigo 49 do Código de Defesa do Consumidor.</p>
<h2>Como solicitar</h2><p>Escreva para {em} com o número do pedido. Enviaremos as instruções de devolução. O produto deve voltar na embalagem original, sem sinais de uso além do necessário para conferência.</p>
<h2>Produto com defeito ou errado</h2><p>Se o produto chegar avariado ou diferente do pedido, avise em até 7 dias com fotos. Fazemos a troca sem custo de frete.</p>
<h2>Reembolso</h2><p>Após recebermos e conferirmos o produto, o reembolso é feito pelo mesmo meio de pagamento em até 10 dias úteis (no cartão, o prazo de estorno segue a operadora).</p>'''),
     'frete-e-entrega.html': ('Frete e Entrega', f'''<p><b>Frete grátis para todo o Brasil em compras a partir de R$ 200.</b> Abaixo desse valor, o frete é calculado no checkout de acordo com o CEP de entrega e pago pelo comprador.</p>
<h2>Envio</h2><p>Os pedidos são despachados em até 2 dias úteis após a confirmação do pagamento, por transportadora (Jadlog, J&amp;T ou outra disponível para o seu CEP). O código de rastreio é enviado por e-mail.</p>
<h2>Prazo</h2><p>O prazo de entrega aparece no checkout antes da finalização e varia conforme a região.</p>'''),
     'termos-de-uso.html': ('Termos de Uso', f'''<p>Ao usar este site você concorda com estes termos. Os produtos são vendidos por {EMPRESA}.</p>
<h2>Preços e disponibilidade</h2><p>Os preços valem para compras pelo site e podem mudar sem aviso. O valor cobrado é o exibido no checkout no momento da compra. Produtos esgotados não podem ser comprados.</p>
<h2>Uso dos produtos</h2><p>Siga as orientações do rótulo. {B['aviso']}</p>
<h2>Contato</h2><p>{em}</p>'''),
     'contato.html': ('Contato', f'''<p>Fale com a nossa equipe pelo WhatsApp <a href="https://wa.me/5521959157482" target="_blank" rel="noopener"><b>(21) 95915-7482</b></a> ou pelo e-mail <b style="user-select:all">{em}</b>.</p><p>Atendimento de segunda a sexta, em horário comercial. Respondemos em até 1 dia útil.</p>
<p>{EMPRESA}</p><p>Instagram e TikTok: {B['social']}</p>'''),
    }

def feed(b):
    B = BRANDS[b]; items = []
    for p in B['produtos']:
        for x in kits(p):
            u1, u2 = p['unidade']; q = x['q']
            t = (f'Kit {q} {u2} - ' if q > 1 else '') + f'{p["nome"]} {B["curto"]}'
            imgs = [f'{BASE}{img(b,p,i,1000)}' for i in range(1, len(p['imgs']) + 1)]
            extra = ''.join(f'<g:additional_image_link>{u}</g:additional_image_link>' for u in imgs[1:5])
            ship = ('<g:shipping><g:country>BR</g:country><g:service>Frete grátis</g:service><g:price>0.00 BRL</g:price></g:shipping>' if x['gratis'] else '')
            items.append(f'''<item><g:id>{p['slug']}-kit{q}</g:id><g:title>{E(t[:150])}</g:title><g:description>{E(p['desc'] + (f' Kit com {q} {u2}.' if q > 1 else ''))}</g:description>
<g:link>{BASE}/{b}/{p['slug']}/</g:link><g:image_link>{imgs[0]}</g:image_link>{extra}<g:availability>{'out_of_stock' if p.get('esgotado') else 'in_stock'}</g:availability>
<g:price>{x['preco']:.2f} BRL</g:price><g:brand>{B['curto']}</g:brand><g:condition>new</g:condition><g:identifier_exists>no</g:identifier_exists>
<g:google_product_category>{B['gcat_id']}</g:google_product_category><g:product_type>{E(B['curto'] + ' > ' + p['cat'])}</g:product_type><g:item_group_id>{p['slug']}</g:item_group_id>
<g:multipack>{q if q > 1 else 1}</g:multipack>{ship}</item>''')
    return f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:g="http://base.google.com/ns/1.0"><channel><title>{E(B["nome"])}</title><link>{BASE}/{b}/</link><description>Produtos {E(B["nome"])}</description>\n' + '\n'.join(items) + '\n</channel></rss>\n'

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(s)

def main(out=None):
    global OUT
    if out: OUT = out
    for b in BRANDS:
        root = os.path.join(OUT, b)
        write(os.path.join(root, 'site.css'), CSS[b] + CSS_COMUM)
        write(os.path.join(root, 'index.html'), home_kromus() if b == 'kromus' else home_kyan())
        urls = [f'{BASE}/{b}/']
        for p in BRANDS[b]['produtos']:
            write(os.path.join(root, p['slug'], 'index.html'), pdp(b, p)); urls.append(f'{BASE}/{b}/{p["slug"]}/')
        for f, (t, c) in docs(b).items():
            write(os.path.join(root, f), doc(b, f, t, c)); urls.append(f'{BASE}/{b}/{f}')
        write(os.path.join(root, 'feed-google.xml'), feed(b))
        write(os.path.join(root, 'sitemap.xml'), '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{u}</loc></url>' for u in urls) + '</urlset>')
    print('OK: sites Kromus e Kyan gerados.')

if __name__ == '__main__':
    main()
