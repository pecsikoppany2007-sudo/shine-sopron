# Shine: az étlap HTML-je és a logó-szimbólum beírása az index.html-be (forrás: a hely saját, háromnyelvű étlapja).
# Futtatás: python3 forras/py/epit.py && python3 eszkozok/beallit.py
import html, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
IDX = ROOT / 'site' / 'index.html'
A = {'g': ('glutén', 'Gluten', 'gluten'), 't': ('tojás', 'Ei', 'egg'), 's': ('szója', 'Soja', 'soy'),
     'l': ('laktóz', 'Laktose', 'lactose'), 'tj': ('tejtermék', 'Milchprodukt', 'dairy'), 'm': ('mustár', 'Senf', 'mustard')}
HUS = {'m': ('Marha', 'Rind', 'Beef'), 's': ('Sertés', 'Schwein', 'Pork')}
KAT = [
 ('fo', ('Főételek', 'Hauptgerichte', 'Main dishes'), [
  dict(id='cuvan', kep='cuvan', x=('tészta', 'nudeln', 'noodles'), hu='Cűván', lat='Tsuivan', cyr='Цуйван',
       d=('Házi készítésű mongol sült tészta marha- vagy sertéshússal, fejes káposztával, sárgarépával, paprikával és újhagymával.',
          'Hausgemachte mongolische Nudeln mit Rind- oder Schweinefleisch, Weißkohl, Karotten, Paprika und Frühlingszwiebeln.',
          'Homemade Mongolian noodles with beef or pork, cabbage, carrots, bell pepper and spring onions.'),
       cols=[('550 ml', '550 ml', '550 ml')], rows=[('m', [3190]), ('s', [2990])], al='gts'),
  dict(id='hosor', kep='hosor', x=('lepény', 'teigtasche', 'pastry'), hu='Hósor', lat='Khuushuur', cyr='Хуушуур',
       d=('Olajban sült tésztalepény fűszeres marha- vagy sertéshúsos töltelékkel és hagymával.',
          'Knusprig gebackene mongolische Teigtaschen mit würziger Rind- oder Schweinefleischfüllung und Zwiebeln.',
          'Crispy Mongolian fried pastry filled with seasoned beef or pork, with onions.'),
       cols=[('1 db', '1 Stk.', '1 pc'), ('5 db + saláta', '5 Stk. + Salat', '5 pcs + salad')], rows=[('m', [690, 3290]), ('s', [590, 2990])], al='gts'),
  dict(id='bodz', kep='bodz', x=('dumpling', 'knödel', 'gombóc', 'gőzben'), hu='Bódz', lat='Buuz', cyr='Бууз',
       d=('Hagyományos mongol párolt tésztagombóc fűszeres marha- vagy sertéshúsos töltelékkel és hagymával.',
          'Traditionelle mongolische gedämpfte Teigtaschen mit würziger Rind- oder Schweinefleischfüllung und Zwiebeln.',
          'Traditional Mongolian steamed dumplings filled with seasoned beef or pork, with onions.'),
       cols=[('1 db', '1 Stk.', '1 pc'), ('5 db + saláta', '5 Stk. + Salat', '5 pcs + salad')], rows=[('m', [590, 3190]), ('s', [450, 2890])], al='gts'),
 ]),
 ('leves', ('Levesek', 'Suppen', 'Soups'), [
  dict(id='harsol', kep='harsol', hu='Hár söl', lat='Khar shöl', cyr='Хар шөл',
       d=('Hagyományos mongol húsleves gambirral és házi vágott tésztával (marha).',
          'Traditionelle mongolische Fleischsuppe mit Gambir und hausgemachten geschnittenen Nudeln (Rind).',
          'Traditional Mongolian meat soup with gambir and homemade sliced noodles (beef).'),
       cols=[('350 ml', '350 ml', '350 ml'), ('500 ml + baarcag', '500 ml + Boortsog', '500 ml + boortsog')], rows=[(None, [1190, 1390])], al='gts'),
  dict(id='benstesol', kep='benstesol', hu='Benste söl', lat='Banshtai shöl', cyr='Банштай шөл',
       d=('Hagyományos mongol húsleves húsos tésztagombócokkal (marha).',
          'Traditionelle mongolische Fleischsuppe mit gefüllten Teigtaschen (Rind).',
          'Traditional Mongolian meat soup with meat-filled dumplings (beef).'),
       cols=[('350 ml', '350 ml', '350 ml'), ('500 ml + baarcag', '500 ml + Boortsog', '500 ml + boortsog')], rows=[(None, [1690, 1890])], al='gts'),
  dict(id='hoce', kep='hoce', hu='Hóce', lat='Khuitsai', cyr='Хуйцай',
       d=('Hagyományos mongol húsos-zöldséges leves húsgombócokkal és üvegtésztával (marha).',
          'Traditionelle mongolische Fleisch-Gemüsesuppe mit Fleischbällchen und Glasnudeln (Rind).',
          'Traditional Mongolian meat and vegetable soup with meatballs and glass noodles (beef).'),
       cols=[('350 ml', '350 ml', '350 ml'), ('500 ml', '500 ml', '500 ml')], rows=[(None, [1990, 2190])], al='s'),
 ]),
 ('salata', ('Saláták', 'Salate', 'Salads'), [
  dict(id='niszlel', kep='niszlel', hu='Níszlel saláta', lat='Niislel salat', cyr='Нийслэл салад',
       d=('Hagyományos mongol majonézes saláta burgonyával, sárgarépával, uborkával, tojással és zöldborsóval.',
          'Traditioneller mongolischer Mayonnaise-Salat mit Kartoffeln, Karotten, Gurke, Ei und Erbsen.',
          'Traditional Mongolian mayonnaise-based salad with potatoes, carrots, cucumber, egg and green peas.'),
       cols=[('150 ml', '150 ml', '150 ml')], rows=[(None, [490])], al='tm'),
  dict(id='kaposzta', kep='kaposzta', hu='Káposztasaláta', lat='Baitsaany salat', cyr='Байцааны салад',
       d=('Friss káposztasaláta.', 'Krautsalat.', 'Cabbage salad.'),
       cols=[('150 ml', '150 ml', '150 ml')], rows=[(None, [390])], al=''),
  dict(id='repa', kep='repa', hu='Majonézes répasaláta', lat='Luuvangiin salat', cyr='Луувангийн салад',
       d=('Sárgarépasaláta majonézzel.', 'Mayonnaise-Karottensalat.', 'Mayonnaise-based carrot salad.'),
       cols=[('150 ml', '150 ml', '150 ml')], rows=[(None, [390])], al='tm'),
 ]),
 ('pek', ('Péksütemény és tea', 'Gebäck und Tee', 'Pastry and tea'), [
  dict(id='baarcag-edes', kep=None, hu='Baarcag, édes', lat='Boortsog', cyr='Боорцог',
       d=('Hagyományos mongol csavart péksütemény, olajban sütve, édes.',
          'Traditionelles mongolisches gedrehtes, frittiertes Gebäck, süß.',
          'Traditional Mongolian twisted fried pastry, sweet.'),
       cols=[('1 db', '1 Stk.', '1 pc')], rows=[(None, [190])], al='gtlj'),
  dict(id='baarcag', kep='baarcag', hu='Baarcag, újhagymás', lat='Boortsog', cyr='Боорцог',
       d=('Hagyományos mongol péksütemény zöldhagymával, olajban sütve.',
          'Traditionelles mongolisches frittiertes Gebäck mit Frühlingszwiebeln.',
          'Traditional Mongolian fried pastry with green onions.'),
       cols=[('1 db', '1 Stk.', '1 pc')], rows=[(None, [190])], al='gt'),
  dict(id='szutece', kep=None, hu='Szúte ce', lat='Süütei tsai', cyr='Сүүтэй цай',
       d=('Hagyományos mongol sós, tejes tea.', 'Traditioneller mongolischer gesalzener Milchtee.', 'Traditional Mongolian salty milk tea.'),
       cols=[], rows=[], al='lj'),
 ]),
]
def al_keys(s):
    out, i = [], 0
    while i < len(s):
        k = 'tj' if s[i] == 'j' else s[i]
        out.append(k); i += 1
    return out
