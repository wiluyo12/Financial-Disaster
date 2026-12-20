(function () {
  const BASE_LAYOUT = {
    paper_bgcolor: "rgba(0,0,0,0)",
    plot_bgcolor: "rgba(0,0,0,0)",
    font: { family: "Plus Jakarta Sans, sans-serif", color: "#0f172a", size: 12 },
    margin: { t: 32, r: 24, b: 48, l: 54 },
    hoverlabel: { bgcolor: "#ffffff", bordercolor: "#cbd5e1", font: { color: "#0f172a", size: 12 } }
  };

  const PLOT_CONFIG = { responsive: true, displaylogo: false, modeBarButtonsToRemove: ["lasso2d", "select2d"] };

  window.renderModelingSection = function () {
    const mod = window.BAB4_DATA.modeling;

    // 1. Baseline CV vs Optuna TPE (MAE_CV)
    Plotly.newPlot(
      "chart-cv-optuna",
      [
        {
          x: mod.optunaCV.map((d) => d.model),
          y: mod.optunaCV.map((d) => d.baselineMAE),
          name: "Baseline (5-Fold CV MAE)",
          type: "bar",
          marker: { color: "#94a3b8" },
          text: mod.optunaCV.map((d) => d.baselineMAE.toFixed(4)),
          textposition: "outside",
          hovertemplate: "<b>%{x}</b><br>Baseline MAE_CV: %{y:.4f}<extra></extra>"
        },
        {
          x: mod.optunaCV.map((d) => d.model),
          y: mod.optunaCV.map((d) => d.optunaMAE),
          name: "Optuna TPE (Best MAE_CV)",
          type: "bar",
          marker: { color: "#1d4ed8" },
          text: mod.optunaCV.map((d) => d.optunaMAE.toFixed(4)),
          textposition: "outside",
          hovertemplate: "<b>%{x}</b><br>Optuna MAE_CV: %{y:.4f}<extra></extra>"
        }
      ],
      {
        ...BASE_LAYOUT,
        barmode: "group",
        yaxis: { title: "MAE Cross-Validation (Lebih Rendah Lebih Baik)", range: [0, 0.72], gridcolor: "rgba(15,23,42,0.06)" },
        legend: { orientation: "h", y: 1.12 }
      },
      PLOT_CONFIG
    );

    // 2. Final Test Evaluation (MAE, RMSE, R2)
    Plotly.newPlot(
      "chart-test-eval",
      [
        {
          x: mod.testEval.map((d) => d.model),
          y: mod.testEval.map((d) => d.MAE_Test),
          name: "MAE_Test",
          type: "bar",
          marker: { color: "#1d4ed8" },
          text: mod.testEval.map((d) => d.MAE_Test.toFixed(4)),
          textposition: "outside"
        },
        {
          x: mod.testEval.map((d) => d.model),
          y: mod.testEval.map((d) => d.RMSE_Test),
          name: "RMSE_Test",
          type: "bar",
          marker: { color: "#0ea5e9" },
          text: mod.testEval.map((d) => d.RMSE_Test.toFixed(4)),
          textposition: "outside"
        },
        {
          x: mod.testEval.map((d) => d.model),
          y: mod.testEval.map((d) => d.R2_Test),
          name: "R²_Test",
          type: "bar",
          marker: { color: "#059669" },
          text: mod.testEval.map((d) => d.R2_Test.toFixed(4)),
          textposition: "outside"
        }
      ],
      {
        ...BASE_LAYOUT,
        barmode: "group",
        yaxis: { title: "Nilai Metrik Evaluasi", range: [0, 0.92], gridcolor: "rgba(15,23,42,0.06)" },
        legend: { orientation: "h", y: 1.12 }
      },
      PLOT_CONFIG
    );

    // 3. Actual vs Predicted Line Chart (25 Test Samples)
    const avp = mod.actualVsPredicted;
    Plotly.newPlot(
      "chart-actual-pred",
      [
        {
          x: avp.indices,
          y: avp.actual,
          name: "Aktual (Stres Keuangan)",
          mode: "lines+markers",
          line: { color: "#0f172a", width: 2.6 },
          marker: { size: 6, color: "#0f172a" },
          hovertemplate: "Indeks Uji %{x}<br>Aktual SK: %{y:.2f}<extra></extra>"
        },
        {
          x: avp.indices,
          y: avp.xgboost,
          name: "XGBoost (Optimized) — Terbaik",
          mode: "lines+markers",
          line: { color: "#1d4ed8", width: 2.2, dash: "dash" },
          marker: { size: 6, symbol: "diamond" },
          hovertemplate: "Indeks Uji %{x}<br>XGBoost: %{y:.2f}<extra></extra>"
        },
        {
          x: avp.indices,
          y: avp.catboost,
          name: "CatBoost (Optimized)",
          mode: "lines+markers",
          line: { color: "#0284c7", width: 1.8, dash: "dot" },
          marker: { size: 5 },
          hovertemplate: "Indeks Uji %{x}<br>CatBoost: %{y:.2f}<extra></extra>"
        },
        {
          x: avp.indices,
          y: avp.lightgbm,
          name: "LightGBM (Optimized)",
          mode: "lines+markers",
          line: { color: "#059669", width: 1.8, dash: "dashdot" },
          marker: { size: 5 },
          hovertemplate: "Indeks Uji %{x}<br>LightGBM: %{y:.2f}<extra></extra>"
        }
      ],
      {
        ...BASE_LAYOUT,
        xaxis: { title: "Indeks Data Uji (25 Responden)", dtick: 2, gridcolor: "rgba(15,23,42,0.05)" },
        yaxis: { title: "Skor Stres Keuangan (SK)", range: [0.9, 4.9], gridcolor: "rgba(15,23,42,0.06)" },
        legend: { orientation: "h", y: 1.1 }
      },
      PLOT_CONFIG
    );

    // 4. Test Evaluation Table
    const tbody = document.querySelector("#table-test-eval tbody");
    tbody.innerHTML = mod.testEval
      .map((row) => {
        const isBest = row.model.includes("XGBoost");
        return `
        <tr class="${isBest ? "highlight-row" : ""}">
          <td>${row.model}</td>
          <td class="num">${row.MAE_Test.toFixed(4)}</td>
          <td class="num">${row.RMSE_Test.toFixed(4)}</td>
          <td class="num">${row.R2_Test.toFixed(4)}</td>
          <td>${isBest ? "Model Terbaik (Dipilih untuk XAI SHAP)" : "Pembanding"}</td>
        </tr>`;
      })
      .join("");
  };
})();
