"""shopduck data generator: writes the raw exports of a fictional online store.

Seeded, so every run produces the same files. Standard library only.

    python generator/generate.py            # writes data/raw/
    python generator/generate.py --scale 2  # twice as many customers and orders

The files are deliberately a little messy, like real exports:
- orders.csv uses mixed date formats, blank discount cells and the string 'N/A'
- customers.json is newline-delimited JSON with an optional nested address
- products.csv has a semicolon delimiter and prices with a currency suffix
"""
import argparse, csv, json, os, random
from datetime import date, datetime, timedelta

SEED = 42
FIRST = ['Ava', 'Noah', 'Mia', 'Liam', 'Zoe', 'Ethan', 'Isla', 'Leo', 'Maya', 'Omar',
         'Priya', 'Kenji', 'Lena', 'Mateo', 'Sara', 'Yusuf', 'Chloe', 'Ivan', 'Nora', 'Ravi']
LAST = ['Smith', 'Garcia', 'Chen', 'Khan', 'Muller', 'Rossi', 'Silva', 'Novak', 'Tanaka', 'Okafor',
        'Dubois', 'Larsen', 'Patel', 'Kim', 'Haddad', 'Lopez', 'Moreau', 'Singh', 'Berg', 'Costa']
CITIES = [('Amsterdam', 'NL'), ('Berlin', 'DE'), ('Lisbon', 'PT'), ('Madrid', 'ES'), ('Paris', 'FR'),
          ('Toronto', 'CA'), ('Austin', 'US'), ('Seattle', 'US'), ('Bengaluru', 'IN'), ('Tokyo', 'JP')]
CATEGORIES = {
    'Kitchen': ['Duck Mug', 'Pour-over Kettle', 'Chef Knife', 'Cast Iron Pan', 'Spice Rack'],
    'Outdoors': ['Trail Bottle', 'Camp Lantern', 'Rain Shell', 'Day Pack', 'Hammock'],
    'Office': ['Desk Lamp', 'Notebook Set', 'Ergo Mouse', 'Monitor Stand', 'Pen Pack'],
    'Toys': ['Rubber Duck', 'Puzzle Cube', 'Kite', 'Building Blocks', 'Plush Duck'],
    'Garden': ['Watering Can', 'Seed Kit', 'Pruning Shears', 'Planter', 'Bird Feeder'],
}
STATUSES = ['delivered'] * 8 + ['shipped', 'returned', 'cancelled']


def customers(rng, n):
    out = []
    start = date(2023, 1, 1)
    for cid in range(1, n + 1):
        first, last = rng.choice(FIRST), rng.choice(LAST)
        city, country = rng.choice(CITIES)
        c = {
            'customer_id': cid,
            'name': f'{first} {last}',
            'email': f'{first.lower()}.{last.lower()}{cid}@example.com',
            'signup_date': (start + timedelta(days=rng.randrange(0, 700))).isoformat(),
            'loyalty_tier': rng.choice(['bronze', 'bronze', 'silver', 'gold', None]),
        }
        if rng.random() < 0.9:          # some customers never filled in an address
            c['address'] = {'city': city, 'country': country}
        out.append(c)
    return out


def products(rng):
    out, pid = [], 1
    for cat, names in CATEGORIES.items():
        for base in names:
            for variant in ('Classic', 'Pro'):
                price = round(rng.uniform(4, 60) * (1.8 if variant == 'Pro' else 1), 2)
                out.append({'product_id': pid, 'name': f'{base} {variant}', 'category': cat,
                            'price': price})
                pid += 1
    return out


def orders(rng, custs, prods, n):
    out = []
    start = datetime(2025, 1, 1)
    for oid in range(1, n + 1):
        c, p = rng.choice(custs), rng.choice(prods)
        ts = start + timedelta(minutes=rng.randrange(0, 60 * 24 * 690))
        # mixed date formats, like two different shop systems exporting into one file
        when = ts.strftime('%Y-%m-%d %H:%M:%S') if rng.random() < 0.85 else ts.strftime('%d/%m/%Y %H:%M')
        disc = rng.choice(['', '', '', '0.05', '0.10', '0.15', 'N/A'])
        out.append({'order_id': oid, 'customer_id': c['customer_id'], 'product_id': p['product_id'],
                    'quantity': rng.choice([1, 1, 1, 2, 2, 3, 5]), 'unit_price': p['price'],
                    'discount': disc, 'status': rng.choice(STATUSES), 'ordered_at': when})
    return out


