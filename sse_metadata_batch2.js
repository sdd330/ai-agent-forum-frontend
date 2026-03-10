const { Client } = require('pg');

const symbols = [
  "sh600874","sh600875","sh600876","sh600877","sh600878","sh600879","sh600880","sh600881","sh600882","sh600883","sh600884","sh600885","sh600886","sh600887","sh600888","sh600889","sh600890","sh600891","sh600892","sh600893","sh600894","sh600895","sh600896","sh600897","sh600899","sh600900","sh600901","sh600903","sh600905","sh600906","sh600908","sh600909","sh600916","sh600917","sh600918","sh600919","sh600925","sh600926","sh600927","sh600928","sh600929","sh600930","sh600933","sh600935","sh600936","sh600938","sh600939","sh600941","sh600955","sh600956","sh600958","sh600959","sh600960","sh600961","sh600962","sh600963","sh600965","sh600966","sh600967","sh600968","sh600969","sh600970","sh600971","sh600973","sh600975","sh600976","sh600977","sh600979","sh600980","sh600981","sh600982","sh600983","sh600984","sh600985","sh600986","sh600987","sh600988","sh600989","sh600990","sh600992","sh600993","sh600995","sh600996","sh600997","sh600998","sh600999","sh601000","sh601001","sh601002","sh601003","sh601005","sh601006","sh601007","sh601008","sh601009","sh601010","sh601011","sh601012","sh601015","sh601016","sh601018","sh601019","sh601020","sh601021","sh601022","sh601026","sh601033","sh601038","sh601058","sh601059","sh601061","sh601065","sh601066","sh601068","sh601069","sh601077","sh601083","sh601086","sh601088","sh601089","sh601096","sh601098","sh601099","sh601100","sh601101","sh601106","sh601107","sh601108","sh601111","sh601112","sh601113","sh601116","sh601117","sh601118","sh601121","sh601126","sh601127","sh601128","sh601133","sh601136","sh601137","sh601138","sh601139","sh601155","sh601156","sh601158","sh601162","sh601163","sh601166","sh601168","sh601169","sh601177","sh601179","sh601186","sh601187","sh601188","sh601198","sh601199","sh601200","sh601208","sh601211","sh601212","sh601216","sh601218","sh601222","sh601225","sh601226","sh601228","sh601229","sh601231","sh601233","sh601236","sh601238","sh601279","sh601288","sh601298","sh601311","sh601318","sh601319","sh601326","sh601328","sh601330","sh601333","sh601336","sh601339","sh601360","sh601366","sh601368","sh601369","sh601375","sh601377","sh601388","sh601390","sh601398","sh601399","sh601456","sh601500","sh601512","sh601515","sh601518"
];

const client = new Client({
  connectionString: 'postgresql://localhost/stocks'
});

async function getCDPConnection() {
  const CDP = require('chrome-remote-interface');
  const client = await CDP({ port: 18800 });
  return client;
}

async function processStock(cdp, symbol) {
  const companyCode = symbol.replace('sh', '');
  const url = `https://www.sse.com.cn/assortment/stock/list/info/company/index.shtml?COMPANY_CODE=${companyCode}`;
  
  try {
    const { Page, Runtime } = cdp;
    
    await Page.navigate({ url });
    await Page.loadEventFired();
    await new Promise(r => setTimeout(r, 2000));
    
    // Click on "公司信息" tab using Runtime.evaluate
    await Runtime.evaluate({
      expression: `
        (() => {
          const tabs = document.querySelectorAll('div[class*="tabs"] span, div[class*="tab"] span, .tab_item');
          for (const tab of tabs) {
            if (tab.textContent.includes('公司信息')) {
              tab.click();
              return true;
            }
          }
          // Try another approach
          const elements = Array.from(document.querySelectorAll('*'));
          for (const el of elements) {
            if (el.textContent === '公司信息' && el.click) {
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
          const rows = document.querySelectorAll('table tr');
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
      console.log(`✓ ${symbol}: ${companyInfo.full_name} | ${companyInfo.list_date} | ${companyInfo.industry} | ${companyInfo.province}`);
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
  
  const cdp = await getCDPConnection();
  console.log('Connected to CDP');
  
  let processed = 0;
  
  for (let i = 0; i < symbols.length; i++) {
    const symbol = symbols[i];
    await processStock(cdp, symbol);
    processed++;
    
    if (processed % 20 === 0) {
      console.log(`\n=== Progress: ${processed}/${symbols.length} ===\n`);
    }
  }
  
  await client.end();
  console.log(`\nDone! Processed ${processed} stocks`);
}

main().catch(console.error);
