(function () {
  document.querySelectorAll(".restock-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const productId = btn.dataset.productId;
      const res = await fetch(`/api/inventory/${productId}/restock`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ quantity: 10 }),
      });
      if (res.ok) {
        window.location.reload();
      }
    });
  });
})();
