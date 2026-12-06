# -*- coding: utf-8 -*-
"""
Lógica JavaScript de interactividad, simulaciones físicas, animaciones SVG,
cuestionario evaluativo y renderizado dinámico de KaTeX.
"""

JS_SCRIPTS = r"""
<script>
  let currentSlide = 1;
  const totalSlides = 17;

  // Helper seguro para renderizar KaTeX en cualquier contenedor actualizado dinámicamente
  function renderMath(target) {
    if (!window.renderMathInElement) return;
    renderMathInElement(target || document.body, {
      delimiters: [
        { left: '$$', right: '$$', display: true },
        { left: '$', right: '$', display: false },
        { left: '\\(', right: '\\)', display: false },
        { left: '\\[', right: '\\]', display: true }
      ],
      throwOnError: false
    });
  }

  function updatePresentation() {
    for (let i = 1; i <= totalSlides; i++) {
      const slide = document.getElementById('slide-' + i);
      if (slide) slide.classList.toggle('active', i === currentSlide);
      const dItem = document.getElementById('drawer-item-' + i);
      if (dItem) dItem.classList.toggle('active', i === currentSlide);
    }

    const numStr = (currentSlide < 10 ? '0' : '') + currentSlide;
    document.getElementById('slideCounter').innerText = numStr + ' / ' + totalSlides;
    document.getElementById('progressBar').style.width = ((currentSlide / totalSlides) * 100) + '%';

    document.getElementById('btnPrev').disabled = (currentSlide === 1);
    document.getElementById('btnNext').disabled = (currentSlide === totalSlides);

    const activeSlide = document.getElementById('slide-' + currentSlide);
    if (activeSlide) renderMath(activeSlide);
  }

  function nextSlide() {
    if (currentSlide < totalSlides) { currentSlide++; updatePresentation(); }
  }
  function prevSlide() {
    if (currentSlide > 1) { currentSlide--; updatePresentation(); }
  }
  function goToSlide(n) {
    if (n >= 1 && n <= totalSlides) { currentSlide = n; updatePresentation(); }
  }

  function openDrawer() {
    document.getElementById('drawerBackdrop').classList.add('open');
  }
  function closeDrawer() {
    document.getElementById('drawerBackdrop').classList.remove('open');
  }

  function toggleFullScreen() {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen().then(() => {
        document.getElementById('fs-btn').innerText = '✕ Salir Pantalla';
      }).catch(() => {});
    } else if (document.exitFullscreen) {
      document.exitFullscreen().then(() => {
        document.getElementById('fs-btn').innerText = '⛶ Proyector';
      }).catch(() => {});
    }
  }

  // Navegación por teclado (computadoras y controles de presentación)
  document.addEventListener('keydown', (e) => {
    if (e.target && (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA')) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown') {
      e.preventDefault(); nextSlide();
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
      e.preventDefault(); prevSlide();
    } else if (e.key === 'Home') {
      e.preventDefault(); goToSlide(1);
    } else if (e.key === 'End') {
      e.preventDefault(); goToSlide(totalSlides);
    } else if (e.key === 'f' || e.key === 'F') {
      e.preventDefault(); toggleFullScreen();
    } else if (e.key === 'o' || e.key === 'O') {
      e.preventDefault(); openDrawer();
    } else if (e.key === 'Escape') {
      closeDrawer();
    }
  });

  // =========================================================================
  // DIAPOSITIVA 2: SIMULADOR DE COHERENCIA FÍSICA
  // =========================================================================
  const s2Scenarios = [
    {
      prompt: "Un automóvil viaja a rapidez constante \\(v\\) durante un tiempo \\(t\\). ¿Cuál fórmula calcula correctamente la distancia \\(d\\)?",
      okBtn: "Probar \\(d = v \\cdot t\\)",
      badBtn: "Probar \\(d = \\frac{v}{t}\\)",
      okVerdict: "<strong>Coherente:</strong> \\([v \\cdot t] = (LT^{-1})(T) = L \\implies\\) ¡Resultado en metros (distancia)!",
      badVerdict: "<strong>Incoherente:</strong> \\([v / t] = \\frac{LT^{-1}}{T} = LT^{-2} \\neq L \\implies\\) Eso es aceleración, ¡no distancia!",
      type: "car"
    },
    {
      prompt: "Un objeto cae desde el reposo bajo gravedad \\(g\\) durante un tiempo \\(t\\). ¿Cuál ecuación da la altura \\(h\\)?",
      okBtn: "Probar \\(h = \\frac{1}{2}gt^2\\)",
      badBtn: "Probar \\(h = \\frac{1}{2}gt\\)",
      okVerdict: "<strong>Coherente:</strong> \\([\\frac{1}{2}gt^2] = (1)(LT^{-2})(T^2) = L \\implies\\) ¡Dimensión de longitud!",
      badVerdict: "<strong>Incoherente:</strong> \\([\\frac{1}{2}gt] = (LT^{-2})(T) = LT^{-1} \\neq L \\implies\\) ¡Calculaste velocidad en vez de altura!",
      type: "drop"
    },
    {
      prompt: "Al medir una distancia total, intentamos sumar dos cantidades medidas. ¿Qué operación tiene sentido físico?",
      okBtn: "Probar \\(x = 12\\,\\text{m} + 5\\,\\text{m}\\)",
      badBtn: "Probar \\(x = 12\\,\\text{m} + 3\\,\\text{s}\\)",
      okVerdict: "<strong>Coherente:</strong> \\([12\\,\\text{m}] + [5\\,\\text{m}] = L + L = L \\implies 17\\,\\text{m}\\). Misma dimensión.",
      badVerdict: "<strong>Absurdo físico:</strong> \\(L + T\\) no existe. No puedes sumar metros con segundos.",
      type: "ruler"
    },
    {
      prompt: "Un atleta recorre una pista de longitud \\(d\\) en un tiempo \\(t\\). ¿Cómo calculamos su rapidez \\(v\\)?",
      okBtn: "Probar \\(v = \\frac{d}{t}\\)",
      badBtn: "Probar \\(v = d \\cdot t\\)",
      okVerdict: "<strong>Coherente:</strong> \\([d/t] = \\frac{L}{T} = LT^{-1} \\implies\\) Unidades \\(\\text{m/s}\\).",
      badVerdict: "<strong>Incoherente:</strong> \\([d \\cdot t] = L \\cdot T \\neq LT^{-1} \\implies\\) ¡Resultado en \\(\\text{m}\\cdot\\text{s}\\), sin sentido cinemático!",
      type: "speed"
    }
  ];

  let s2Current = 0;
  function selectS2Scenario(idx) {
    s2Current = idx;
    const btns = document.querySelectorAll('#s2-tabs .tab-btn');
    btns.forEach((b, i) => b.classList.toggle('active', i === idx));
    testS2Equation(true);
  }

  function testS2Equation(isOk) {
    const sc = s2Scenarios[s2Current];
    const info = document.getElementById('s2-info');
    if (!info) return;
    info.innerHTML = `
      <p class="card-text">${sc.prompt}</p>
      <div class="step-controls">
        <button class="btn-ui ${isOk ? 'primary' : ''}" onclick="testS2Equation(true)">${sc.okBtn}</button>
        <button class="btn-ui ${!isOk ? 'primary' : ''}" onclick="testS2Equation(false)">${sc.badBtn}</button>
      </div>
      <div class="eq-box ${isOk ? 'ok' : 'err'}">${isOk ? sc.okVerdict : sc.badVerdict}</div>
    `;
    renderMath(info);
    drawS2Svg(sc.type, isOk);
  }

  function drawS2Svg(type, isOk) {
    const svg = document.getElementById('s2-svg');
    if (!svg) return;
    const color = isOk ? '#10b981' : '#ef4444';
    const statusText = isOk ? 'COHERENTE: DIMENSIÓN CORRECTA' : 'ALERTA: ERROR DIMENSIONAL';
    let visual = '';

    if (type === 'car' || type === 'speed') {
      const targetX = isOk ? 280 : 120;
      visual = `
        <line x1="30" y1="200" x2="390" y2="200" stroke="#475569" stroke-width="4"/>
        <line x1="50" y1="215" x2="${isOk ? 340 : 160}" y2="215" stroke="${color}" stroke-width="2.5" stroke-dasharray="5 3"/>
        <text x="195" y="236" text-anchor="middle" fill="${color}" font-size="12" font-weight="700">
          ${isOk ? (type === 'car' ? 'd = v·t → [L] (metros)' : 'v = d/t → [LT⁻¹] (m/s)') : (type === 'car' ? 'd = v/t → [LT⁻²] (¡error!)' : 'v = d·t → [LT] (¡error!)')}
        </text>
        <g transform="translate(${targetX}, 162)">
          <rect x="0" y="10" width="70" height="24" rx="7" fill="${color}" opacity="0.88"/>
          <rect x="14" y="0" width="38" height="14" rx="5" fill="#e2e8f0" opacity="0.9"/>
          <circle cx="16" cy="36" r="7" fill="#0f172a" stroke="#fff" stroke-width="2"/>
          <circle cx="54" cy="36" r="7" fill="#0f172a" stroke="#fff" stroke-width="2"/>
        </g>
        ${!isOk ? '<text x="210" y="115" text-anchor="middle" fill="#ef4444" font-size="22" font-weight="900">⚠️ ¡Fórmula incompatible!</text>' : '<line x1="60" y1="176" x2="265" y2="176" stroke="#00E5FF" stroke-width="2.5"/><polygon points="273,176 263,171 263,181" fill="#00E5FF"/>'}
      `;
    } else if (type === 'drop') {
      visual = `
        <line x1="110" y1="55" x2="110" y2="240" stroke="#475569" stroke-width="3"/>
        <line x1="102" y1="60" x2="118" y2="60" stroke="#00E5FF" stroke-width="2"/>
        <line x1="102" y1="230" x2="118" y2="230" stroke="#00E5FF" stroke-width="2"/>
        <text x="72" y="150" text-anchor="middle" fill="#00E5FF" font-size="13" font-weight="800">h [L]</text>
        <circle cx="210" cy="${isOk ? 215 : 130}" r="16" fill="${color}" stroke="#fff" stroke-width="2"/>
        <line x1="210" y1="70" x2="210" y2="${isOk ? 190 : 108}" stroke="#FFD600" stroke-width="2.5" stroke-dasharray="4 3"/>
        <text x="295" y="145" text-anchor="middle" fill="${color}" font-size="13" font-weight="800">
          ${isOk ? '[½gt²] = L ✓' : '[½gt] = LT⁻¹ ✗'}
        </text>
        <line x1="160" y1="242" x2="260" y2="242" stroke="#64748b" stroke-width="4"/>
      `;
    } else {
      visual = `
        <rect x="55" y="120" width="140" height="36" rx="6" fill="rgba(0,229,255,0.18)" stroke="#00E5FF" stroke-width="2"/>
        <text x="125" y="143" text-anchor="middle" fill="#00E5FF" font-size="13" font-weight="800">12 m [L]</text>
        <text x="215" y="144" text-anchor="middle" fill="#fff" font-size="20" font-weight="900">+</text>
        <rect x="235" y="120" width="130" height="36" rx="6" fill="${isOk ? 'rgba(0,229,255,0.18)' : 'rgba(255,214,0,0.18)'}" stroke="${isOk ? '#00E5FF' : '#FFD600'}" stroke-width="2"/>
        <text x="300" y="143" text-anchor="middle" fill="${isOk ? '#00E5FF' : '#FFD600'}" font-size="13" font-weight="800">${isOk ? '5 m [L]' : '3 s [T]'}</text>
        <text x="210" y="205" text-anchor="middle" fill="${color}" font-size="15" font-weight="800">
          ${isOk ? '= 17 m [L]  ✓ Suma válida' : 'L + T → ✗ Dimensiones distintas'}
        </text>
      `;
    }

    svg.innerHTML = `
      <rect x="16" y="14" width="388" height="34" rx="8" fill="${isOk ? 'rgba(16,185,129,0.16)' : 'rgba(239,68,68,0.18)'}" stroke="${color}"/>
      <text x="210" y="36" text-anchor="middle" fill="${color}" font-size="12.5" font-weight="800">${statusText}</text>
      ${visual}
    `;
  }

  // =========================================================================
  // DIAPOSITIVA 3: ANATOMÍA DE UNA MEDICIÓN
  // =========================================================================
  const s3Parts = {
    mag: "<span>📌</span><div><strong>Magnitud física (\\(d\\)):</strong> Es la propiedad observable que medimos (distancia recorrida).</div>",
    val: "<span>🔢</span><div><strong>Valor numérico (\\(120\\)):</strong> Indica cuántas veces está contenida la unidad patrón en la medición.</div>",
    unit: "<span>📏</span><div><strong>Unidad SI (\\(\\text{m}\\)):</strong> Es el patrón de referencia adoptado (el metro). Sin ella, el número \\(120\\) es ambiguo.</div>",
    dim: "<span>🧬</span><div><strong>Dimensión (\\([d] = L\\)):</strong> Representa la naturaleza física de la magnitud, sin importar si se mide en metros, kilómetros o pies.</div>"
  };

  function inspectS3Part(key, btn) {
    const parent = btn.parentElement;
    parent.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const box = document.getElementById('s3-part-explain');
    box.innerHTML = s3Parts[key];
    renderMath(box);
  }

  // =========================================================================
  // DIAPOSITIVA 4: 7 MAGNITUDES FUNDAMENTALES DEL SI
  // =========================================================================
  const siDetails = [
    { title: "📏 Longitud — Dimensión \\(L\\) · Unidad SI: metro (\\(\\text{m}\\))", color: "var(--dim-L)", desc: "Mide la distancia entre dos puntos en el espacio. Ejemplos: altura de una persona (\\(1{,}75\\,\\text{m}\\)) o radio terrestre (\\(6{,}37\\times 10^6\\,\\text{m}\\))." },
    { title: "⚖️ Masa — Dimensión \\(M\\) · Unidad SI: kilogramo (\\(\\text{kg}\\))", color: "var(--dim-M)", desc: "Mide la cantidad de materia e inercia de un cuerpo. Ejemplo: un libro (\\(0{,}8\\,\\text{kg}\\)) o un automóvil (\\(1200\\,\\text{kg}\\)). No confundir con peso." },
    { title: "⏱️ Tiempo — Dimensión \\(T\\) · Unidad SI: segundo (\\(\\text{s}\\))", color: "var(--dim-T)", desc: "Mide la duración de un evento o intervalo entre sucesos. Ejemplo: latido cardíaco (\\(\\approx 0{,}8\\,\\text{s}\\)) o caída libre de un objeto." },
    { title: "⚡ Corriente eléctrica — Dimensión \\(I\\) · Unidad SI: amperio (\\(\\text{A}\\))", color: "var(--dim-I)", desc: "Mide el flujo de carga eléctrica por unidad de tiempo. Ejemplo: un cargador de teléfono opera cerca de \\(2\\,\\text{A}\\)." },
    { title: "🌡️ Temperatura termodinámica — Dimensión \\(\\Theta\\) · Unidad SI: kelvin (\\(\\text{K}\\))", color: "var(--dim-Theta)", desc: "Mide el nivel térmico absoluto asociado a la energía cinética promedio de las partículas. El punto de fusión del hielo es \\(273{,}15\\,\\text{K}\\)." },
    { title: "⚛️ Cantidad de sustancia — Dimensión \\(N\\) · Unidad SI: mol (\\(\\text{mol}\\))", color: "var(--dim-N)", desc: "Cuenta entidades elementales (átomos o moléculas). \\(1\\,\\text{mol}\\) contiene \\(6{,}022\\times 10^{23}\\) entidades." },
    { title: "💡 Intensidad luminosa — Dimensión \\(J\\) · Unidad SI: candela (\\(\\text{cd}\\))", color: "var(--dim-J)", desc: "Mide la potencia luminosa emitida por una fuente en una dirección dada, ponderada por la sensibilidad del ojo humano." }
  ];

  function selectSI(idx, el) {
    document.querySelectorAll('#s4-grid .si-card').forEach(c => c.classList.remove('selected'));
    el.classList.add('selected');
    const item = siDetails[idx];
    const box = document.getElementById('s4-detail');
    box.innerHTML = `<div class="card-title" style="color:${item.color};">${item.title}</div><p class="card-text">${item.desc}</p>`;
    renderMath(box);
  }

  function setS4Filter(mode) {
    document.getElementById('s4-btn-all').classList.toggle('active', mode === 'all');
    document.getElementById('s4-btn-mech').classList.toggle('active', mode === 'mech');
    document.querySelectorAll('#s4-grid .si-card').forEach(card => {
      const isMech = card.getAttribute('data-mech') === '1';
      card.classList.toggle('dimmed', mode === 'mech' && !isMech);
      card.classList.toggle('mechanics-highlight', mode === 'mech' && isMech);
    });
  }

  // =========================================================================
  // DIAPOSITIVA 5: MAGNITUDES DERIVADAS PASO A PASO
  // =========================================================================
  const derivedData = {
    v: {
      name: "Velocidad (\\(v\\))",
      formula: "\\(v = \\frac{d}{t}\\)",
      steps: [
        "1. Relación física: cociente entre distancia (\\(d\\)) y tiempo (\\(t\\)).",
        "2. Sustituimos dimensiones: \\([v] = \\frac{[d]}{[t]} = \\frac{\\color{#00E5FF}L}{\\color{#FFD600}T}\\)",
        "3. Resultado: \\(\\boxed{[v] = LT^{-1}}\\) &nbsp;(Unidad SI: \\(\\text{m/s}\\))"
      ],
      blocks: [
        { label: "d [L]", color: "#00E5FF" },
        { label: "÷", color: "#94a3b8" },
        { label: "t [T]", color: "#FFD600" }
      ],
      result: "[v] = L · T⁻¹"
    },
    a: {
      name: "Aceleración (\\(a\\))",
      formula: "\\(a = \\frac{\\Delta v}{t}\\)",
      steps: [
        "1. Relación física: cambio de velocidad (\\(\\Delta v\\)) por unidad de tiempo (\\(t\\)).",
        "2. Sustituimos \\([\\Delta v] = LT^{-1}\\): \\([a] = \\frac{LT^{-1}}{T}\\)",
        "3. Resultado: \\(\\boxed{[a] = LT^{-2}}\\) &nbsp;(Unidad SI: \\(\\text{m/s}^2\\))"
      ],
      blocks: [
        { label: "v [LT⁻¹]", color: "#00E5FF" },
        { label: "÷", color: "#94a3b8" },
        { label: "t [T]", color: "#FFD600" }
      ],
      result: "[a] = L · T⁻²"
    },
    F: {
      name: "Fuerza (\\(F\\))",
      formula: "\\(F = m \\cdot a\\)",
      steps: [
        "1. Segunda ley de Newton: producto de masa (\\(m\\)) por aceleración (\\(a\\)).",
        "2. Sustituimos: \\([F] = (\\color{#FF5252}M)(\\color{#00E5FF}L\\color{#FFD600}T^{-2})\\)",
        "3. Resultado: \\(\\boxed{[F] = MLT^{-2}}\\) &nbsp;(Unidad SI: \\(\\text{N} = \\text{kg}\\cdot\\text{m/s}^2\\))"
      ],
      blocks: [
        { label: "m [M]", color: "#FF5252" },
        { label: "×", color: "#94a3b8" },
        { label: "a [LT⁻²]", color: "#00E5FF" }
      ],
      result: "[F] = M · L · T⁻²"
    },
    W: {
      name: "Trabajo mecánico (\\(W\\))",
      formula: "\\(W = F \\cdot d\\)",
      steps: [
        "1. Relación física: fuerza aplicada (\\(F\\)) multiplicada por desplazamiento (\\(d\\)).",
        "2. Sustituimos: \\([W] = (MLT^{-2})(L)\\)",
        "3. Resultado: \\(\\boxed{[W] = ML^2T^{-2}}\\) &nbsp;(Unidad SI: \\(\\text{J} = \\text{N}\\cdot\\text{m}\\))"
      ],
      blocks: [
        { label: "F [MLT⁻²]", color: "#FF5252" },
        { label: "×", color: "#94a3b8" },
        { label: "d [L]", color: "#00E5FF" }
      ],
      result: "[W] = M · L² · T⁻²"
    },
    rho: {
      name: "Densidad (\\(\\rho\\))",
      formula: "\\(\\rho = \\frac{m}{V}\\)",
      steps: [
        "1. Relación física: masa (\\(m\\)) dividida entre volumen (\\(V = l^3\\)).",
        "2. Sustituimos: \\([\\rho] = \\frac{\\color{#FF5252}M}{\\color{#00E5FF}L^3}\\)",
        "3. Resultado: \\(\\boxed{[\\rho] = ML^{-3}}\\) &nbsp;(Unidad SI: \\(\\text{kg/m}^3\\))"
      ],
      blocks: [
        { label: "m [M]", color: "#FF5252" },
        { label: "÷", color: "#94a3b8" },
        { label: "V [L³]", color: "#00E5FF" }
      ],
      result: "[ρ] = M · L⁻³"
    }
  };

  let s5Key = 'v';
  let s5Step = 1;

  function selectS5Derived(key, btn) {
    s5Key = key;
    s5Step = 1;
    if (btn) {
      document.querySelectorAll('#s5-tabs .tab-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
    }
    renderS5();
  }

  function nextS5Step() {
    if (s5Step < 3) { s5Step++; renderS5(); }
  }
  function resetS5Steps() {
    s5Step = 1; renderS5();
  }

  function renderS5() {
    const d = derivedData[s5Key];
    const box = document.getElementById('s5-derivation');
    if (!box) return;
    box.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <strong style="font-size:1.02rem; color:#fff;">${d.name}</strong>
        <span class="dim-badge dim-L">${d.formula}</span>
      </div>
      ${d.steps.map((txt, i) => `
        <div class="eq-box ${i === 2 ? 'ok' : ''} step-item ${i < s5Step ? 'revealed' : ''}" style="text-align:left; font-size:0.88rem;">
          ${txt}
        </div>
      `).join('')}
    `;
    renderMath(box);

    const svg = document.getElementById('s5-svg');
    if (svg) {
      svg.innerHTML = `
        <text x="210" y="34" text-anchor="middle" fill="#94a3b8" font-size="12" font-weight="700">ENSAMBLAJE DIMENSIONAL</text>
        <rect x="34" y="64" width="128" height="58" rx="10" fill="rgba(15,26,52,0.9)" stroke="${d.blocks[0].color}" stroke-width="2"/>
        <text x="98" y="98" text-anchor="middle" fill="${d.blocks[0].color}" font-size="15" font-weight="800">${d.blocks[0].label}</text>

        <text x="210" y="100" text-anchor="middle" fill="#e2e8f0" font-size="24" font-weight="900">${d.blocks[1].label}</text>

        <rect x="258" y="64" width="128" height="58" rx="10" fill="rgba(15,26,52,0.9)" stroke="${d.blocks[2].color}" stroke-width="2"/>
        <text x="322" y="98" text-anchor="middle" fill="${d.blocks[2].color}" font-size="15" font-weight="800">${d.blocks[2].label}</text>

        <line x1="98" y1="122" x2="210" y2="176" stroke="rgba(56,189,248,0.5)" stroke-width="2" stroke-dasharray="4 3"/>
        <line x1="322" y1="122" x2="210" y2="176" stroke="rgba(56,189,248,0.5)" stroke-width="2" stroke-dasharray="4 3"/>

        <rect x="85" y="176" width="250" height="68" rx="12" fill="${s5Step === 3 ? 'rgba(16,185,129,0.16)' : 'rgba(15,26,52,0.7)'}" stroke="${s5Step === 3 ? '#10b981' : '#334155'}" stroke-width="2.2"/>
        <text x="210" y="216" text-anchor="middle" fill="${s5Step === 3 ? '#ecfdf5' : '#64748b'}" font-size="19" font-weight="900">
          ${s5Step === 3 ? d.result : 'Pulsa "Revelar siguiente paso"'}
        </text>
      `;
    }
  }

  // =========================================================================
  // DIAPOSITIVA 6: ECUACIÓN DIMENSIONAL (ANIMACIÓN EXPONENTES)
  // =========================================================================
  let s6Step = 1;
  function advanceS6() {
    if (s6Step < 3) { s6Step++; updateS6UI(); }
  }
  function resetS6() {
    s6Step = 1; updateS6UI();
  }
  function playS6Auto() {
    resetS6();
    setTimeout(() => { s6Step = 2; updateS6UI(); }, 500);
    setTimeout(() => { s6Step = 3; updateS6UI(); }, 1100);
  }
  function updateS6UI() {
    for (let i = 1; i <= 3; i++) {
      const el = document.getElementById('s6-step-' + i);
      if (el) el.classList.toggle('revealed', i <= s6Step);
    }
    const svg = document.getElementById('s6-svg');
    if (!svg) return;
    const a = s6Step >= 2 ? '1' : '?';
    const b = s6Step >= 2 ? '1' : '?';
    const c = s6Step >= 3 ? '-2' : '?';
    svg.innerHTML = `
      <text x="200" y="34" text-anchor="middle" fill="#cbd5e1" font-size="13" font-weight="700">MEDIDOR DE EXPONENTES: [F] = Mᵃ Lᵇ Tᶜ</text>

      <rect x="35" y="65" width="95" height="125" rx="12" fill="rgba(255,82,82,0.12)" stroke="#FF5252" stroke-width="2"/>
      <text x="82" y="102" text-anchor="middle" fill="#FF5252" font-size="26" font-weight="900">M</text>
      <text x="82" y="142" text-anchor="middle" fill="#fff" font-size="22" font-weight="800">a = ${a}</text>
      <text x="82" y="172" text-anchor="middle" fill="#94a3b8" font-size="11">Masa</text>

      <rect x="152" y="65" width="95" height="125" rx="12" fill="rgba(0,229,255,0.12)" stroke="#00E5FF" stroke-width="2"/>
      <text x="200" y="102" text-anchor="middle" fill="#00E5FF" font-size="26" font-weight="900">L</text>
      <text x="200" y="142" text-anchor="middle" fill="#fff" font-size="22" font-weight="800">b = ${b}</text>
      <text x="200" y="172" text-anchor="middle" fill="#94a3b8" font-size="11">Longitud</text>

      <rect x="270" y="65" width="95" height="125" rx="12" fill="rgba(255,214,0,0.12)" stroke="#FFD600" stroke-width="2"/>
      <text x="317" y="102" text-anchor="middle" fill="#FFD600" font-size="26" font-weight="900">T</text>
      <text x="317" y="142" text-anchor="middle" fill="#fff" font-size="22" font-weight="800">c = ${c}</text>
      <text x="317" y="172" text-anchor="middle" fill="#94a3b8" font-size="11">Tiempo</text>

      <rect x="55" y="218" width="290" height="50" rx="10" fill="${s6Step === 3 ? 'rgba(16,185,129,0.2)' : 'rgba(15,26,52,0.8)'}" stroke="${s6Step === 3 ? '#10b981' : '#334155'}" stroke-width="2"/>
      <text x="200" y="249" text-anchor="middle" fill="#fff" font-size="18" font-weight="800">
        ${s6Step === 3 ? '[F] = M¹ L¹ T⁻² = MLT⁻²' : '[F] = Mᵃ Lᵇ Tᶜ'}
      </text>
    `;
  }

  // =========================================================================
  // DIAPOSITIVA 7: PRINCIPIO DE HOMOGENEIDAD
  // =========================================================================
  function setS7Mode(mode) {
    const isOk = (mode === 'ok');
    document.getElementById('s7-btn-ok').classList.toggle('active', isOk);
    document.getElementById('s7-btn-bad').classList.toggle('active', !isOk);

    const content = document.getElementById('s7-content');
    if (isOk) {
      content.innerHTML = `
        <div class="eq-box">\\[ x = v_0 t + \\frac{1}{2}at^2 \\]</div>
        <div class="eq-box" style="text-align:left; font-size:0.9rem;">
          • Término izquierdo: \\([x] = {\\color{#00E5FF}L}\\)<br>
          • Primer sumando: \\([v_0 t] = (LT^{-1})(T) = {\\color{#00E5FF}L}\\)<br>
          • Segundo sumando: \\([\\frac{1}{2}at^2] = (1)(LT^{-2})(T^2) = {\\color{#00E5FF}L}\\)
        </div>
        <div class="eq-box ok">
          <strong>Conclusión:</strong> \\(L = L + L \\implies\\) <strong>Dimensionalmente homogénea</strong>
        </div>
      `;
    } else {
      content.innerHTML = `
        <div class="eq-box err">\\[ x = v_0 t + \\frac{1}{2}at \\quad \\text{(¡Falta un exponente } ^2\\text{!)} \\]</div>
        <div class="eq-box" style="text-align:left; font-size:0.9rem;">
          • Término izquierdo: \\([x] = {\\color{#00E5FF}L}\\)<br>
          • Primer sumando: \\([v_0 t] = {\\color{#00E5FF}L}\\)<br>
          • Segundo sumando: \\([\\frac{1}{2}at] = (LT^{-2})(T) = {\\color{#ef4444}LT^{-1}}\\)
        </div>
        <div class="eq-box err">
          <strong>Conclusión:</strong> \\(L \\neq L + LT^{-1} \\implies\\) <strong>¡Incorrecta!</strong> No se puede sumar distancia (\\(\\text{m}\\)) con velocidad (\\(\\text{m/s}\\)).
        </div>
      `;
    }
    renderMath(content);

    const svg = document.getElementById('s7-svg');
    if (svg) {
      const tilt = isOk ? 0 : -11;
      const rightLabel = isOk ? 'L + L' : 'L + LT⁻¹';
      const rightCol = isOk ? '#10b981' : '#ef4444';
      svg.innerHTML = `
        <text x="210" y="34" text-anchor="middle" fill="${rightCol}" font-size="14" font-weight="800">
          ${isOk ? 'BALANZA EQUILIBRADA: HOMOGÉNEA ✓' : 'BALANZA DESEQUILIBRADA: INCOHERENTE ✗'}
        </text>
        <polygon points="210,245 190,275 230,275" fill="#475569"/>
        <line x1="210" y1="125" x2="210" y2="245" stroke="#64748b" stroke-width="5"/>
        <g transform="rotate(${tilt}, 210, 125)" style="transition: transform 0.4s ease;">
          <line x1="75" y1="125" x2="345" y2="125" stroke="#94a3b8" stroke-width="5" stroke-linecap="round"/>
          <circle cx="210" cy="125" r="7" fill="#38bdf8"/>
          <!-- Platillo izquierdo -->
          <rect x="42" y="142" width="100" height="44" rx="8" fill="rgba(0,229,255,0.16)" stroke="#00E5FF" stroke-width="2"/>
          <text x="92" y="169" text-anchor="middle" fill="#00E5FF" font-size="16" font-weight="900">[x] = L</text>
          <!-- Platillo derecho -->
          <rect x="272" y="142" width="112" height="44" rx="8" fill="${isOk ? 'rgba(16,185,129,0.16)' : 'rgba(239,68,68,0.16)'}" stroke="${rightCol}" stroke-width="2"/>
          <text x="328" y="169" text-anchor="middle" fill="${rightCol}" font-size="15" font-weight="900">${rightLabel}</text>
        </g>
      `;
    }
  }

  // =========================================================================
  // DIAPOSITIVA 8: PROPIEDADES DEL ANÁLISIS DIMENSIONAL
  // =========================================================================
  const s8Props = [
    {
      title: "1. Homogeneidad en sumas y restas",
      text: "Solo se pueden sumar o restar magnitudes con idénticas dimensiones. Al analizar dimensionalmente, el signo + o − equivale a una igualdad dimensional:",
      eq: "\\[ [A + B - C] = [A] = [B] = [C] \\]",
      ex: "Ejemplo: Si \\(E = mgh + \\frac{1}{2}mv^2\\), entonces \\([mgh] = [\\frac{1}{2}mv^2] = ML^2T^{-2}\\)."
    },
    {
      title: "2. Funciones trigonométricas, exponenciales y logarítmicas",
      text: "Todo argumento dentro de \\(\\sin, \\cos, \\tan, \\exp, \\ln\\) representa una razón pura o un ángulo en radianes; por tanto, es <strong>adimensional</strong> (dimensión \\(1\\)).",
      eq: "\\[ [\\sin(\\omega t)] = 1 \\implies [\\omega t] = 1 \\implies [\\omega] = T^{-1} \\]",
      ex: "Igual ocurre en decaimiento radiactivo: \\(N = N_0 e^{-\\lambda t} \\implies [\\lambda t] = 1 \\implies [\\lambda] = T^{-1}\\)."
    },
    {
      title: "3. Números puros y constantes numéricas",
      text: "Los números reales (\\(2, \\frac{1}{2}, \\sqrt{3}, \\pi, e\\)) no poseen unidades físicas. Su ecuación dimensional es siempre la unidad \\(1\\).",
      eq: "\\[ [\\pi] = 1, \\qquad [\\tfrac{1}{2}] = 1, \\qquad [\\sqrt{2}] = 1 \\]",
      ex: "En \\(A = \\pi r^2\\), solo importa \\(r^2\\): \\([A] = (1)(L^2) = L^2\\)."
    },
    {
      title: "4. Exponentes de potencias",
      text: "El exponente al que se eleva cualquier base debe ser un número puro adimensional, pues indica cuántas veces se multiplica la base.",
      eq: "\\[ y = y_0 \\cdot 2^{kx} \\implies [kx] = 1 \\implies [k] = L^{-1} \\]",
      ex: "Un exponente nunca puede tener unidades como \\(2^{5\\,\\text{metros}}\\); carece de sentido."
    },
    {
      title: "5. Verificación de relaciones físicas",
      text: "Las ecuaciones dimensionales operan como álgebra ordinaria de potencias, permitiendo comprobar rápidamente si una fórmula despejada es coherente.",
      eq: "\\[ v^2 = 2gh \\implies [LT^{-1}]^2 = (1)(LT^{-2})(L) \\implies L^2T^{-2} = L^2T^{-2} \\]",
      ex: "Si al despejar obtuvieras \\(v = 2gh\\), las dimensiones \\(LT^{-1} \\neq L^2T^{-2}\\) te alertan de inmediato."
    }
  ];

  function selectS8Prop(idx, btn) {
    if (btn) {
      document.querySelectorAll('#s8-list .tab-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
    }
    const p = s8Props[idx];
    const card = document.getElementById('s8-detail-card');
    if (!card) return;
    card.innerHTML = `
      <div>
        <div class="card-title" style="color:var(--dim-L); margin-bottom:8px;">${p.title}</div>
        <p class="card-text">${p.text}</p>
      </div>
      <div class="eq-box ok">${p.eq}</div>
      <div class="callout">
        <span>📘</span>
        <div>${p.ex}</div>
      </div>
    `;
    renderMath(card);
  }

  // =========================================================================
  // DIAPOSITIVA 9: CONSTANTES FÍSICAS (G y k)
  // =========================================================================
  function selectS9Const(which) {
    document.getElementById('s9-tab-g').classList.toggle('active', which === 'G');
    document.getElementById('s9-tab-k').classList.toggle('active', which === 'k');
    const box = document.getElementById('s9-derivation');
    const svg = document.getElementById('s9-svg');
    const cap = document.getElementById('s9-caption');

    if (which === 'G') {
      box.innerHTML = `
        <div class="eq-box">Ley de Gravitación Universal: \\[ F = G\\frac{m_1 m_2}{r^2} \\implies G = \\frac{F \\cdot r^2}{m_1 m_2} \\]</div>
        <div class="eq-box" style="text-align:left; font-size:0.9rem;">
          Sustituimos dimensiones:<br>
          \\[ [G] = \\frac{[F][r]^2}{[m_1][m_2]} = \\frac{({\\color{#FF5252}M}{\\color{#00E5FF}L}{\\color{#FFD600}T}^{-2})({\\color{#00E5FF}L}^2)}{{\\color{#FF5252}M}\\cdot{\\color{#FF5252}M}} = \\frac{M L^3 T^{-2}}{M^2} \\]
        </div>
        <div class="eq-box ok">\\[ \\boxed{[G] = M^{-1} L^3 T^{-2}} \\quad \\text{(SI: } \\text{N}\\cdot\\text{m}^2/\\text{kg}^2 \\text{)} \\]</div>
      `;
      svg.innerHTML = `
        <circle cx="110" cy="145" r="34" fill="#FF5252" opacity="0.85" stroke="#ffd600" stroke-width="2"/>
        <text x="110" y="150" text-anchor="middle" fill="#fff" font-size="14" font-weight="800">m₁ [M]</text>
        <circle cx="310" cy="145" r="24" fill="#38bdf8" opacity="0.88" stroke="#fff" stroke-width="2"/>
        <text x="310" y="150" text-anchor="middle" fill="#fff" font-size="13" font-weight="800">m₂ [M]</text>
        <line x1="145" y1="145" x2="285" y2="145" stroke="#00E5FF" stroke-width="2" stroke-dasharray="5 3"/>
        <text x="215" y="132" text-anchor="middle" fill="#00E5FF" font-size="13" font-weight="800">r [L]</text>
        <line x1="150" y1="168" x2="195" y2="168" stroke="#FFD600" stroke-width="2.5"/>
        <polygon points="203,168 193,163 193,173" fill="#FFD600"/>
        <text x="175" y="188" text-anchor="middle" fill="#FFD600" font-size="12" font-weight="800">F [MLT⁻²]</text>
        <text x="210" y="48" text-anchor="middle" fill="#e2e8f0" font-size="14" font-weight="800">Constante G ≈ 6.67 × 10⁻¹¹ N·m²/kg²</text>
      `;
      cap.innerHTML = "Interacción gravitacional entre dos masas \\(m_1\\) y \\(m_2\\) separadas una distancia \\(r\\).";
    } else {
      box.innerHTML = `
        <div class="eq-box">Ley de Hooke (resorte elástico): \\[ F = k x \\implies k = \\frac{F}{x} \\]</div>
        <div class="eq-box" style="text-align:left; font-size:0.9rem;">
          Sustituimos \\([F] = MLT^{-2}\\) y estiramiento \\([x] = L\\):<br>
          \\[ [k] = \\frac{[F]}{[x]} = \\frac{{\\color{#FF5252}M}{\\color{#00E5FF}L}{\\color{#FFD600}T}^{-2}}{{\\color{#00E5FF}L}} \\]
        </div>
        <div class="eq-box ok">\\[ \\boxed{[k] = M T^{-2}} \\quad \\text{(SI: } \\text{N/m} = \\text{kg/s}^2 \\text{)} \\]</div>
      `;
      svg.innerHTML = `
        <rect x="40" y="95" width="16" height="100" fill="#475569"/>
        <polyline points="56,145 80,120 105,170 130,120 155,170 180,120 205,170 225,145" fill="none" stroke="#00E5FF" stroke-width="3.5" stroke-linejoin="round"/>
        <rect x="225" y="115" width="60" height="60" rx="8" fill="#FF5252" stroke="#ffd600" stroke-width="2"/>
        <text x="255" y="150" text-anchor="middle" fill="#fff" font-size="14" font-weight="800">m</text>
        <line x1="285" y1="145" x2="345" y2="145" stroke="#FFD600" stroke-width="3"/>
        <polygon points="355,145 343,139 343,151" fill="#FFD600"/>
        <text x="320" y="130" text-anchor="middle" fill="#FFD600" font-size="13" font-weight="800">F</text>
        <line x1="225" y1="205" x2="285" y2="205" stroke="#00E676" stroke-width="2.5"/>
        <text x="255" y="226" text-anchor="middle" fill="#00E676" font-size="13" font-weight="800">x [L]</text>
        <text x="210" y="48" text-anchor="middle" fill="#e2e8f0" font-size="14" font-weight="800">Constante elástica k [MT⁻²] (N/m)</text>
      `;
      cap.innerHTML = "Un resorte de rigidez \\(k\\) estirado una distancia \\(x\\) ejerce una fuerza restauradora \\(F = kx\\).";
    }
    renderMath(box);
    renderMath(cap);
  }

  // =========================================================================
  // DIAPOSITIVA 10: APLICACIONES
  // =========================================================================
  const s10Apps = [
    {
      title: "1. Comprobar la coherencia dimensional",
      desc: "Antes de resolver un problema numérico, verificamos que ambos lados de la ecuación tengan las mismas dimensiones.",
      eq: "\\[ \\text{En } E_p = mgh: \\quad [mgh] = M(LT^{-2})(L) = ML^2T^{-2} = [E] \\; \\checkmark \\]"
    },
    {
      title: "2. Determinar dimensiones de constantes empíricas",
      desc: "Cuando un modelo experimental introduce un parámetro de proporcionalidad, podemos deducir sus unidades SI.",
      eq: "\\[ \\text{Ley de Poiseuille / arrastre: } F = 6\\pi\\eta r v \\implies [\\eta] = \\frac{MLT^{-2}}{L\\cdot LT^{-1}} = ML^{-1}T^{-1} \\]"
    },
    {
      title: "3. Deducir relaciones entre magnitudes físicas",
      desc: "Mediante el método de Rayleigh podemos predecir cómo depende una variable de otras sin resolver ecuaciones diferenciales.",
      eq: "\\[ T_p \\propto l^{1/2} g^{-1/2} \\implies T_p = k\\sqrt{\\frac{l}{g}} \\]"
    },
    {
      title: "4. Convertir unidades de medida entre sistemas",
      desc: "Conociendo la ecuación dimensional \\(M^a L^b T^c\\), transformamos factores entre múltiplos o sistemas de unidades con seguridad.",
      eq: "\\[ 72\\,\\frac{\\text{km}}{\\text{h}} = 72\\cdot\\frac{1000\\,\\text{m}}{3600\\,\\text{s}} = 20\\,\\frac{\\text{m}}{\\text{s}} \\quad ([v] = LT^{-1}) \\]"
    },
    {
      title: "5. Detectar errores algebraicos en despejes",
      desc: "Si al despejar una variable olvidamos un cuadrado o invertimos una fracción, la incoherencia dimensional delata el fallo al instante.",
      eq: "\\[ \\text{Despeje erróneo: } t = \\sqrt{\\frac{g}{2h}} \\implies \\left[\\sqrt{\\frac{LT^{-2}}{L}}\\right] = T^{-1} \\neq T \\; \\text{✗} \\]"
    }
  ];

  function selectS10App(idx, btn) {
    document.querySelectorAll('#s10-cards .si-card').forEach(c => c.classList.remove('selected'));
    btn.classList.add('selected');
    const a = s10Apps[idx];
    const box = document.getElementById('s10-detail');
    box.innerHTML = `
      <div class="card-title" style="color:var(--dim-L); font-size:1.05rem;">${a.title}</div>
      <p class="card-text">${a.desc}</p>
      <div class="eq-box ok">${a.eq}</div>
    `;
    renderMath(box);
  }

  // =========================================================================
  // DIAPOSITIVA 11 & 17: RAYLEIGH Y PÉNDULOS ANIMADOS
  // =========================================================================
  let s11Step = 1;
  function advanceS11() {
    if (s11Step < 4) { s11Step++; updateS11UI(); }
  }
  function resetS11() {
    s11Step = 1; updateS11UI();
  }
  function updateS11UI() {
    for (let i = 1; i <= 4; i++) {
      const el = document.getElementById('s11-s' + i);
      if (el) el.classList.toggle('revealed', i <= s11Step);
    }
  }

  let pendulumLen = 1.0;
  function updatePendulumLength(val) {
    pendulumLen = parseFloat(val);
    const T = 2 * Math.PI * Math.sqrt(pendulumLen / 9.81);
    document.getElementById('s11-len-val').innerText = pendulumLen.toFixed(1) + ' m';
    document.getElementById('s11-t-val').innerText = T.toFixed(2) + ' s';
    const pxLen = 65 + (pendulumLen - 0.4) * 32;
    const rod = document.getElementById('s11-rod');
    const bob = document.getElementById('s11-bob');
    const txt = document.getElementById('s11-bob-txt');
    if (rod && bob && txt) {
      rod.setAttribute('y2', 20 + pxLen);
      bob.setAttribute('cy', 20 + pxLen);
      txt.setAttribute('y', 24 + pxLen);
    }
  }

  let s17Step = 1;
  function advanceS17() {
    if (s17Step < 4) { s17Step++; updateS17UI(); }
  }
  function resetS17() {
    s17Step = 1; updateS17UI();
  }
  function updateS17UI() {
    for (let i = 1; i <= 4; i++) {
      const el = document.getElementById('s17-s' + i);
      if (el) el.classList.toggle('revealed', i <= s17Step);
    }
  }

  function animatePendulums(ts) {
    const t = ts / 1000;
    const arm11 = document.getElementById('s11-pendulum-arm');
    if (arm11 && currentSlide === 11) {
      const omega = Math.sqrt(9.81 / pendulumLen);
      const angle = 20 * Math.sin(omega * t);
      arm11.setAttribute('transform', `rotate(${angle}, 190, 20)`);
    }
    const armA = document.getElementById('s17-pend-a');
    const armB = document.getElementById('s17-pend-b');
    if (armA && armB && currentSlide === 17) {
      const angle = 18 * Math.sin(2.4 * t);
      armA.setAttribute('transform', `rotate(${angle}, 120, 18)`);
      armB.setAttribute('transform', `rotate(${angle}, 260, 18)`);
    }
    requestAnimationFrame(animatePendulums);
  }

  // =========================================================================
  // DIAPOSITIVA 13: EJEMPLOS RESUELTOS
  // =========================================================================
  const s13Exercises = [
    {
      title: "Ejercicio 1: Energía cinética",
      statement: "Determina la ecuación dimensional de la energía cinética: \\[ E_c = \\frac{1}{2} m v^2 \\]",
      steps: [
        "<strong>1. Identificamos factores:</strong> \\(\\frac{1}{2}\\) es adimensional (\\([\\frac{1}{2}]=1\\)), \\([m] = M\\) y \\([v] = LT^{-1}\\).",
        "<strong>2. Aplicamos dimensiones:</strong> \\([E_c] = (1) \\cdot M \\cdot (LT^{-1})^2\\)",
        "<strong>3. Resultado final:</strong> \\(\\boxed{[E_c] = ML^2T^{-2}}\\) (igual que el trabajo \\(W\\))."
      ],
      takeaway: "Toda forma de energía (cinética, potencial, térmica) comparte exactamente la misma dimensión: \\(ML^2T^{-2}\\) (joule, \\(\\text{J}\\))."
    },
    {
      title: "Ejercicio 2: Homogeneidad cinemática",
      statement: "Comprueba si la ecuación de Torricelli es dimensionalmente homogénea: \\[ v^2 = v_0^2 + 2ax \\]",
      steps: [
        "<strong>1. Término izquierdo:</strong> \\([v^2] = (LT^{-1})^2 = L^2T^{-2}\\)",
        "<strong>2. Sumandos derechos:</strong> \\([v_0^2] = L^2T^{-2}\\) y \\([2ax] = (1)(LT^{-2})(L) = L^2T^{-2}\\)",
        "<strong>3. Conclusión:</strong> \\(L^2T^{-2} = L^2T^{-2} + L^2T^{-2} \\implies\\) <strong>¡Es dimensionalmente homogénea!</strong>"
      ],
      takeaway: "Al elevar una velocidad al cuadrado, todos sus exponentes se multiplican por 2: \\((LT^{-1})^2 = L^2T^{-2}\\)."
    },
    {
      title: "Ejercicio 3: Constante de amortiguamiento",
      statement: "En movimiento en fluidos lentos, la fuerza de resistencia es \\(F = Cv\\). Halla \\([C]\\).",
      steps: [
        "<strong>1. Despejamos \\(C\\):</strong> \\(C = \\frac{F}{v} \\implies [C] = \\frac{[F]}{[v]}\\)",
        "<strong>2. Sustituimos dimensiones:</strong> \\([C] = \\frac{MLT^{-2}}{LT^{-1}} = M L^{1-1} T^{-2 - (-1)}\\)",
        "<strong>3. Resultado final:</strong> \\(\\boxed{[C] = MT^{-1}}\\) &nbsp;(En el SI: \\(\\text{kg/s}\\))."
      ],
      takeaway: "Ten mucho cuidado al restar exponentes negativos en el denominador: \\(T^{-2} / T^{-1} = T^{-2 - (-1)} = T^{-1}\\)."
    }
  ];

  let s13Idx = 0;
  let s13Step = 1;
  function selectS13Ex(idx, btn) {
    s13Idx = idx; s13Step = 1;
    if (btn) {
      document.querySelectorAll('#s13-tabs .tab-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
    }
    renderS13();
  }
  function advanceS13() { if (s13Step < 3) { s13Step++; renderS13(); } }
  function showAllS13() { s13Step = 3; renderS13(); }
  function resetS13() { s13Step = 1; renderS13(); }

  function renderS13() {
    const ex = s13Exercises[s13Idx];
    const pCard = document.getElementById('s13-problem-card');
    const sCard = document.getElementById('s13-summary-card');
    if (!pCard || !sCard) return;

    pCard.innerHTML = `
      <div class="card-title">${ex.title}</div>
      <div class="eq-box">${ex.statement}</div>
      <div style="display:flex; flex-direction:column; gap:8px;">
        ${ex.steps.map((st, i) => `
          <div class="eq-box ${i === 2 ? 'ok' : ''} step-item ${i < s13Step ? 'revealed' : ''}" style="text-align:left; font-size:0.9rem;">
            ${st}
          </div>
        `).join('')}
      </div>
      <div class="step-controls" style="margin-top:auto;">
        <button class="btn-ui primary" onclick="advanceS13()">▶ Revelar paso</button>
        <button class="btn-ui" onclick="showAllS13()">👁️ Mostrar todo</button>
        <button class="btn-ui" onclick="resetS13()">↺ Reiniciar</button>
      </div>
    `;

    sCard.innerHTML = `
      <div>
        <div class="card-title" style="color:var(--dim-L); margin-bottom:10px;">💡 Razonamiento clave</div>
        <div class="callout ok">
          <span>🎯</span>
          <div>${ex.takeaway}</div>
        </div>
      </div>
      <div class="eq-box" style="text-align:left; font-size:0.86rem;">
        <strong>Recuerda los exponentes:</strong><br>
        • Potencia de potencia: \\((LT^{-1})^2 = L^2 T^{-2}\\)<br>
        • División de potencias: \\(\\frac{T^{-2}}{T^{-1}} = T^{-2+1} = T^{-1}\\)
      </div>
    `;
    renderMath(pCard);
    renderMath(sCard);
  }

  // =========================================================================
  // DIAPOSITIVA 14: ERRORES FRECUENTES
  // =========================================================================
  const misconceptions = [
    { err: "Confundir unidades con dimensiones: escribir \\([v] = \\text{m/s}\\).", fix: "<strong>Corrección:</strong> \\(\\text{m/s}\\) es la <em>unidad SI</em>. La <em>dimensión</em> se escribe con letras mayúsculas: \\([v] = LT^{-1}\\)." },
    { err: "Confundir masa con peso: asignar \\([P] = M\\) al peso.", fix: "<strong>Corrección:</strong> El peso \\(P = mg\\) es una <em>fuerza</em>: \\([P] = MLT^{-2}\\). Solo la masa tiene dimensión \\(M\\)." },
    { err: "Sumar magnitudes distintas: \\(4\\,\\text{m} + 2\\,\\text{s} = 6\\,\\text{m}\\cdot\\text{s}\\).", fix: "<strong>Corrección:</strong> Principio de homogeneidad: solo se suman términos de igual dimensión (\\(L + L = L\\))." },
    { err: "Olvidar los signos negativos en exponentes: escribir \\([a] = LT^2\\).", fix: "<strong>Corrección:</strong> Como el tiempo divide (\\(\\text{m/s}^2\\)), al subir al numerador cambia de signo: \\([a] = LT^{-2}\\)." },
    { err: "Creer que toda constante es adimensional (\\([G] = 1\\) o \\([k] = 1\\)).", fix: "<strong>Corrección:</strong> Solo las constantes numéricas (\\(\\pi, 2\\)) son adimensionales; \\([G] = M^{-1}L^3T^{-2}\\) y \\([k] = MT^{-2}\\)." },
    { err: "Asumir que si una fórmula es homogénea, es físicamente verdadera.", fix: "<strong>Corrección:</strong> \\(E_c = 5mv^2\\) es dimensionalmente homogénea, pero físicamente falsa (falta el factor real \\(1/2\\))." }
  ];

  let errorFixedState = [false, false, false, false, false, false];
  function renderErrors() {
    const grid = document.getElementById('s14-grid');
    if (!grid) return;
    grid.innerHTML = misconceptions.map((item, idx) => {
      const fixed = errorFixedState[idx];
      return `
        <div class="misconception-card ${fixed ? 'fixed' : ''}" onclick="toggleError(${idx})">
          <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; color:${fixed ? 'var(--ok)' : '#fca5a5'};">
            ${fixed ? '✅ Corrección' : '❌ Error frecuente #' + (idx + 1)}
          </div>
          <div style="font-size:0.88rem; line-height:1.45; color:#f1f5f9;">
            ${fixed ? item.fix : item.err}
          </div>
          <div style="font-size:0.74rem; color:var(--text-muted); margin-top:auto;">
            ${fixed ? 'Clic para ver el error' : 'Clic para ver la corrección →'}
          </div>
        </div>
      `;
    }).join('');
    renderMath(grid);
  }
  function toggleError(idx) {
    errorFixedState[idx] = !errorFixedState[idx];
    renderErrors();
  }
  function toggleAllErrors(showFix) {
    errorFixedState = errorFixedState.map(() => showFix);
    renderErrors();
  }

  // =========================================================================
  // DIAPOSITIVA 15: MAPA CONCEPTUAL
  // =========================================================================
  const conceptNodes = [
    { name: "Magnitudes físicas", desc: "Propiedades medibles con número y unidad.", slide: 3 },
    { name: "Fundamentales y derivadas", desc: "7 bases del SI (M, L, T en Mecánica) combinadas para formar derivadas.", slide: 4 },
    { name: "Dimensiones", desc: "Naturaleza física de la magnitud indicada entre corchetes [X].", slide: 5 },
    { name: "Ecuaciones dimensionales", desc: "Expresión en potencias Mᵃ Lᵇ Tᶜ para cualquier magnitud.", slide: 6 },
    { name: "Homogeneidad dimensional", desc: "Todos los términos sumados o restados deben compartir la misma dimensión.", slide: 7 },
    { name: "Aplicaciones y Rayleigh", desc: "Verificar fórmulas, hallar constantes y deducir leyes funcionales.", slide: 11 },
    { name: "Limitaciones", desc: "No determina constantes adimensionales (½, 2π) ni prueba verdad física absoluta.", slide: 12 }
  ];
  function selectConceptNode(idx) {
    const n = conceptNodes[idx];
    const box = document.getElementById('s15-node-detail');
    if (!box) return;
    box.innerHTML = `<span>🧭</span><div><strong>${n.name}:</strong> ${n.desc} <button class="btn-ui" style="padding:2px 9px; margin-left:6px;" onclick="goToSlide(${n.slide})">Ir a Diap. ${n.slide}</button></div>`;
  }

  // =========================================================================
  // DIAPOSITIVA 16: EVALUACIÓN INTERACTIVA (10 PREGUNTAS)
  // =========================================================================
  const quizQuestions = [
    {
      cat: "Dimensión fundamental",
      q: "¿Cuál es la ecuación dimensional y la unidad SI de la temperatura termodinámica?",
      opts: ["\\(\\Theta\\) y kelvin (\\(\\text{K}\\))", "\\(T\\) y grado Celsius (\\(^\\circ\\text{C}\\))", "\\(I\\) y kelvin (\\(\\text{K}\\))", "\\(N\\) y joule (\\(\\text{J}\\))"],
      ans: 0,
      whyOk: "La temperatura termodinámica tiene dimensión \\(\\Theta\\) y su unidad oficial en el SI es el kelvin (\\(\\text{K}\\)).",
      whyBad: "B usa \\(T\\) (reservado para el tiempo) y °C; C confunde corriente (\\(I\\)); D confunde cantidad de sustancia (\\(N\\))."
    },
    {
      cat: "Dimensión fundamental",
      q: "En el estudio de la Mecánica clásica, ¿cuáles son las tres dimensiones fundamentales principales?",
      opts: ["\\(M, L, I\\)", "\\(L, T, \\Theta\\)", "\\(M, L, T\\)", "\\(M, N, J\\)"],
      ans: 2,
      whyOk: "Toda magnitud mecánica (velocidad, fuerza, energía, densidad) se expresa con Masa (\\(M\\)), Longitud (\\(L\\)) y Tiempo (\\(T\\)).",
      whyBad: "Las otras opciones incluyen corriente eléctrica (\\(I\\)), temperatura (\\(\\Theta\\)) o cantidad de sustancia (\\(N\\)), propias de otras ramas."
    },
    {
      cat: "Magnitud derivada",
      q: "Sabiendo que la presión es \\(p = \\frac{F}{A}\\), ¿cuál es su ecuación dimensional?",
      opts: ["\\(MLT^{-2}\\)", "\\(ML^{-1}T^{-2}\\)", "\\(ML^2T^{-2}\\)", "\\(ML^{-2}T^{-1}\\)"],
      ans: 1,
      whyOk: "\\([p] = \\frac{[F]}{[A]} = \\frac{MLT^{-2}}{L^2} = ML^{1-2}T^{-2} = ML^{-1}T^{-2}\\).",
      whyBad: "A es fuerza; C es trabajo/energía (fuerza por área en vez de entre área); D invierte los exponentes de \\(L\\) y \\(T\\)."
    },
    {
      cat: "Magnitud derivada",
      q: "La potencia mecánica se define como \\(P = \\frac{W}{t}\\). ¿Cuál es \\([P]\\)?",
      opts: ["\\(ML^2T^{-3}\\)", "\\(ML^2T^{-2}\\)", "\\(MLT^{-3}\\)", "\\(ML^2T^{-1}\\)"],
      ans: 0,
      whyOk: "Como \\([W] = ML^2T^{-2}\\) y \\([t] = T\\), al dividir resulta \\([P] = \\frac{ML^2T^{-2}}{T} = ML^2T^{-3}\\).",
      whyBad: "B corresponde al trabajo \\(W\\) sin dividir por \\(t\\); C olvida el cuadrado en \\(L\\); D sumó mal el exponente de \\(T\\)."
    },
    {
      cat: "Homogeneidad dimensional",
      q: "En la ecuación correcta \\(y = A t^2 + B t\\), donde \\(y\\) es distancia (\\(L\\)) y \\(t\\) tiempo (\\(T\\)), ¿cuál es \\([A]\\)?",
      opts: ["\\(LT^{-1}\\)", "\\(L\\)", "\\(LT^{-2}\\)", "\\(LT^2\\)"],
      ans: 2,
      whyOk: "Por homogeneidad, \\([At^2] = [y] = L \\implies [A]T^2 = L \\implies [A] = LT^{-2}\\).",
      whyBad: "A corresponde a \\([B]\\), no a \\([A]\\); B olvida dividir por \\(T^2\\); D no invierte el signo del exponente al despejar."
    },
    {
      cat: "Homogeneidad / Propiedades",
      q: "En la expresión de movimiento armónico \\(v = v_0 \\cos(\\omega t)\\), ¿qué dimensión tiene \\(\\omega\\)?",
      opts: ["\\(1\\) (adimensional)", "\\(T\\)", "\\(LT^{-1}\\)", "\\(T^{-1}\\)"],
      ans: 3,
      whyOk: "El argumento de un coseno debe ser adimensional: \\([\\omega t] = 1 \\implies [\\omega] T = 1 \\implies [\\omega] = T^{-1}\\).",
      whyBad: "A confunde la dimensión del argumento completo (\\(\\omega t\\)) con la de \\(\\omega\\); B no despeja \\(T\\); C es velocidad lineal."
    },
    {
      cat: "Constante física",
      q: "De la ley de Hooke \\(F = kx\\), donde \\(F\\) es fuerza y \\(x\\) elongación, ¿cuál es \\([k]\\)?",
      opts: ["\\(MLT^{-2}\\)", "\\(MT^{-2}\\)", "\\(ML^2T^{-2}\\)", "\\(1\\) (adimensional)"],
      ans: 1,
      whyOk: "\\([k] = \\frac{[F]}{[x]} = \\frac{MLT^{-2}}{L} = MT^{-2}\\).",
      whyBad: "A es fuerza sin dividir por \\(L\\); C multiplicó por \\(L\\) en vez de dividir; D supone erróneamente que toda constante es adimensional."
    },
    {
      cat: "Constante física",
      q: "En la ley de gravitación \\(F = G\\frac{m_1 m_2}{r^2}\\), la dimensión de \\(G\\) es:",
      opts: ["\\(M^{-1}L^3T^{-2}\\)", "\\(ML^3T^{-2}\\)", "\\(M^{-2}L^2T^{-2}\\)", "\\(M^{-1}L^2T^{-2}\\)"],
      ans: 0,
      whyOk: "\\([G] = \\frac{[F][r]^2}{[m_1][m_2]} = \\frac{(MLT^{-2})(L^2)}{M^2} = M^{-1}L^3T^{-2}\\).",
      whyBad: "B olvida dividir entre \\(M^2\\); C no simplifica una \\(M\\) del numerador ni eleva \\(r\\); D olvida elevar \\(r\\) al cuadrado."
    },
    {
      cat: "Método de Rayleigh",
      q: "Si la rapidez de caída desde altura \\(h\\) sigue \\(v = k g^a h^b\\) (con \\([k]=1\\)), ¿cuáles son \\(a\\) y \\(b\\)?",
      opts: ["\\(a = 1, b = 1\\)", "\\(a = 1/2, b = 1/2\\)", "\\(a = 1/2, b = -1/2\\)", "\\(a = -1/2, b = 1/2\\)"],
      ans: 1,
      whyOk: "\\(LT^{-1} = (LT^{-2})^a L^b = L^{a+b}T^{-2a} \\implies -2a = -1 \\implies a=\\frac{1}{2}\\), y \\(a+b=1 \\implies b=\\frac{1}{2}\\).",
      whyBad: "A daría \\(L^2T^{-2}\\); C y D producirían exponentes nulos o incorrectos para \\(L\\) o \\(T\\)."
    },
    {
      cat: "Limitaciones",
      q: "¿Qué NO puede determinar por sí solo el análisis dimensional?",
      opts: [
        "Si una suma de términos tiene error dimensional",
        "La dimensión de una constante física como \\(G\\)",
        "El valor numérico exacto de constantes adimensionales (como \\(\\frac{1}{2}\\) o \\(2\\pi\\))",
        "Los exponentes de las variables en una ley potencial simple"
      ],
      ans: 2,
      whyOk: "Las constantes adimensionales tienen dimensión \\(1\\), por lo que el análisis dimensional es ciego ante factores como \\(\\frac{1}{2}\\) o \\(2\\pi\\).",
      whyBad: "Las opciones A, B y D son precisamente aplicaciones reales y exitosas del análisis dimensional."
    }
  ];

  let qIndex = 0;
  let qAnswers = new Array(quizQuestions.length).fill(null);

  function renderQuiz() {
    const pills = document.getElementById('quiz-pills');
    const stage = document.getElementById('quiz-stage');
    const scoreEl = document.getElementById('quiz-score');
    if (!pills || !stage || !scoreEl) return;

    const correctCount = qAnswers.filter((a, i) => a === quizQuestions[i].ans).length;
    const answeredCount = qAnswers.filter(a => a !== null).length;
    scoreEl.innerText = `${correctCount} / ${quizQuestions.length}`;

    pills.innerHTML = quizQuestions.map((_, i) => {
      let cls = 'q-pill';
      if (i === qIndex) cls += ' current';
      if (qAnswers[i] !== null) cls += (qAnswers[i] === quizQuestions[i].ans ? ' q-ok' : ' q-bad');
      return `<button class="${cls}" onclick="jumpToQuiz(${i})">${i + 1}</button>`;
    }).join('');

    if (qIndex === -1) {
      // Vista resumen final
      const pct = Math.round((correctCount / quizQuestions.length) * 100);
      const badge = pct >= 80 ? "🏆 ¡Dominio excelente!" : (pct >= 60 ? "📘 Buen avance, repasa los fallos" : "🧭 Sigue practicando los conceptos clave");
      stage.innerHTML = `
        <div style="text-align:center; padding:18px 10px; display:flex; flex-direction:column; align-items:center; gap:12px;">
          <div style="font-size:2.4rem;">${pct >= 80 ? '🎓' : '📊'}</div>
          <div style="font-size:1.45rem; font-weight:800; color:#fff;">Resultado Final: ${correctCount} de ${quizQuestions.length} (${pct}%)</div>
          <div class="dim-badge dim-L" style="font-size:0.95rem; padding:6px 16px;">${badge}</div>
          <p class="card-text" style="max-width:560px;">Puedes hacer clic en cualquier número arriba (1–10) para revisar sus explicaciones detalladas o repetir el cuestionario desde cero.</p>
          <div class="step-controls">
            <button class="btn-ui primary" onclick="resetQuiz()">↺ Repetir cuestionario</button>
            <button class="btn-ui" onclick="jumpToQuiz(0)">🔍 Revisar pregunta 1</button>
          </div>
        </div>
      `;
      return;
    }

    const item = quizQuestions[qIndex];
    const picked = qAnswers[qIndex];
    const letters = ['A', 'B', 'C', 'D'];

    let fbHtml = '';
    if (picked !== null) {
      const isOk = picked === item.ans;
      fbHtml = `
        <div class="eq-box ${isOk ? 'ok' : 'err'}" style="text-align:left; font-size:0.88rem; line-height:1.45;">
          <strong>${isOk ? '✅ ¡Correcto!' : '❌ Incorrecto.'}</strong> ${item.whyOk}<br>
          <span style="color:#cbd5e1;"><strong>Por qué fallan las demás:</strong> ${item.whyBad}</span>
        </div>
      `;
    }

    stage.innerHTML = `
      <div style="display:flex; flex-direction:column; gap:12px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <span class="dim-badge dim-L">Pregunta ${qIndex + 1} de ${quizQuestions.length} · ${item.cat}</span>
          <span style="font-size:0.8rem; color:var(--text-muted);">Respondidas: ${answeredCount}/${quizQuestions.length}</span>
        </div>
        <div style="font-size:1.05rem; font-weight:700; color:#fff; line-height:1.4;">${item.q}</div>
        <div class="quiz-options-grid">
          ${item.opts.map((opt, idx) => {
            let cls = 'quiz-opt';
            if (picked !== null) {
              if (idx === item.ans) cls += ' correct-pick';
              else if (idx === picked) cls += ' wrong-pick';
            }
            return `
              <button class="${cls}" ${picked !== null ? 'disabled' : ''} onclick="answerQuiz(${idx})">
                <span class="opt-letter">${letters[idx]}</span>
                <span>${opt}</span>
              </button>
            `;
          }).join('')}
        </div>
        ${fbHtml}
      </div>
      <div class="step-controls" style="justify-content:space-between; margin-top:8px;">
        <button class="btn-ui" ${qIndex === 0 ? 'disabled' : ''} onclick="jumpToQuiz(${qIndex - 1})">← Anterior pregunta</button>
        <div class="step-controls">
          ${answeredCount === quizQuestions.length ? '<button class="btn-ui primary" onclick="jumpToQuiz(-1)">📊 Ver puntuación final</button>' : ''}
          <button class="btn-ui primary" onclick="jumpToQuiz(${qIndex < quizQuestions.length - 1 ? qIndex + 1 : -1})">
            ${qIndex < quizQuestions.length - 1 ? 'Siguiente pregunta →' : 'Finalizar evaluación →'}
          </button>
        </div>
      </div>
    `;
    renderMath(stage);
  }

  function answerQuiz(optIdx) {
    if (qAnswers[qIndex] !== null) return;
    qAnswers[qIndex] = optIdx;
    renderQuiz();
  }
  function jumpToQuiz(idx) {
    qIndex = idx;
    renderQuiz();
  }
  function resetQuiz() {
    qIndex = 0;
    qAnswers = new Array(quizQuestions.length).fill(null);
    renderQuiz();
  }

  // =========================================================================
  // INICIALIZACIÓN
  // =========================================================================
  window.addEventListener('DOMContentLoaded', () => {
    selectS2Scenario(0);
    renderS5();
    updateS6UI();
    setS7Mode('ok');
    selectS8Prop(0);
    selectS9Const('G');
    selectS10App(0, document.querySelector('#s10-cards .si-card'));
    updatePendulumLength(1.0);
    renderS13();
    renderErrors();
    renderQuiz();
    updatePresentation();

    setTimeout(() => renderMath(document.body), 250);
    requestAnimationFrame(animatePendulums);
  });
</script>
"""
