#!/usr/bin/env python3
"""Comprueba espana.json contra los procesos de index.html y lista lo que falta por revisar."""
import datetime, json, re, sys
s = open('index.html', encoding='utf-8').read()
j = json.load(open('espana.json', encoding='utf-8'))
E = [l.split('|') for l in re.search(r'const E=`(.*?)`', s, re.S).group(1).split('\n')]
claves = {f'{e[0]}|{e[1]}': e for e in E}
otro = re.compile(r'Asiátic|asiátic|Asia\b|[Aa]frican|África|AfroBasket|[Pp]anamerican|Pacífico|Oceanía|Américas?\b|AmeriCup|americano|Norteamérica|Conmebol|Concacaf|grupos? [CF]\b|Clásico Mundial|Otros clasificatorios continentales')
f = r'\d{4}-\d{2}-\d{2}'
hoy = datetime.date.today()
err = []
def fecha(x, d):
    try: return datetime.date.fromisoformat(x)
    except Exception: err.append(f'fecha mala en {d}: {x}'); return hoy
if fecha(j['actualizado'], 'actualizado') > hoy: err.append('actualizado está en el futuro')
for k, r in j['resultados'].items():
    if k not in claves: err.append(f'proceso desconocido: {k}')
    if r.get('r') not in ('si', 'no', 'cancelado'): err.append(f'resultado no válido en {k}')
    if not r.get('t') or not str(r.get('f', '')).startswith('https://'): err.append(f'falta texto o fuente en {k}')
for p in j['plazas']:
    if p['proceso'] not in claves: err.append(f'proceso desconocido: {p["proceso"]}')
    if j['resultados'].get(p['proceso'], {}).get('r') != 'si': err.append(f'plaza sin resultado «si»: {p["proceso"]}')
    if not isinstance(p.get('cantidad'), int) or not str(p.get('fuente', '')).startswith('https://'): err.append(f'plaza incompleta: {p["proceso"]}')
    fecha(p['fecha'], p['proceso'])
for k, r in j['resultados'].items():
    if r.get('r') == 'si' and not any(p['proceso'] == k for p in j['plazas']): err.append(f'resultado «si» sin plaza: {k}')
for a in j.get('avances', []): fecha(a['fecha'], 'avances')
so = j.get('sin_opcion', {})
for k, t in so.items():
    if k not in claves: err.append(f'sin_opcion en proceso desconocido: {k}')
    if not t: err.append(f'falta el motivo en sin_opcion: {k}')
for p in j['plazas']:
    if 'hombres' not in p and 'mujeres' not in p: err.append(f'faltan hombres y mujeres en la plaza: {p["proceso"]}')
    elif sum(p.get(q, 0) for q in ('hombres', 'mujeres', 'mixtas')) != p.get('deportistas', p.get('cantidad')): err.append(f'hombres y mujeres no suman los deportistas: {p["proceso"]}')
cam = j.get('cambios', {})
for k, c in cam.items():
    if k not in claves: err.append(f'cambio en proceso desconocido: {k}')
    for q in ('inicio', 'fin'):
        if q in c: fecha(c[q], k)
print('PENDIENTES DE RESULTADO')
for k, e in claves.items():
    fin = cam.get(k, {}).get('fin', e[3].replace('~', ''))
    if (not otro.search(e[1]) or 'África y Europa' in e[1]) and e[8] != 'C' and fin < hoy.isoformat() and k not in j['resultados'] and k not in so: print('  ', k, fin)
print('PRÓXIMOS 60 DÍAS')
for k, e in claves.items():
    ini = cam.get(k, {}).get('inicio', e[2].replace('~', ''))
    if hoy.isoformat() <= ini <= (hoy + datetime.timedelta(60)).isoformat(): print('  ', k, ini)
print('\n'.join('ERROR ' + x for x in err) or 'Sin errores')
sys.exit(bool(err))
