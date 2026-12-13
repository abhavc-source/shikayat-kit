// Run: node test.js
require('./logic.js');
const assert = require('assert');
const { commission, fee, deadline } = globalThis.CC;

assert.strictEqual(commission(45000).level, 'District');
assert.strictEqual(commission(5000000).level, 'District');
assert.strictEqual(commission(5000001).level, 'State');
assert.strictEqual(commission(20000001).level, 'National');
assert.strictEqual(fee(500000), 0);
assert.strictEqual(fee(500001), 200);
assert.strictEqual(fee(1500000), 400);
assert.strictEqual(fee(4000000), 1000);
assert.strictEqual(fee(9000000), 2000);
assert.strictEqual(fee(15000000), 2500);
assert.strictEqual(fee(30000000), 7500);
assert.strictEqual(deadline('2025-03-10').toISOString().slice(0, 10) <= '2027-03-10', true);
assert.strictEqual(deadline('2025-03-10').getFullYear(), 2027);
console.log('all checks pass');
