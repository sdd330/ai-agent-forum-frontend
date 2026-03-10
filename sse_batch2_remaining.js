const CDP = require('chrome-remote-interface');
const { Client } = require('pg');

const client = new Client({
  connectionString: 'postgresql://localhost/stocks'
});

// Starting from sh601077 (where we left off)
const symbols = [
  "sh601077","sh601083","sh601086","sh601088","sh601089","sh601096","sh601098","sh601099","sh601100","sh601101","sh601106","sh601107","sh601108","sh601111","sh601112","sh601113","sh601116","sh601117","sh601118","sh601121","sh601126","sh601127","sh601128","sh601133","sh601136","sh601137","sh601138","sh601139","sh601155","sh601156","sh601158","sh601162","sh601163","sh601166","sh601168","sh601169","sh601177","sh601179","sh601186","sh601187","sh601188","sh601198","sh601199","sh601200","sh601208","sh601211","sh601212","sh601216","sh601218","sh601222","sh601225","sh601226","sh601228","sh601229","sh601231","sh601233","sh601236","sh601238","sh601279","sh601288","sh601298","sh601311","sh601318","sh601319","sh601326","sh601328","sh601330","sh601333","sh601336","sh601339","sh601360","sh601366","sh601368","sh601369","sh601375","sh601377","sh601388","sh601390","sh601398","sh601399","sh601456","sh601500","sh601512","sh601515","sh601518","sh601519","sh601528","sh601555","sh601566","sh601568","sh601569","sh601588","sh601598","sh601600","sh601601","sh601608","sh601611","sh601618","sh601619","sh601628","sh601633","sh601636","sh601668","sh601669","sh601678","sh601688","sh601689","sh601698","sh601699","sh601718","sh601728","sh601766","sh601788","sh601798","sh601800","sh601801","sh601808","sh601811","sh601816","sh601818","sh601828","sh601838","sh601866","sh601872","sh601877","sh601878","sh601881","sh601882","sh601883","sh601888","sh601898","sh601899","sh601901","sh601908","sh601916","sh601918","sh601919","sh601928","sh601929","sh601933","sh601939","sh601949","sh601952","sh601958","sh601965","sh601966","sh601968","sh601969","sh601975","sh601977","sh601985","sh601988","sh601989","sh601991","sh601992","sh601996","sh601997","sh601998"
];

async function processStock(client, Page, Runtime, symbol) {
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
      await client.query(
        `UPDATE stocks SET 
          full_name = $1, 
          list_date = $2, 
          industry = $3, 
          province = $4 
        WHERE symbol = $5`,
        [companyInfo.full_name, companyInfo.list_date, companyInfo.industry, companyInfo.province, symbol]
      );
      console.log(`✓ ${symbol}: ${companyInfo.full_name} | ${companyInfo.list_date} | ${companyInfo.industry.substring(0, 30)}...`);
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
  
  const cdp = await CDP({ port: 18800 });
  const { Page, Runtime } = cdp;
  
  await Promise.all([Page.enable(), Runtime.enable()]);
  console.log('Connected to CDP');
  
  let processed = 0;
  
  for (const symbol of symbols) {
    await processStock(client, Page, Runtime, symbol);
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
