// Shared UPI honour-system unlock for the paid tools.
// Page needs: #doc (with #rest inside), #pay, #upiBox, #utr, #unlock, #done; qrcode.js loaded first.
// shortcut: consumer-complaint.html still has its own copy of this logic; move it here if it changes.
(function () {
  const UPI_ID = 'abhav.c-1@oksbi';
  const UPI_NAME = 'Shikayat Kit';
  const $ = id => document.getElementById(id);
  const esc = s => String(s || '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

  let wired = false;
  function show(price, note) {
    if (!wired) { wire(); wired = true; }
    const link = `upi://pay?pa=${encodeURIComponent(UPI_ID)}&pn=${encodeURIComponent(UPI_NAME)}&am=${price}&cu=INR&tn=${encodeURIComponent(note)}`;
    const qr = qrcode(0, 'M'); qr.addData(link); qr.make();
    $('upiBox').innerHTML = `${qr.createImgTag(5, 8, 'UPI QR code for ₹' + price)}
      <p><a href="${link}">Pay ₹${price} with a UPI app</a> (on your phone) or scan the code. UPI ID: <b>${esc(UPI_ID)}</b></p>`;
    ['docWrap', 'pay'].forEach(id => $(id).classList.remove('hidden'));
    $('doc').classList.add('locked');
    $('done').classList.add('hidden');
  }

  function wire() {
    $('unlock').addEventListener('click', () => {
      const u = $('utr');
      if (!/^\d{12}$/.test(u.value.trim())) { u.setCustomValidity('Enter the 12-digit UTR'); u.reportValidity(); return; }
      u.setCustomValidity('');
      $('doc').classList.remove('locked');
      $('pay').classList.add('hidden');
      $('done').classList.remove('hidden');
      $('done').scrollIntoView({ behavior: 'smooth' });
    });
    $('utr').addEventListener('input', () => $('utr').setCustomValidity(''));
  }

  window.Paywall = { show, esc };
})();
