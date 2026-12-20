(function () {
  const BASE_LAYOUT = {
    paper_bgcolor: "rgba(0,0,0,0)",
    plot_bgcolor: "rgba(0,0,0,0)",
    font: { family: "Plus Jakarta Sans, sans-serif", color: "#0f172a", size: 12 },
    margin: { t: 28, r: 20, b: 48, l: 50 },
    hoverlabel: { bgcolor: "#ffffff", bordercolor: "#cbd5e1", font: { color: "#0f172a", size: 12 } }
  };

  const PLOT_CONFIG = { responsive: true, displaylogo: false, modeBarButtonsToRemove: ["lasso2d", "select2d"] };

  window.renderEDASection = function () {
    const data = window.BAB4_DATA;
    const stats = data.descriptiveStats;

    // 1. Descriptive Table
    const tbody = document.querySelector("#table-desc-stats tbody");
    tbody.innerHTML = stats
      .map(
        (s) => `
      <tr>
        <td><strong>${s.label}</strong></td>
        <td class="num">${s.count}</td>
        <td class="num">${s.mean.toFixed(4)}</td>
        <td class="num">${s.std.toFixed(4)}</td>
        <td class="num">${s.min.toFixed(2)}</td>
        <td class="num">${s.q25.toFixed(2)}</td>
        <td class="num">${s.q50.toFixed(2)}</td>
        <td class="num">${s.q75.toFixed(2)}</td>
        <td class="num">${s.max.toFixed(2)}</td>
      </tr>`
      )
      .join("");

    // 2. Descriptive Mean + Std Bar Chart
    Plotly.newPlot(
      "chart-desc-bar",
      [
        {
          x: stats.map((s) => s.var),
          y: stats.map((s) => s.mean),
          error_y: { type: "data", array: stats.map((s) => s.std), visible: true, color: "#64748b", thickness: 1.5 },
          type: "bar",
          marker: {
            color: ["#2563eb", "#0284c7", "#e11d48", "#059669", "#475569"],
            opacity: 0.88
          },
          text: stats.map((s) => s.mean.toFixed(3)),
          textposition: "outside",
          hovertemplate: "<b>%{x}</b><br>Mean: %{y:.4f}<br>Std: %{error_y.array:.4f}<extra></extra>"
        }
      ],
      {
        ...BASE_LAYOUT,
        yaxis: { title: "Skor Rata-Rata Likert (1–5)", range: [0, 5.4], gridcolor: "rgba(15,23,42,0.06)" },
        xaxis: { title: "Variabel Konstruk" }
      },
      PLOT_CONFIG
    );

    // 3. SES Demographics Chart
    function drawSES(key) {
      const items = data.demographics[key];
      Plotly.newPlot(
        "chart-ses",
        [
          {
            labels: items.map((d) => d.label),
            values: items.map((d) => d.count),
            type: "pie",
            hole: 0.52,
            marker: { colors: ["#1d4ed8", "#0ea5e9", "#059669", "#64748b"] },
            textinfo: "label+percent",
            hovertemplate: "<b>%{label}</b><br>Jumlah: %{value} responden (%{percent})<extra></extra>"
          }
        ],
        {
          ...BASE_LAYOUT,
          margin: { t: 16, r: 16, b: 16, l: 16 },
          showlegend: true,
          legend: { orientation: "h", y: -0.1 }
        },
        PLOT_CONFIG
      );
    }
    const sesSelect = document.getElementById("ses-select");
    drawSES(sesSelect.value);
    sesSelect.addEventListener("change", (e) => drawSES(e.target.value));

    // 4. Histogram
    const varColors = { LK: "#2563eb", GF: "#d97706", PP: "#059669", MK: "#dc2626", SK: "#7c3aed" };
    function drawHist(varName) {
      const vals = data.respondents.map((r) => r[varName]);
      Plotly.newPlot(
        "chart-histogram",
        [
          {
            x: vals,
            type: "histogram",
            xbins: { start: 0.75, end: 5.25, size: 0.45 },
            marker: { color: varColors[varName], opacity: 0.85, line: { color: "#ffffff", width: 1.2 } },
            hovertemplate: "Rentang Skor: %{x}<br>Frekuensi: %{y} responden<extra></extra>"
          }
        ],
        {
          ...BASE_LAYOUT,
          xaxis: { title: `Skor Likert ${varName}`, range: [0.8, 5.2] },
          yaxis: { title: "Frekuensi (Responden)", gridcolor: "rgba(15,23,42,0.06)" }
        },
        PLOT_CONFIG
      );
    }
    const histSelect = document.getElementById("hist-var-select");
    drawHist(histSelect.value);
    histSelect.addEventListener("change", (e) => drawHist(e.target.value));

    // 5. Boxplot 5 Variables
    const boxTraces = ["LK", "GF", "PP", "MK", "SK"].map((v) => ({
      y: data.respondents.map((r) => r[v]),
      name: v,
      type: "box",
      boxpoints: "outliers",
      marker: { color: varColors[v] }
    }));
    Plotly.newPlot(
      "chart-boxplot",
      boxTraces,
      {
        ...BASE_LAYOUT,
        showlegend: false,
        yaxis: { title: "Skor Likert (1–5)", range: [0.8, 5.2], gridcolor: "rgba(15,23,42,0.06)" },
        xaxis: { title: "Variabel Penelitian" }
      },
      PLOT_CONFIG
    );

    // 6. Correlation Matrix Heatmap
    const corr = data.correlation;
    const zVals = corr.matrix;
    const annotations = [];
    for (let i = 0; i < corr.labels.length; i++) {
      for (let j = 0; j < corr.labels.length; j++) {
        const val = zVals[i][j];
        annotations.push({
          x: corr.labels[j],
          y: corr.labels[i],
          text: val.toFixed(3),
          showarrow: false,
          font: {
            family: "JetBrains Mono, monospace",
            size: 12,
            color: Math.abs(val) > 0.65 ? "#ffffff" : "#0f172a"
          }
        });
      }
    }
    Plotly.newPlot(
      "chart-corr-heatmap",
      [
        {
          z: zVals,
          x: corr.labels,
          y: corr.labels,
          type: "heatmap",
          colorscale: "RdBu",
          reversescale: true,
          zmin: -1,
          zmax: 1,
          hovertemplate: "%{y} vs %{x}<br>Pearson r = %{z:.3f}<extra></extra>"
        }
      ],
      {
        ...BASE_LAYOUT,
        annotations,
        yaxis: { autorange: "reversed" },
        margin: { t: 24, r: 24, b: 48, l: 50 }
      },
      PLOT_CONFIG
    );

    // 7. Scatter Plot + Regression Line vs SK
    function drawScatter(pred) {
      const xs = data.respondents.map((r) => r[pred]);
      const ys = data.respondents.map((r) => r.SK);
      const ids = data.respondents.map((r) => r.id);

      // Simple linear regression y = mx + b
      const n = xs.length;
      const mx = xs.reduce((a, b) => a + b, 0) / n;
      const my = ys.reduce((a, b) => a + b, 0) / n;
      let num = 0, den = 0;
      for (let i = 0; i < n; i++) {
        num += (xs[i] - mx) * (ys[i] - my);
        den += (xs[i] - mx) ** 2;
      }
      const slope = num / den;
      const intercept = my - slope * mx;
      const minX = Math.min(...xs);
      const maxX = Math.max(...xs);

      Plotly.newPlot(
        "chart-scatter",
        [
          {
            x: xs,
            y: ys,
            text: ids.map((id) => `Responden #${id}`),
            mode: "markers",
            type: "scatter",
            name: "Observasi",
            marker: { color: varColors[pred], size: 8, opacity: 0.72, line: { color: "#ffffff", width: 0.8 } },
            hovertemplate: "<b>%{text}</b><br>" + pred + ": %{x:.2f}<br>SK: %{y:.2f}<extra></extra>"
          },
          {
            x: [minX, maxX],
            y: [slope * minX + intercept, slope * maxX + intercept],
            mode: "lines",
            type: "scatter",
            name: "Tren Linear",
            line: { color: "#0f172a", width: 2.2, dash: "solid" },
            hoverinfo: "skip"
          }
        ],
        {
          ...BASE_LAYOUT,
          showlegend: true,
          legend: { orientation: "h", y: 1.1 },
          xaxis: { title: `Skor ${pred}`, range: [0.8, 5.2], gridcolor: "rgba(15,23,42,0.06)" },
          yaxis: { title: "Stres Keuangan (SK)", range: [0.8, 5.2], gridcolor: "rgba(15,23,42,0.06)" }
        },
        PLOT_CONFIG
      );
    }
    const scatterSelect = document.getElementById("scatter-var-select");
    drawScatter(scatterSelect.value);
    scatterSelect.addEventListener("change", (e) => drawScatter(e.target.value));
  };
})();
