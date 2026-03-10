import yfinance as yf
import psycopg2
import time
import re

conn = psycopg2.connect('postgresql://localhost/stocks')
cur = conn.cursor()

# Get remaining from hk_stocks
cur.execute('SELECT symbol FROM hk_stocks')
all_hk = [row[0] for row in cur.fetchall()]

cur.execute('SELECT symbol FROM hk_daily_kline GROUP BY symbol')
in_db = set([row[0] for row in cur.fetchall()])

# Convert to Yahoo format
def to_yahoo(s):
    m = re.match(r'hk(\d+)', s)
    if m:
        num = int(m.group(1))
        return "{:04d}.HK".format(num)
    return None

test_codes = []
for s in all_hk:
    yh = to_yahoo(s)
    if yh and yh not in_db:
        test_codes.append(yh)

print('Testing {} codes...'.format(len(test_codes)))

# Test in batches
valid = []
batch_size = 50

for batch_start in range(0, min(300, len(test_codes)), batch_size):
    batch = test_codes[batch_start:batch_start+batch_size]
    
    for code in batch:
        try:
            ticker = yf.Ticker(code)
            hist = ticker.history(period='5d')
            if not hist.empty:
                valid.append(code)
        except:
            pass
    
    print('{}/{}, found: {}'.format(batch_start+batch_size, min(300, len(test_codes)), len(valid)))
    time.sleep(2)

print('\nFound {} valid'.format(len(valid)))
print('Samples: {}'.format(valid[:30]))

# Save valid to table
if valid:
    cur.execute('CREATE TABLE IF NOT EXISTS hk_stocks_yahoo2 (symbol VARCHAR(10) PRIMARY KEY)')
    for code in valid:
        cur.execute('INSERT INTO hk_stocks_yahoo2 (symbol) VALUES (%s) ON CONFLICT DO NOTHING', (code,))
    conn.commit()
    print('Saved {} to hk_stocks_yahoo2'.format(len(valid)))
