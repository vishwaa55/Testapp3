(function () {
  const container = document.getElementById("revenueChart");
  if (!container) return;

  const labels = JSON.parse(container.dataset.labels || "[]");
  const values = JSON.parse(container.dataset.values || "[]");
  if (!labels.length) {
    container.innerHTML = '<div class="empty-state">No revenue data for this window.</div>';
    return;
  }

  const maxVal = Math.max(...values, 1);
  const bars = labels.map((label, idx) => {
    const val = values[idx] || 0;
    const height = Math.max(10, Math.round((val / maxVal) * 140));
    return `
      <div style="flex:1; display:flex; flex-direction:column; align-items:center; gap:6px;">
        <div style="font-size:11px; color:#64748b;">$${Math.round(val)}</div>
        <div style="width:100%; max-width:26px; height:${height}px; background:#2563eb; border-radius:6px 6px 0 0;" title="${label}: $${val.toFixed(2)}"></div>
        <div style="font-size:10px; color:#64748b;">${label}</div>
      </div>
    `;
  }).join("");

  container.innerHTML = `<div style="display:flex; align-items:flex-end; gap:8px; height:200px; padding-top:16px;">${bars}</div>`;
})();
