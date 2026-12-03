(function () {
  const downloadBtn = document.getElementById("downloadExportBtn");
  const exportSelect = document.getElementById("exportSelect");
  const exportStatus = document.getElementById("exportStatus");

  if (downloadBtn) {
    downloadBtn.addEventListener("click", () => {
      const filename = exportSelect.value;
      if (!filename) return;
      window.location.href = `/api/exports/download?filename=${encodeURIComponent(filename)}`;
      exportStatus.innerHTML = `<div class="alert-box alert-info">Initiated download for <strong>${filename}</strong>.</div>`;
    });
  }

  const searchBtn = document.getElementById("productSearchBtn");
  const searchInput = document.getElementById("productSearchInput");
  const searchResults = document.getElementById("productSearchResults");

  if (searchBtn) {
    searchBtn.addEventListener("click", async () => {
      const q = searchInput.value || "";
      const res = await fetch(`/api/search/products?q=${encodeURIComponent(q)}`);
      const data = await res.json();
      if (!data.results || !data.results.length) {
        searchResults.innerHTML = `<div class="panel-subtitle">No matching products found.</div>`;
        return;
      }
      const rows = data.results.map(
        (p) => `<tr><td><strong>${p.sku}</strong></td><td>${p.name}</td><td>${p.category}</td><td>$${Number(p.price).toFixed(2)}</td></tr>`
      ).join("");
      searchResults.innerHTML = `
        <div class="table-wrap">
          <table>
            <thead><tr><th>SKU</th><th>Product</th><th>Category</th><th>Price</th></tr></thead>
            <tbody>${rows}</tbody>
          </table>
        </div>`;
    });
  }

  const formulaBtn = document.getElementById("previewFormulaBtn");
  const formulaInput = document.getElementById("formulaInput");
  const formulaSubtotal = document.getElementById("formulaSubtotalInput");
  const formulaResult = document.getElementById("formulaResult");

  if (formulaBtn) {
    formulaBtn.addEventListener("click", async () => {
      const res = await fetch("/api/tools/formula-preview", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          formula: formulaInput.value,
          subtotal: parseFloat(formulaSubtotal.value || "0"),
        }),
      });
      const data = await res.json();
      if (!res.ok) {
        formulaResult.innerHTML = `<div class="alert-box alert-danger">${data.detail || "Invalid formula"}</div>`;
        return;
      }
      formulaResult.innerHTML = `<div class="alert-box alert-success">Calculated Shipping Cost: <strong>$${Number(data.shipping_cost).toFixed(2)}</strong></div>`;
    });
  }

  const importBtn = document.getElementById("importWorkspaceBtn");
  const payloadInput = document.getElementById("workspacePayloadInput");
  const importResult = document.getElementById("workspaceImportResult");

  if (importBtn) {
    importBtn.addEventListener("click", async () => {
      const res = await fetch("/api/profiles/import", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ payload: payloadInput.value }),
      });
      const data = await res.json();
      if (!res.ok) {
        importResult.innerHTML = `<div class="alert-box alert-danger">${data.detail || "Import failed"}</div>`;
        return;
      }
      importResult.innerHTML = `
        <div class="alert-box alert-success">
          Imported layout: <strong>${data.dashboard_layout}</strong> · Theme: <strong>${data.theme}</strong> ·
          Widgets: <strong>${(data.visible_widgets || []).join(", ")}</strong>
        </div>`;
    });
  }
})();
