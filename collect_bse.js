// Script to collect all BSE stock codes from pagination
// Run in browser console

async function collectAllStocks() {
    let allStocks = [];
    
    for (let page = 1; page <= 15; page++) {
        console.log('Page ' + page + '...');
        
        // Get table data
        const rows = document.querySelectorAll('table tbody tr');
        for (let row of rows) {
            const code = row.cells[0].textContent.trim();
            const name = row.cells[1].textContent.trim();
            if (code && name) {
                allStocks.push({code, name});
            }
        }
        
        // Click next page if not last
        if (page < 15) {
            // Find the next page link
            const paginationLinks = document.querySelectorAll('.pagination a');
            for (let link of paginationLinks) {
                if (link.textContent == String(page + 1)) {
                    link.click();
                    await new Promise(r => setTimeout(r, 1500));
                    break;
                }
            }
        }
    }
    
    console.log('Total: ' + allStocks.length);
    console.log(JSON.stringify(allStocks));
    return allStocks;
}

collectAllStocks();
