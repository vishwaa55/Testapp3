(function () {
  const productSelect = document.getElementById("productSelect");
  const quantityInput = document.getElementById("quantityInput");
  const subtotalInput = document.getElementById("subtotalInput");
  const couponInput = document.getElementById("couponInput");
  const taxRateInput = document.getElementById("taxRateInput");
  const shippingInput = document.getElementById("shippingInput");
  const calculateBtn = document.getElementById("calculateBtn");

  if (!calculateBtn) return;

  function syncProductSubtotal() {
    const unitPrice = parseFloat(productSelect.value);
    const qty = parseInt(quantityInput.value || "1", 10);
    if (!Number.isNaN(unitPrice) && unitPrice > 0) {
      subtotalInput.value = (unitPrice * Math.max(1, qty)).toFixed(2);
    }
  }

  async function recalculate() {
    const payload = {
      subtotal: parseFloat(subtotalInput.value || "0"),
      coupon_code: couponInput.value || "",
      tax_rate: parseFloat(taxRateInput.value || "0"),
      shipping: parseFloat(shippingInput.value || "0"),
    };

    const res = await fetch("/api/checkout/calculate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    if (!res.ok) return;
    const data = await res.json();

    document.getElementById("outSubtotal").textContent = `$${data.subtotal.toFixed(2)}`;
    document.getElementById("outDiscountPct").textContent = data.discount_percent;
    document.getElementById("outDiscountAmt").textContent = `-$${data.discount_amount.toFixed(2)}`;
    document.getElementById("outTaxable").textContent = `$${data.taxable_amount.toFixed(2)}`;
    document.getElementById("outTaxRate").textContent = data.tax_rate;
    document.getElementById("outTaxAmt").textContent = `$${data.tax_amount.toFixed(2)}`;
    document.getElementById("outShipping").textContent = `$${data.shipping.toFixed(2)}`;
    document.getElementById("outFinalTotal").textContent = `$${data.final_total.toFixed(2)}`;
  }

  productSelect.addEventListener("change", () => {
    syncProductSubtotal();
    recalculate();
  });
  quantityInput.addEventListener("change", () => {
    syncProductSubtotal();
    recalculate();
  });
  calculateBtn.addEventListener("click", recalculate);
  [subtotalInput, couponInput, taxRateInput, shippingInput].forEach((el) => {
    el.addEventListener("change", recalculate);
  });
})();
