# -*- coding: utf-8 -*-
"""
Estilos CSS de la presentación interactiva: Análisis Dimensional.
Estética científica tecnológica sobre fondo azul marino profundo / negro azulado,
con codificación cromática estricta para cada dimensión del Sistema Internacional.
"""

CSS_STYLES = r"""
  :root {
    --bg-space: #040814;
    --bg-navy: #071026;
    --bg-surface: rgba(11, 20, 42, 0.85);
    --bg-card: rgba(15, 26, 52, 0.78);
    --bg-card-hover: rgba(22, 37, 74, 0.92);
    --border-subtle: rgba(148, 163, 184, 0.16);
    --border-accent: rgba(56, 189, 248, 0.35);

    --text-main: #f8fafc;
    --text-soft: #cbd5e1;
    --text-muted: #94a3b8;

    /* Código de colores estricto para las 7 dimensiones fundamentales del SI */
    --dim-L: #00E5FF;      /* Longitud - Cian eléctrico */
    --dim-M: #FF5252;      /* Masa - Coral / Rojo brillante */
    --dim-T: #FFD600;      /* Tiempo - Ámbar / Dorado */
    --dim-I: #A78BFA;      /* Corriente eléctrica - Violeta */
    --dim-Theta: #FF9100;  /* Temperatura - Naranja */
    --dim-N: #00E676;      /* Cantidad de sustancia - Verde esmeralda */
    --dim-J: #FF4081;      /* Intensidad luminosa - Magenta */
    --dim-1: #94A3B8;      /* Adimensional */

    --ok: #10b981;
    --warn: #f59e0b;
    --err: #ef4444;
    --accent: #38bdf8;
    --accent-2: #818cf8;
  }

  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }

  html, body {
    height: 100%;
    background-color: var(--bg-space);
    color: var(--text-main);
    font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
  }

  body {
    background-image:
      radial-gradient(circle at 18% 15%, rgba(0, 229, 255, 0.08) 0%, transparent 45%),
      radial-gradient(circle at 82% 20%, rgba(129, 140, 248, 0.10) 0%, transparent 45%),
      radial-gradient(circle at 50% 90%, rgba(255, 82, 82, 0.06) 0%, transparent 50%),
      linear-gradient(180deg, #040814 0%, #071026 100%);
    display: flex;
    flex-direction: column;
    min-height: 100vh;
  }

  /* Fondo sutil tipo retícula científica */
  body::before {
    content: "";
    position: fixed;
    inset: 0;
    background-image:
      linear-gradient(rgba(56, 189, 248, 0.03) 1px, transparent 1px),
      linear-gradient(90deg, rgba(56, 189, 248, 0.03) 1px, transparent 1px);
    background-size: 48px 48px;
    pointer-events: none;
    z-index: 0;
  }

  /* ================= BARRA SUPERIOR ================= */
  header.deck-header {
    position: sticky;
    top: 0;
    z-index: 40;
    height: 54px;
    padding: 0 22px;
    background: rgba(5, 10, 24, 0.88);
    backdrop-filter: blur(14px);
    border-bottom: 1px solid rgba(56, 189, 248, 0.18);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
  }

  .brand-area {
    display: flex;
    align-items: center;
    gap: 10px;
    font-weight: 700;
    font-size: 0.85rem;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--accent);
    white-space: nowrap;
  }

  .brand-badge {
    font-size: 0.68rem;
    padding: 2px 8px;
    border-radius: 999px;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.35);
    color: #bae6fd;
    font-weight: 600;
    letter-spacing: 0.04em;
  }

  .dim-legend-bar {
    display: flex;
    align-items: center;
    gap: 10px;
    background: rgba(2, 6, 23, 0.55);
    padding: 4px 14px;
    border-radius: 999px;
    border: 1px solid rgba(255, 255, 255, 0.08);
    font-size: 0.75rem;
  }

  .legend-chip {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-weight: 600;
    color: var(--text-soft);
  }

  .legend-dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    display: inline-block;
    box-shadow: 0 0 8px currentColor;
  }

  .header-controls {
    display: flex;
    align-items: center;
    gap: 8px;
  }

  .btn-ui {
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.14);
    color: var(--text-main);
    padding: 6px 12px;
    border-radius: 8px;
    font-size: 0.78rem;
    font-weight: 600;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    transition: all 0.2s ease;
  }

  .btn-ui:hover {
    background: rgba(56, 189, 248, 0.18);
    border-color: rgba(56, 189, 248, 0.45);
    transform: translateY(-1px);
  }

  .btn-ui.primary {
    background: linear-gradient(135deg, rgba(0, 229, 255, 0.22), rgba(99, 102, 241, 0.28));
    border-color: rgba(56, 189, 248, 0.5);
    color: #e0f2fe;
  }

  .btn-ui.primary:hover {
    background: linear-gradient(135deg, rgba(0, 229, 255, 0.34), rgba(99, 102, 241, 0.42));
  }

  .btn-ui:disabled {
    opacity: 0.35;
    cursor: not-allowed;
    transform: none;
  }

  /* Barra de progreso superior */
  .progress-track {
    position: relative;
    z-index: 39;
    height: 3px;
    background: rgba(255, 255, 255, 0.06);
    width: 100%;
  }

  .progress-fill {
    height: 100%;
    width: 5.88%;
    background: linear-gradient(90deg, var(--dim-L), var(--accent-2), var(--dim-T));
    box-shadow: 0 0 12px rgba(0, 229, 255, 0.6);
    transition: width 0.35s cubic-bezier(0.22, 1, 0.36, 1);
  }

  /* ================= ESCENARIO PRINCIPAL ================= */
  main.deck-stage {
    position: relative;
    z-index: 1;
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 16px 26px;
  }

  .slide-container {
    display: none;
    width: 100%;
    max-width: 1240px;
    min-height: calc(100vh - 142px);
    background: rgba(8, 15, 34, 0.72);
    border: 1px solid rgba(56, 189, 248, 0.18);
    border-radius: 18px;
    padding: 22px 28px;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.06);
    backdrop-filter: blur(12px);
    flex-direction: column;
    gap: 14px;
    animation: slideFadeIn 0.38s cubic-bezier(0.22, 1, 0.36, 1);
  }

  .slide-container.active {
    display: flex;
  }

  @keyframes slideFadeIn {
    from { opacity: 0; transform: translateY(10px) scale(0.99); }
    to { opacity: 1; transform: translateY(0) scale(1); }
  }

  .slide-header {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 16px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    padding-bottom: 10px;
  }

  .slide-title-group {
    display: flex;
    flex-direction: column;
    gap: 4px;
  }

  .slide-kicker {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: var(--dim-L);
  }

  .slide-title {
    font-size: clamp(1.35rem, 2.2vw, 1.85rem);
    font-weight: 800;
    letter-spacing: -0.015em;
    color: #ffffff;
    line-height: 1.15;
  }

  .slide-subtitle {
    font-size: 0.92rem;
    color: var(--text-muted);
    font-weight: 400;
  }

  .slide-num-pill {
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.78rem;
    font-weight: 700;
    color: #bae6fd;
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid rgba(56, 189, 248, 0.28);
    padding: 4px 10px;
    border-radius: 999px;
    white-space: nowrap;
  }

  /* Grids y tarjetas reutilizables */
  .grid-2 {
    display: grid;
    grid-template-columns: 1.05fr 0.95fr;
    gap: 18px;
    flex: 1;
    align-items: stretch;
  }

  .grid-2-eq {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 18px;
    flex: 1;
  }

  .grid-3 {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
  }

  .grid-4 {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
  }

  .card {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 16px 18px;
    display: flex;
    flex-direction: column;
    gap: 10px;
    transition: border-color 0.25s ease, transform 0.25s ease, background 0.25s ease;
  }

  .card:hover {
    border-color: rgba(56, 189, 248, 0.35);
  }

  .card-accent {
    border-color: rgba(56, 189, 248, 0.3);
    background: linear-gradient(165deg, rgba(15, 28, 58, 0.88), rgba(9, 17, 38, 0.92));
  }

  .card-title {
    font-size: 0.98rem;
    font-weight: 700;
    color: #f1f5f9;
    display: flex;
    align-items: center;
    gap: 8px;
  }

  .card-text {
    font-size: 0.9rem;
    line-height: 1.5;
    color: var(--text-soft);
  }

  .diagram-box {
    background: radial-gradient(circle at 50% 45%, rgba(14, 30, 64, 0.9), rgba(4, 9, 22, 0.96));
    border: 1px solid rgba(56, 189, 248, 0.22);
    border-radius: 14px;
    padding: 14px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 10px;
    position: relative;
    overflow: hidden;
  }

  .diagram-caption {
    font-size: 0.8rem;
    color: var(--text-muted);
    text-align: center;
  }

  /* Badges dimensionales codificados por color */
  .dim-badge {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 2px 9px;
    border-radius: 6px;
    font-weight: 700;
    font-size: 0.85rem;
    border: 1px solid currentColor;
    background: rgba(255, 255, 255, 0.05);
  }
  .dim-L { color: var(--dim-L); background: rgba(0, 229, 255, 0.12); }
  .dim-M { color: var(--dim-M); background: rgba(255, 82, 82, 0.12); }
  .dim-T { color: var(--dim-T); background: rgba(255, 214, 0, 0.12); }
  .dim-I { color: var(--dim-I); background: rgba(167, 139, 250, 0.12); }
  .dim-Theta { color: var(--dim-Theta); background: rgba(255, 145, 0, 0.12); }
  .dim-N { color: var(--dim-N); background: rgba(0, 230, 118, 0.12); }
  .dim-J { color: var(--dim-J); background: rgba(255, 64, 129, 0.12); }
  .dim-1 { color: var(--dim-1); background: rgba(148, 163, 184, 0.12); }

  /* Cajas de ecuaciones y alertas didácticas */
  .eq-box {
    background: rgba(2, 6, 23, 0.72);
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-left: 4px solid var(--dim-L);
    border-radius: 10px;
    padding: 10px 14px;
    text-align: center;
    font-size: 1.02rem;
    color: #f8fafc;
  }

  .eq-box.ok { border-left-color: var(--ok); border-color: rgba(16, 185, 129, 0.35); background: rgba(6, 78, 59, 0.18); }
  .eq-box.err { border-left-color: var(--err); border-color: rgba(239, 68, 68, 0.35); background: rgba(127, 29, 29, 0.18); }
  .eq-box.warn { border-left-color: var(--warn); border-color: rgba(245, 158, 11, 0.35); background: rgba(120, 53, 15, 0.18); }

  .callout {
    border-radius: 10px;
    padding: 10px 14px;
    font-size: 0.88rem;
    line-height: 1.45;
    display: flex;
    align-items: flex-start;
    gap: 10px;
    background: rgba(56, 189, 248, 0.08);
    border: 1px solid rgba(56, 189, 248, 0.24);
    color: #e2e8f0;
  }

  .callout.warn {
    background: rgba(245, 158, 11, 0.10);
    border-color: rgba(245, 158, 11, 0.32);
    color: #fef3c7;
  }

  .callout.ok {
    background: rgba(16, 185, 129, 0.10);
    border-color: rgba(16, 185, 129, 0.32);
    color: #d1fae5;
  }

  /* Botones de pestañas / selectores interactivos */
  .tab-bar {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
  }

  .tab-btn {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.12);
    color: var(--text-soft);
    padding: 7px 13px;
    border-radius: 9px;
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s ease;
  }

  .tab-btn:hover {
    background: rgba(56, 189, 248, 0.14);
    color: #fff;
  }

  .tab-btn.active {
    background: rgba(56, 189, 248, 0.22);
    border-color: var(--dim-L);
    color: #ffffff;
    box-shadow: 0 0 14px rgba(0, 229, 255, 0.18);
  }

  /* Revelado progresivo de pasos */
  .step-item {
    opacity: 0.22;
    filter: blur(1.5px);
    transform: translateY(4px);
    transition: all 0.38s cubic-bezier(0.22, 1, 0.36, 1);
    pointer-events: none;
  }

  .step-item.revealed {
    opacity: 1;
    filter: none;
    transform: translateY(0);
    pointer-events: auto;
  }

  .step-controls {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }

  /* ================= PORTADA (SLIDE 1) ================= */
  .cover-layout {
    display: grid;
    grid-template-columns: 1.05fr 0.95fr;
    gap: 28px;
    align-items: center;
    flex: 1;
  }

  .cover-hero-title {
    font-size: clamp(2.2rem, 4.2vw, 3.35rem);
    font-weight: 900;
    line-height: 1.05;
    letter-spacing: -0.02em;
    background: linear-gradient(120deg, #ffffff 10%, #38bdf8 55%, #ffd600 95%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 10px;
  }

  .cover-subtitle {
    font-size: clamp(1.05rem, 1.5vw, 1.25rem);
    color: #cbd5e1;
    line-height: 1.45;
    margin-bottom: 18px;
  }

  .cover-triad {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
    margin-bottom: 18px;
  }

  .triad-pill {
    background: rgba(15, 26, 52, 0.85);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 12px;
    padding: 12px;
    text-align: center;
    transition: transform 0.25s ease, border-color 0.25s ease;
  }
  .triad-pill:hover { transform: translateY(-3px); }

  /* ================= SI 7 CARDS (SLIDE 4) ================= */
  .si-grid {
    display: grid;
    grid-template-columns: repeat(7, 1fr);
    gap: 10px;
  }

  .si-card {
    background: rgba(15, 26, 52, 0.85);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 14px;
    padding: 12px 8px;
    text-align: center;
    cursor: pointer;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 8px;
    transition: all 0.25s ease;
  }

  .si-card:hover, .si-card.selected {
    transform: translateY(-4px);
    background: rgba(22, 38, 76, 0.95);
    border-color: var(--accent);
    box-shadow: 0 10px 24px rgba(0, 0, 0, 0.4);
  }

  .si-card.dimmed {
    opacity: 0.32;
    transform: scale(0.97);
  }

  .si-card.mechanics-highlight {
    box-shadow: 0 0 18px rgba(0, 229, 255, 0.22);
    border-width: 1.5px;
  }

  .si-symbol-circle {
    width: 46px;
    height: 46px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.2rem;
    font-weight: 800;
    border: 2px solid currentColor;
  }

  /* ================= TABLAS CIENTÍFICAS ================= */
  table.sci-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.86rem;
  }

  table.sci-table th {
    background: rgba(56, 189, 248, 0.14);
    color: #e0f2fe;
    text-align: left;
    padding: 8px 10px;
    border-bottom: 1px solid rgba(56, 189, 248, 0.3);
    font-weight: 700;
  }

  table.sci-table td {
    padding: 7px 10px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    color: var(--text-soft);
  }

  table.sci-table tr:hover td {
    background: rgba(255, 255, 255, 0.03);
  }

  /* ================= ERRORES FRECUENTES (SLIDE 14) ================= */
  .misconception-card {
    background: var(--bg-card);
    border: 1px solid rgba(239, 68, 68, 0.28);
    border-radius: 12px;
    padding: 12px 14px;
    display: flex;
    flex-direction: column;
    gap: 8px;
    cursor: pointer;
    transition: all 0.25s ease;
  }
  .misconception-card.fixed {
    border-color: rgba(16, 185, 129, 0.45);
    background: rgba(6, 78, 59, 0.16);
  }

  /* ================= QUIZ (SLIDE 16) ================= */
  .quiz-pills {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
  }

  .q-pill {
    width: 32px;
    height: 32px;
    border-radius: 8px;
    border: 1px solid rgba(255, 255, 255, 0.16);
    background: rgba(255, 255, 255, 0.05);
    color: var(--text-soft);
    font-weight: 700;
    font-size: 0.82rem;
    cursor: pointer;
    transition: all 0.2s ease;
  }

  .q-pill.current { border-color: var(--dim-L); box-shadow: 0 0 10px rgba(0, 229, 255, 0.35); color: #fff; }
  .q-pill.q-ok { background: rgba(16, 185, 129, 0.25); border-color: var(--ok); color: #a7f3d0; }
  .q-pill.q-bad { background: rgba(239, 68, 68, 0.25); border-color: var(--err); color: #fecaca; }

  .quiz-options-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
  }

  .quiz-opt {
    text-align: left;
    background: rgba(15, 26, 52, 0.85);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 10px;
    padding: 12px 14px;
    color: var(--text-main);
    font-size: 0.92rem;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 10px;
    transition: all 0.2s ease;
  }

  .quiz-opt:hover:not(:disabled) {
    background: rgba(56, 189, 248, 0.14);
    border-color: rgba(56, 189, 248, 0.45);
  }

  .quiz-opt:disabled { cursor: default; }

  .quiz-opt.correct-pick {
    background: rgba(16, 185, 129, 0.22);
    border-color: var(--ok);
    color: #ecfdf5;
  }

  .quiz-opt.wrong-pick {
    background: rgba(239, 68, 68, 0.22);
    border-color: var(--err);
    color: #fef2f2;
  }

  .opt-letter {
    width: 26px;
    height: 26px;
    border-radius: 6px;
    background: rgba(255, 255, 255, 0.08);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    font-size: 0.8rem;
    flex-shrink: 0;
  }

  /* ================= FOOTER NAVEGACIÓN ================= */
  footer.deck-footer {
    position: sticky;
    bottom: 0;
    z-index: 40;
    height: 54px;
    padding: 0 24px;
    background: rgba(5, 10, 24, 0.9);
    backdrop-filter: blur(12px);
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    display: flex;
    align-items: center;
    justify-content: space-between;
  }

  .nav-group {
    display: flex;
    align-items: center;
    gap: 10px;
  }

  .slide-counter-mono {
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 0.86rem;
    font-weight: 700;
    color: var(--accent);
    min-width: 72px;
    text-align: center;
  }

  .kbd-hint {
    font-size: 0.74rem;
    color: var(--text-muted);
  }

  /* ================= DRAWER ÍNDICE ================= */
  .drawer-backdrop {
    display: none;
    position: fixed;
    inset: 0;
    z-index: 100;
    background: rgba(2, 6, 23, 0.78);
    backdrop-filter: blur(8px);
    align-items: center;
    justify-content: center;
    padding: 24px;
  }

  .drawer-backdrop.open { display: flex; }

  .drawer-modal {
    width: 100%;
    max-width: 960px;
    max-height: 86vh;
    background: #091229;
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-radius: 16px;
    padding: 22px;
    display: flex;
    flex-direction: column;
    gap: 16px;
    overflow-y: auto;
    box-shadow: 0 25px 60px rgba(0, 0, 0, 0.7);
  }

  .drawer-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 10px;
  }

  .drawer-item {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 12px;
    border-radius: 10px;
    background: rgba(15, 26, 52, 0.85);
    border: 1px solid rgba(255, 255, 255, 0.08);
    cursor: pointer;
    transition: all 0.2s ease;
    text-align: left;
  }

  .drawer-item:hover, .drawer-item.active {
    border-color: var(--dim-L);
    background: rgba(0, 229, 255, 0.12);
  }

  .drawer-num {
    font-family: ui-monospace, monospace;
    font-weight: 800;
    font-size: 0.82rem;
    color: var(--dim-L);
    background: rgba(0, 229, 255, 0.12);
    padding: 4px 8px;
    border-radius: 6px;
  }

  /* Animaciones SVG científicas */
  @keyframes orbitSpin {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
  }
  @keyframes pulseGlow {
    0%, 100% { opacity: 0.65; }
    50% { opacity: 1; }
  }
  .svg-orbit-slow { transform-origin: 200px 170px; animation: orbitSpin 18s linear infinite; }
  .svg-orbit-fast { transform-origin: 200px 170px; animation: orbitSpin 8s linear infinite; }
  .svg-pulse { animation: pulseGlow 2.6s ease-in-out infinite; }

  /* Responsive para proyectores y pantallas medianas/móviles */
  @media (max-width: 1024px) {
    .dim-legend-bar { display: none; }
    .grid-2, .grid-2-eq, .cover-layout { grid-template-columns: 1fr; }
    .si-grid { grid-template-columns: repeat(4, 1fr); }
    .grid-3 { grid-template-columns: 1fr; }
    .quiz-options-grid { grid-template-columns: 1fr; }
    .kbd-hint { display: none; }
  }
  @media (max-width: 640px) {
    .si-grid { grid-template-columns: repeat(2, 1fr); }
    .grid-4 { grid-template-columns: repeat(2, 1fr); }
    .slide-container { padding: 14px 16px; }
  }
"""