GOOD = ['works great', 'arrived quickly', 'solid build', 'my kids love it', 'worth the price', 'looks lovely on the shelf']
BAD = ['broke after a week', 'smaller than expected', 'took ages to arrive', 'the colour is off', 'too expensive for what it is']
TAGS = ['gift', 'durable', 'value', 'design', 'shipping', 'size', 'quality']


def reviews(rng, ords, prods):
    """nested review documents: a list of tags, a struct of metadata, some keys missing on purpose"""
    names = {p['product_id']: p['name'] for p in prods}
    out = []
    for o in rng.sample(ords, 3000):
        rating = rng.choice([5, 5, 4, 4, 4, 3, 2, 1])
        words = rng.sample(GOOD if rating >= 4 else BAD, 2)
        r = {'review_id': len(out) + 1, 'order_id': o['order_id'], 'product_id': o['product_id'],
             'rating': rating, 'title': words[0].capitalize(),
             'body': f"Bought the {names[o['product_id']]}: {words[0]}, and {words[1]}.",
             'tags': rng.sample(TAGS, rng.randint(0, 3)),
             'meta': {'device': rng.choice(['web', 'ios', 'android']), 'helpful_votes': rng.randint(0, 40)}}
        if rng.random() < 0.2: r['meta']['photos'] = rng.randint(1, 4)     # only some reviews have photos
        if rng.random() < 0.1: del r['tags']                                # older app versions sent no tags
        out.append(r)
    return out


STORE_CITIES = [('Amsterdam', 'NL', 4.90, 52.37), ('Berlin', 'DE', 13.40, 52.52), ('Lisbon', 'PT', -9.14, 38.72),
                ('Madrid', 'ES', -3.70, 40.42), ('Paris', 'FR', 2.35, 48.86), ('Toronto', 'CA', -79.38, 43.65),
                ('Austin', 'US', -97.74, 30.27), ('Seattle', 'US', -122.33, 47.61), ('Bengaluru', 'IN', 77.59, 12.97),
                ('Tokyo', 'JP', 139.69, 35.69)]


def stores(rng):
    """pickup points: a few per city, scattered within a few kilometres of the centre"""
    out = []
    for city, country, lon, lat in STORE_CITIES:
        for k in range(rng.randint(2, 4)):
            out.append({'store_id': len(out) + 1, 'name': f'Shopduck {city} {k + 1}', 'city': city, 'country': country,
                        'lon': round(lon + rng.uniform(-0.06, 0.06), 5), 'lat': round(lat + rng.uniform(-0.04, 0.04), 5)})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--scale', type=int, default=1)
    ap.add_argument('--out', default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'raw'))
    a = ap.parse_args()
    rng = random.Random(SEED)
    os.makedirs(a.out, exist_ok=True)
    custs = customers(rng, 1000 * a.scale)
    prods = products(rng)
    ords = orders(rng, custs, prods, 20000 * a.scale)

    with open(os.path.join(a.out, 'customers.json'), 'w') as f:
        for c in custs: f.write(json.dumps(c) + '\n')
    with open(os.path.join(a.out, 'products.csv'), 'w', newline='') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['product_id', 'name', 'category', 'price'])
        for p in prods: w.writerow([p['product_id'], p['name'], p['category'], f"{p['price']:.2f} EUR"])
    with open(os.path.join(a.out, 'orders.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(ords[0]))
        w.writeheader(); w.writerows(ords)
    # reviews and stores use their own random stream, so the files above never change when these do
    rng2 = random.Random(SEED + 1)
    revs = reviews(rng2, ords, prods)
    with open(os.path.join(a.out, 'reviews.json'), 'w') as f:
        for r in revs: f.write(json.dumps(r) + '\n')
    sts = stores(rng2)
    with open(os.path.join(a.out, 'stores.geojson'), 'w') as f:
        json.dump({'type': 'FeatureCollection', 'features': [
            {'type': 'Feature', 'properties': {k: v for k, v in s.items() if k not in ('lon', 'lat')},
             'geometry': {'type': 'Point', 'coordinates': [s['lon'], s['lat']]}} for s in sts]}, f, indent=1)
    print(f'wrote {len(custs)} customers, {len(prods)} products, {len(ords)} orders, '
          f'{len(revs)} reviews, {len(sts)} stores to {a.out}')


if __name__ == '__main__':
    main()
