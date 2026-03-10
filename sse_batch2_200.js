const CDP = require('chrome-remote-interface');
const { Client } = require('pg');

const client = new Client({
  connectionString: 'postgresql://localhost/stocks'
});

// Get remaining symbols from database
async function getSymbols() {
  const result = await client.query(
    `SELECT symbol FROM stocks 
     WHERE symbol LIKE 'sh%' AND full_name IS NULL 
     ORDER BY symbol LIMIT 200 OFFSET 200`
  );
  return result.rows.map(r => r.symbol);
}

async function processStock(Page, Runtime, symbol) {
  const companyCode = symbol.replace('sh', '');
  const url = `https://www.sse.com.cn/assortment/stock/list/info/company/index.shtml?COMPANY_CODE=${companyCode}`;
  
  try {
    await Page.navigate({ url });
    await new Promise(r => setTimeout(r, 3000));
    
    // Click on "公司信息" tab
    await Runtime.evaluate({
      expression: `
        (() => {
          const elements = document.querySelectorAll('span, div, a');
          for (const el of elements) {
            if (el.textContent && el.textContent.includes('公司信息') && el.click) {
              el.click();
              return true;
            }
          }
          return false;
        })()
      `
    });
    await new Promise(r => setTimeout(r, 2000));
    
    // Extract data
    const result = await Runtime.evaluate({
      expression: `
        (() => {
          const result = { full_name: '', list_date: '', industry: '', province: '' };
          const tables = document.querySelectorAll('table');
          for (const table of tables) {
            const rows = table.querySelectorAll('tr');
            for (const row of rows) {
              const cells = row.querySelectorAll('td');
              if (cells.length >= 2) {
                const label = cells[0].textContent.trim();
                const value = cells[1].textContent.trim();
                
                if (label.includes('公司全称')) {
                  result.full_name = value.split('/')[0].trim();
                } else if (label.includes('上市日')) {
                  result.list_date = value.split('/')[0].trim();
                } else if (label.includes('行业分类')) {
                  result.industry = value.split('/')[0].trim();
                } else if (label.includes('所属省')) {
                  result.province = value.split('/')[0].trim();
                }
              }
            }
          }
          return result;
        })()
      `,
      returnByValue: true
    });
    
    const companyInfo = result.result.value;
    
    if (companyInfo.full_name) {
      // Handle invalid date values
      const listDate = companyInfo.list_date === '-' ? null : companyInfo.list_date;
      
      await client.query(
        `UPDATE stocks SET 
          full_name = $1, 
          list_date = $2, 
          industry = $3, 
          province = $4 
        WHERE symbol = $5`,
        [companyInfo.full_name, listDate, companyInfo.industry, companyInfo.province, symbol]
      );
      console.log(`✓ ${symbol}: ${companyInfo.full_name} | ${listDate || 'N/A'} | ${(companyInfo.industry || '').substring(0, 30)}...`);
      return true;
    } else {
      console.log(`✗ ${symbol}: No data found`);
      return false;
    }
  } catch (err) {
    console.log(`✗ ${symbol}: Error - ${err.message}`);
    return false;
  }
}

async function main() {
  await client.connect();
  console.log('Connected to database');
  
  const symbols = await getSymbols();
  console.log(`Found ${symbols.length} symbols to process`);
  
  if (symbols.length === 0) {
    console.log('No symbols to process');
    await client.end();
    return;
  }
  
  const cdp = await CDP({ port: 18800 });
  const { Page, Runtime } = cdp;
  
  await Promise.all([Page.enable(), Runtime.enable()]);
  console.log('Connected to CDP');
  
  let processed = 0;
  
  for (const symbol of symbols) {
    await processStock(Page, Runtime, symbol);
    processed++;
    
    if (processed % 20 === 0) {
      console.log(`\n=== Progress: ${processed}/${symbols.length} ===\n`);
    }
  }
  
  await client.end();
  cdp.close();
  console.log(`\nDone! Processed ${processed} stocks`);
}

main().catch(console.error);