def L3(t, cls=''):
    c = f' class="{cls}"' if cls else ''
    return ''.join(f'<span{c} data-l="{l}" lang="{l}">{html.escape(x)}</span>' for l, x in zip(('hu', 'de', 'en'), t))
def ft(n): return f'{n}\u00a0Ft'
def dish(e, kat=()):
    keys = al_keys(e['al'])
    srch = ' '.join([e['hu'], e['lat'], e['cyr'], *e['d'], *kat, *e.get('x', ())] + [w for k in keys for w in A[k]]).lower()
    h = [f'<article class="etel" id="e-{e["id"]}"' + (f' data-kep="{e["kep"]}"' if e['kep'] else '') + f' data-s="{html.escape(srch)}">',
         f'<h4 class="etel__nev">{html.escape(e["hu"])}</h4>',
         f'<p class="etel__mn">{html.escape(e["lat"])} <span lang="mn">{html.escape(e["cyr"])}</span></p>',
         f'<p class="etel__le">{L3(e["d"])}</p>']
    if e['rows']:
        h.append('<table class="etel__ar"><thead><tr><td></td>' + ''.join(f'<th scope="col">{L3(c)}</th>' for c in e['cols']) + '</tr></thead><tbody>')
        for hus, prices in e['rows']:
            th = f'<th scope="row">{L3(HUS[hus])}</th>' if hus else '<th scope="row"><span class="sr">Ár</span></th>'
            h.append('<tr>' + th + ''.join(f'<td>{ft(p)}</td>' for p in prices) + '</tr>')
        h.append('</tbody></table>')
    else:
        h.append('<p class="etel__ar etel__ar--ny">' + L3(('Árát kérdezze a pultnál.', 'Preis bitte an der Theke erfragen.', 'Please ask at the counter for the price.')) + '</p>')
    if keys:
        h.append('<p class="etel__al">' + L3(('Allergének', 'Allergene', 'Allergens')) + ': ' + ', '.join(
            L3(A[k]) for k in keys) + '</p>')
    h.append('</article>')
    return ''.join(h)
