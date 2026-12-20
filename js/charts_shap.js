(function () {
  const BASE_LAYOUT = {
    paper_bgcolor: "rgba(0,0,0,0)",
    plot_bgcolor: "rgba(0,0,0,0)",
    font: { family: "Plus Jakarta Sans, sans-serif", color: "#0f172a", size: 12 },
    margin: { t: 30, r: 30, b: 48, l: 75 },
    hoverlabel: { bgcolor: "#ffffff", bordercolor: "#cbd5e1", font: { color: "#0f172a", size: 12 } }
  };

  const PLOT_CONFIG = { responsive: true, displaylogo: false, modeBarButtonsToRemove: ["lasso2d", "select2d"] };

  window.renderSHAPSection = function () {
    const shap = window.BAB4_DATA.shap;

    // 1. SHAP Global Feature Importance Bar Plot (Gambar 4.11)
    const imp = [...shap.globalImportance].reverse();
    Plotly.newPlot(
      "chart-shap-bar",
      [
        {
          y: imp.map((d) => d.feature),
          x: imp.map((d) => d.meanAbsShap),
          type: "bar",
          orientation: "h",
          marker: { color: ["#94a3b8", "#64748b", "#334155", "#e11d48"] },
          text: imp.map((d) => `+${d.meanAbsShap.toFixed(2)}`),
          textposition: "outside",
          customdata: imp.map((d) => d.label),
          hovertemplate: "<b>%{customdata}</b><br>mean(|SHAP value|): %{x:.2f}<extra></extra>"
        }
      ],
      {
        ...BASE_LAYOUT,
        xaxis: { title: "mean(|SHAP value|)", range: [0, 0.43], gridcolor: "rgba(15,23,42,0.06)" },
        yaxis: { title: "" }
      },
      PLOT_CONFIG
    );

    // 2. SHAP Beeswarm Plot (Gambar 4.12)
    const featuresOrder = ["LK", "GF", "MK", "PP"];
    const beeswarmX = [];
    const beeswarmY = [];
    const beeswarmColor = [];
    const beeswarmText = [];

    featuresOrder.forEach((feat, idx) => {
      const pts = shap.beeswarm[feat];
      pts.forEach((p, j) => {
        // Deterministic subtle vertical jitter for beeswarm density feel
        const jitter = (((j * 37) % 100) / 100 - 0.5) * 0.34;
        beeswarmX.push(p.shapVal);
        beeswarmY.push(idx + jitter);
        beeswarmColor.push(p.featVal);
        beeswarmText.push(`Fitur: ${feat} | Nilai: ${p.featVal.toFixed(2)} | SHAP: ${p.shapVal >= 0 ? "+" : ""}${p.shapVal.toFixed(3)}`);
      });
    });

    Plotly.newPlot(
      "chart-shap-beeswarm",
      [
        {
          x: beeswarmX,
          y: beeswarmY,
          text: beeswarmText,
          mode: "markers",
          type: "scatter",
          marker: {
            size: 6.5,
            color: beeswarmColor,
            colorscale: [
              [0, "#2563eb"],
              [0.5, "#8b5cf6"],
              [1, "#e11d48"]
            ],
            colorbar: {
              title: "Nilai Fitur",
              tickvals: [1, 5],
              ticktext: ["Rendah", "Tinggi"],
              thickness: 12,
              len: 0.75
            },
            opacity: 0.85
          },
          hovertemplate: "%{text}<extra></extra>"
        }
      ],
      {
        ...BASE_LAYOUT,
        shapes: [
          {
            type: "line",
            x0: 0,
            x1: 0,
            y0: -0.5,
            y1: 3.5,
            line: { color: "#64748b", width: 1.5, dash: "dot" }
          }
        ],
        xaxis: { title: "SHAP value (dampak terhadap prediksi SK)", zeroline: false, gridcolor: "rgba(15,23,42,0.06)" },
        yaxis: {
          tickvals: [0, 1, 2, 3],
          ticktext: featuresOrder,
          range: [-0.55, 3.55]
        }
      },
      PLOT_CONFIG
    );

    // 3. SHAP Waterfall Plot (Gambar 4.13 + Interactive Selector)
    const wfSelect = document.getElementById("waterfall-select");
    wfSelect.innerHTML = shap.waterfallSamples
      .map((s, idx) => `<option value="${idx}">${s.label}</option>`)
      .join("");

    function drawWaterfall(sampleIdx) {
      const sample = shap.waterfallSamples[sampleIdx];
      const featsDesc = [...sample.features].reverse(); // bottom-to-top display

      const labels = ["Base Value E[f(X)]", ...featsDesc.map((f) => `${f.value.toFixed(2)} = ${f.name}`), "Prediksi Akhir f(x)"];
      const measures = ["absolute", ...featsDesc.map(() => "relative"), "total"];
      const values = [sample.baseValue, ...featsDesc.map((f) => f.shap), 0];
      const texts = [
        sample.baseValue.toFixed(3),
        ...featsDesc.map((f) => (f.shap >= 0 ? `+${f.shap.toFixed(2)}` : f.shap.toFixed(2))),
        sample.prediction.toFixed(2)
      ];

      Plotly.newPlot(
        "chart-shap-waterfall",
        [
          {
            type: "waterfall",
            orientation: "v",
            measure: measures,
            x: labels,
            y: values,
            text: texts,
            textposition: "outside",
            connector: { line: { color: "rgba(15,23,42,0.2)", width: 1.2, dash: "dot" } },
            increasing: { marker: { color: "#e11d48" } },
            decreasing: { marker: { color: "#2563eb" } },
            totals: { marker: { color: "#0f172a" } },
            hovertemplate: "<b>%{x}</b><br>Kontribusi: %{text}<extra></extra>"
          }
        ],
        {
          ...BASE_LAYOUT,
          margin: { t: 40, r: 24, b: 64, l: 56 },
          yaxis: {
            title: "Skor Prediksi Stres Keuangan (SK)",
            range: [Math.min(2.2, sample.baseValue - 0.6), Math.max(4.1, sample.prediction + 0.5)],
            gridcolor: "rgba(15,23,42,0.06)"
          },
          annotations: [
            {
              x: 0.99,
              y: 1.06,
              xref: "paper",
              yref: "paper",
              showarrow: false,
              text: `E[f(X)] = ${sample.baseValue.toFixed(3)}  |  f(x) = ${sample.prediction.toFixed(2)}  |  Aktual SK = ${sample.actual.toFixed(2)}`,
              font: { family: "JetBrains Mono, monospace", size: 12, color: "#475569" }
            }
          ]
        },
        PLOT_CONFIG
      );
    }

    drawWaterfall(0);
    wfSelect.addEventListener("change", (e) => drawWaterfall(Number(e.target.value)));
  };
})();
