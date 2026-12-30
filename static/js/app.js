document.querySelectorAll('.nav-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById(btn.dataset.tab).classList.add('active');
    if (btn.dataset.tab === 'dataset') loadDatasetSample();
  });
});

let datasetLoaded = false;
async function loadDatasetSample() {
  if (datasetLoaded) return;
  try {
    const res = await fetch('/api/dataset-sample');
    const rows = await res.json();
    const tbody = document.getElementById('dataset-body');
    tbody.innerHTML = rows.map(r => `
      <tr>
        <td>${r.magnitude}</td>
        <td>${r.depth} km</td>
        <td>${r.sig}</td>
        <td>${r.mmi}</td>
        <td>${r.cdi}</td>
        <td>${r.alert}</td>
        <td>${r.Year}-${String(r.Month).padStart(2,'0')}</td>
        <td><span class="tag ${r.tsunami === 1 ? 'tag-tsunami' : 'tag-safe'}">${r.tsunami === 1 ? 'Tsunami' : 'Aman'}</span></td>
      </tr>
    `).join('');
    datasetLoaded = true;
  } catch (e) { console.error(e); }
}

document.getElementById('predict-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const payload = {
    magnitude: parseFloat(document.getElementById('f_magnitude').value),
    depth: parseFloat(document.getElementById('f_depth').value),
    sig: parseFloat(document.getElementById('f_sig').value),
    mmi: parseFloat(document.getElementById('f_mmi').value),
    cdi: parseFloat(document.getElementById('f_cdi').value),
    nst: parseFloat(document.getElementById('f_nst').value),
    dmin: parseFloat(document.getElementById('f_dmin').value),
    gap: parseFloat(document.getElementById('f_gap').value),
    latitude: parseFloat(document.getElementById('f_latitude').value),
    longitude: parseFloat(document.getElementById('f_longitude').value),
    alert: document.getElementById('f_alert').value,
    Year: 2026,
    Month: 12
  };
  const box = document.getElementById('result-box');
  box.style.display = 'block';
  box.className = 'result-box';
  box.innerHTML = '<strong>Menganalisis parameter seismik...</strong>';

  try {
    const res = await fetch('/api/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    const data = await res.json();
    if (data.error) throw new Error(data.error);
    box.className = `result-box ${data.badge}`;
    box.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
        <div>
          <span style="font-size:12px; font-weight:700; text-transform:uppercase;">${data.risk_level}</span>
          <h3 style="font-size:22px; margin:4px 0;">${data.label}</h3>
        </div>
        <div style="font-size:28px; font-weight:800;">${data.probability}%</div>
      </div>
      <p style="margin-top:10px; font-size:13.5px; line-height:1.5;">${data.advice}</p>
    `;
  } catch (err) {
    box.className = 'result-box danger';
    box.innerHTML = `Error: ${err.message}`;
  }
});