parts = []
for kid, name, items in KAT:
    parts.append(f'<section class="etk" data-kat="{kid}" aria-labelledby="k-{kid}"><h3 class="etk__cim" id="k-{kid}">{L3(name)}</h3>')
    parts.extend(dish(e, name) for e in items)
    parts.append('</section>')
menu = '\n'.join(parts)
s = IDX.read_text()
s = re.sub(r'(<!-- etlap -->).*?(<!-- /etlap -->)', lambda m: m.group(1) + '\n' + menu + '\n' + m.group(2), s, flags=re.S)
sym = (ROOT / 'forras' / 'logo-symbol.html').read_text()
s = re.sub(r'(<!-- logo -->).*?(<!-- /logo -->)', lambda m: m.group(1) + sym + m.group(2), s, flags=re.S)
IDX.write_text(s)
print('etlap', len(menu), 'logo', len(sym))
# sticky képpanel az étlaphoz (asztali gépen), lusta betöltéssel
KEPEK = [('bodz', 'Bódz'), ('cuvan', 'Cűván'), ('hosor', 'Hósor'), ('harsol', 'Hár söl'), ('benstesol', 'Benste söl'), ('hoce', 'Hóce'),
         ('niszlel', 'Níszlel saláta'), ('kaposzta', 'Káposztasaláta'), ('repa', 'Répasaláta'), ('baarcag', 'Baarcag')]
DIM = {'bodz': (4800, 3584), 'hosor': (5056, 3392), 'benstesol': (5056, 3392), 'baarcag': (4800, 3584)}
def pic(n, alt, cls, sizes, eager=False):
    w, h = DIM.get(n, (5632, 3072))
    ws = (800, 1280, 1920, 2560)
    av = ', '.join(f'img/{n}-{x}.avif {x}w' for x in ws)
    jp = ', '.join(f'img/{n}-{x}.jpg {x}w' for x in ws)
    lz = '' if eager else ' loading="lazy"'
    return (f'<picture class="{cls}" data-k="{n}"><source type="image/avif" srcset="{av}" sizes="{sizes}">'
            f'<img src="img/{n}-1280.jpg" srcset="{jp}" sizes="{sizes}" width="{w//4}" height="{h//4}" alt="{html.escape(alt)}"{lz} decoding="async"></picture>')
panel = ''.join(pic(n, a, 'etlap__p' + (' is-on' if i == 0 else ''), '(min-width: 1000px) 183vh, 100vw') for i, (n, a) in enumerate(KEPEK))
s = IDX.read_text()
s = re.sub(r'(<!-- etlapkepek -->).*?(<!-- /etlapkepek -->)', lambda m: m.group(1) + panel + m.group(2), s, flags=re.S)
IDX.write_text(s)
print('kepek', len(panel))
