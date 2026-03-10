import psycopg2
import re
import time
import yfinance as yf

conn = psycopg2.connect('postgresql://localhost/stocks')
cur = conn.cursor()

cur.execute('SELECT symbol FROM hk_stocks')
all_hk = [row[0] for row in cur.fetchall()]

cur.execute('SELECT symbol FROM hk_daily_kline GROUP BY symbol')
existing = set([row[0] for row in cur.fetchall()])

def to_yahoo(s):
    m = re.match(r'hk(\d+)', s)
    if m:
        num = int(m.group(1))
        return '{:04d}.HK'.format(num)

test_codes = []
for s in all_hk:
    yh = to_yahoo(s)
    if yh and yh not in existing:
        test_codes.append(yh)

print('To fetch: {}'.format(len(test_codes)))

valid = []
for i, code in enumerate(test_codes):
    try:
        t = yf.Ticker(code)
        h = t.history(period='5d')
        if not h.empty:
            valid.append(code)
    except:
        pass
    if (i+1) % 200 == 0:
        print('{}/{}, found: {}'.format(i+1, len(test_codes), len(valid)))
    time.sleep(0.1)

print('Total valid: {}'.format(len(valid)))

# Save
cur.execute('CREATE TABLE IF NOT EXISTS hk_stocks_yahoo3 (symbol VARCHAR(10) PRIMARY KEY)')
for c in valid:
    cur.execute('INSERT INTO hk_stocks_yahoo3 (symbol) VALUES (%s) ON CONFLICT DO NOTHING', (c,))
conn.commit()
print('Saved to hk_stocks_yahoo3')
