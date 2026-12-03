(function () {
  const modal = document.getElementById("orderModal");
  const modalTitle = document.getElementById("modalOrderTitle");
  const modalBody = document.getElementById("modalOrderBody");
  const closeBtn = document.getElementById("closeOrderModal");

  if (!modal) return;

  document.querySelectorAll(".view-order-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const id = btn.dataset.orderId;
      const res = await fetch(`/api/orders/${id}`);
      if (!res.ok) return;
      const order = await res.json();
      modalTitle.textContent = `Order ${order.order_number}`;
      modalBody.innerHTML = `
        <div class="breakdown-row"><span>Customer</span><strong>${order.customer_name}</strong></div>
        <div class="breakdown-row"><span>Email</span><strong>${order.customer_email}</strong></div>
        <div class="breakdown-row"><span>Order Date</span><strong>${order.order_date}</strong></div>
        <div class="breakdown-row"><span>Items</span><strong>${order.items_count}</strong></div>
        <div class="breakdown-row"><span>Payment Status</span><strong>${order.payment_status}</strong></div>
        <div class="breakdown-row"><span>Fulfilment Status</span><strong>${order.fulfilment_status}</strong></div>
        <div class="breakdown-row total"><span>Total Amount</span><span>$${Number(order.total_amount).toFixed(2)}</span></div>
      `;
      modal.classList.add("open");
    });
  });

  if (closeBtn) {
    closeBtn.addEventListener("click", () => modal.classList.remove("open"));
  }
  modal.addEventListener("click", (e) => {
    if (e.target === modal) modal.classList.remove("open");
  });
})();
