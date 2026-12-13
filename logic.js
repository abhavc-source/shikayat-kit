// Rules under the Consumer Protection Act 2019 and the Consumer Protection
// (Consumer Commission Procedure) Rules 2020 / jurisdiction rules 2021.
// Checked against secondary sources on 13 Dec 2026; re-check yearly.
(function (root) {
  const LAKH = 100000, CRORE = 10000000;

  function commission(paid) {
    if (paid <= 50 * LAKH) return { level: 'District', section: '34', name: 'District Consumer Disputes Redressal Commission' };
    if (paid <= 2 * CRORE) return { level: 'State', section: '47', name: 'State Consumer Disputes Redressal Commission' };
    return { level: 'National', section: '58', name: 'National Consumer Disputes Redressal Commission' };
  }

  // Fee depends on the value paid for the goods or services.
  function fee(paid) {
    const slabs = [[5 * LAKH, 0], [10 * LAKH, 200], [20 * LAKH, 400], [50 * LAKH, 1000], [1 * CRORE, 2000], [2 * CRORE, 2500]];
    for (const [max, f] of slabs) if (paid <= max) return f;
    return 7500;
  }

  // Section 69: two years from the date the cause of action arose.
  function deadline(causeDate) {
    const d = new Date(causeDate + 'T00:00:00');
    d.setFullYear(d.getFullYear() + 2);
    return d;
  }

  function inr(n) { return '₹' + Number(n || 0).toLocaleString('en-IN'); }

  root.CC = { commission, fee, deadline, inr };
})(typeof window !== 'undefined' ? window : globalThis);
