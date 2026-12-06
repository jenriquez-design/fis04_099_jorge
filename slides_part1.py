# -*- coding: utf-8 -*-
"""
Diapositivas 1 a 8 de la presentación interactiva: Análisis Dimensional.
"""

SLIDES_1_TO_8 = [
    # =========================================================================
    # DIAPOSITIVA 1: PORTADA
    # =========================================================================
    {
        "id": 1,
        "title": "Portada: Análisis Dimensional",
        "kicker": "Física · Nivel Preuniversitario",
        "html": r"""
        <div class="cover-layout">
          <div>
            <div class="slide-kicker" style="margin-bottom: 10px;">
              <span>UNIDAD 01 · FUNDAMENTOS DE LA FÍSICA</span>
            </div>
            <h1 class="cover-hero-title">ANÁLISIS DIMENSIONAL</h1>
            <p class="cover-subtitle">
              Comprendiendo las dimensiones de las magnitudes físicas para pensar con rigor antes de calcular.
            </p>

            <div class="cover-triad">
              <div class="triad-pill" style="border-color: rgba(0,229,255,0.35);">
                <div style="font-size:1.5rem; font-weight:900; color:var(--dim-L);">\(L\)</div>
                <div style="font-size:0.82rem; font-weight:700; color:#e2e8f0;">Longitud</div>
                <div style="font-size:0.74rem; color:var(--text-muted);">Escala espacial (\(\text{m}\))</div>
              </div>
              <div class="triad-pill" style="border-color: rgba(255,82,82,0.35);">
                <div style="font-size:1.5rem; font-weight:900; color:var(--dim-M);">\(M\)</div>
                <div style="font-size:0.82rem; font-weight:700; color:#e2e8f0;">Masa</div>
                <div style="font-size:0.74rem; color:var(--text-muted);">Inercia y materia (\(\text{kg}\))</div>
              </div>
              <div class="triad-pill" style="border-color: rgba(255,214,0,0.35);">
                <div style="font-size:1.5rem; font-weight:900; color:var(--dim-T);">\(T\)</div>
                <div style="font-size:0.82rem; font-weight:700; color:#e2e8f0;">Tiempo</div>
                <div style="font-size:0.74rem; color:var(--text-muted);">Evolución física (\(\text{s}\))</div>
              </div>
            </div>

            <div class="callout" style="margin-bottom: 16px;">
              <span>🎯</span>
              <div>
                <strong>Objetivo de la clase:</strong> Dominar el lenguaje dimensional del Sistema Internacional (SI) para verificar ecuaciones, hallar constantes físicas y deducir leyes de la naturaleza.
              </div>
            </div>

            <div class="step-controls">
              <button class="btn-ui primary" onclick="nextSlide()">Comenzar clase →</button>
              <button class="btn-ui" onclick="openDrawer()">☰ Índice (17 diapositivas)</button>
            </div>
          </div>

          <div class="diagram-box" style="min-height: 360px;">
            <svg viewBox="0 0 400 340" width="100%" style="max-width:420px;" aria-label="Universo físico y magnitudes fundamentales L, M y T">
              <defs>
                <radialGradient id="starGlow" cx="50%" cy="50%" r="50%">
                  <stop offset="0%" stop-color="#fff7ed"/>
                  <stop offset="35%" stop-color="#ff9100"/>
                  <stop offset="70%" stop-color="#ff5252" stop-opacity="0.45"/>
                  <stop offset="100%" stop-color="#040814" stop-opacity="0"/>
                </radialGradient>
                <linearGradient id="planetGrad" x1="0" y1="0" x2="1" y2="1">
                  <stop offset="0%" stop-color="#38bdf8"/>
                  <stop offset="100%" stop-color="#1e3a8a"/>
                </linearGradient>
              </defs>

              <!-- Retícula cósmica -->
              <circle cx="200" cy="170" r="145" fill="none" stroke="rgba(148,163,184,0.12)" stroke-dasharray="4 6"/>
              <circle cx="200" cy="170" r="105" fill="none" stroke="rgba(0,229,255,0.28)" stroke-width="1.5"/>
              <circle cx="200" cy="170" r="62" fill="none" stroke="rgba(255,214,0,0.22)" stroke-dasharray="3 4"/>

              <!-- Estrella central (Masa M) -->
              <circle cx="200" cy="170" r="46" fill="url(#starGlow)" class="svg-pulse"/>
              <circle cx="200" cy="170" r="22" fill="#FF5252" stroke="#ffd600" stroke-width="1.5"/>
              <text x="200" y="175" text-anchor="middle" fill="#ffffff" font-size="14" font-weight="800">M</text>

              <!-- Radio orbital (Longitud L) -->
              <line x1="200" y1="170" x2="305" y2="170" stroke="#00E5FF" stroke-width="2.2" stroke-dasharray="5 3"/>
              <circle cx="200" cy="170" r="3" fill="#00E5FF"/>
              <rect x="234" y="146" width="38" height="20" rx="5" fill="rgba(4,8,20,0.88)" stroke="#00E5FF"/>
              <text x="253" y="160" text-anchor="middle" fill="#00E5FF" font-size="12" font-weight="800">r [L]</text>

              <!-- Planeta en órbita (Animado) -->
              <g class="svg-orbit-slow">
                <circle cx="305" cy="170" r="13" fill="url(#planetGrad)" stroke="#00E5FF" stroke-width="1.5"/>
                <text x="305" y="174" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="800">m</text>
                <!-- Vector velocidad tangencial -->
                <line x1="305" y1="156" x2="305" y2="122" stroke="#FFD600" stroke-width="2"/>
                <polygon points="305,116 300,125 310,125" fill="#FFD600"/>
                <text x="322" y="130" fill="#FFD600" font-size="11" font-weight="700">v [LT⁻¹]</text>
              </g>

              <!-- Reloj orbital (Tiempo T) -->
              <g transform="translate(52, 46)">
                <circle cx="0" cy="0" r="24" fill="rgba(10,18,40,0.9)" stroke="#FFD600" stroke-width="2"/>
                <line x1="0" y1="0" x2="0" y2="-13" stroke="#FFD600" stroke-width="2" stroke-linecap="round"/>
                <line x1="0" y1="0" x2="9" y2="6" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round"/>
                <text x="0" y="38" text-anchor="middle" fill="#FFD600" font-size="11" font-weight="800">Período [T]</text>
              </g>

              <!-- Ley de Kepler dimensional en el diagrama -->
              <rect x="74" y="294" width="252" height="32" rx="8" fill="rgba(10,18,40,0.92)" stroke="rgba(56,189,248,0.4)"/>
              <text x="200" y="314" text-anchor="middle" fill="#e2e8f0" font-size="12" font-weight="700">
                Universo físico: <tspan fill="#FF5252">M</tspan> · <tspan fill="#00E5FF">L</tspan> · <tspan fill="#FFD600">T</tspan> conectados
              </text>
            </svg>
            <div class="diagram-caption">
              Desde el movimiento planetario hasta una caída cotidiana, todo fenómeno mecánico se describe combinando <strong>Longitud (\(L\))</strong>, <strong>Masa (\(M\))</strong> y <strong>Tiempo (\(T\))</strong>.
            </div>
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 2: ¿POR QUÉ ESTUDIAMOS EL ANÁLISIS DIMENSIONAL?
    # =========================================================================
    {
        "id": 2,
        "title": "¿Por qué estudiamos el Análisis Dimensional?",
        "kicker": "Motivación e intuición física",
        "subtitle": "Las dimensiones actúan como un detector de errores: permiten comprobar si una ecuación tiene sentido físico.",
        "html": r"""
        <div class="grid-2">
          <div class="card card-accent">
            <div class="card-title">🔍 Elige una situación física para verificar</div>
            <div class="tab-bar" id="s2-tabs">
              <button class="tab-btn active" onclick="selectS2Scenario(0)">🚗 Automóvil</button>
              <button class="tab-btn" onclick="selectS2Scenario(1)">🍎 Caída libre</button>
              <button class="tab-btn" onclick="selectS2Scenario(2)">📏 Distancia</button>
              <button class="tab-btn" onclick="selectS2Scenario(3)">⏱️ Velocidad</button>
            </div>

            <div id="s2-info" style="display:flex; flex-direction:column; gap:10px; margin-top:4px;">
              <!-- Contenido dinámico inicial (Automóvil) -->
              <p class="card-text">Un automóvil viaja a rapidez constante \(v\) durante un tiempo \(t\). ¿Cuál fórmula calcula correctamente la distancia \(d\)?</p>
              <div class="step-controls">
                <button class="btn-ui primary" onclick="testS2Equation(true)">Probar \(d = v \cdot t\)</button>
                <button class="btn-ui" onclick="testS2Equation(false)">Probar \(d = \frac{v}{t}\)</button>
              </div>
              <div class="eq-box ok" id="s2-verdict">
                <strong>Coherente:</strong> \([v \cdot t] = (LT^{-1})(T) = L \implies\) ¡Resultado en metros!
              </div>
            </div>

            <div class="callout" style="margin-top:auto;">
              <span>💡</span>
              <div>
                <strong>Idea clave:</strong> Antes de sustituir números en una fórmula, el análisis dimensional garantiza que no estemos confundiendo metros con segundos ni calculando una aceleración cuando buscamos una distancia.
              </div>
            </div>
          </div>

          <div class="diagram-box">
            <svg id="s2-svg" viewBox="0 0 420 290" width="100%" style="max-width:440px;">
              <!-- Escenario dinámico renderizado por JS -->
            </svg>
            <div class="diagram-caption" id="s2-caption">
              Simulador dimensional: observa si la expresión propuesta produce la magnitud física esperada.
            </div>
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 3: MAGNITUDES FÍSICAS
    # =========================================================================
    {
        "id": 3,
        "title": "Magnitudes Físicas",
        "kicker": "Concepto base",
        "subtitle": "Una magnitud física es toda propiedad de un cuerpo o fenómeno que puede medirse y expresarse con un valor numérico y una unidad.",
        "html": r"""
        <div style="display:flex; flex-direction:column; gap:14px; flex:1;">
          <!-- Anatomía de una medición -->
          <div class="card card-accent" style="padding:14px 18px;">
            <div style="display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:14px;">
              <div>
                <div class="card-title">🔬 Anatomía de una medición física</div>
                <p class="card-text" style="margin-top:4px;">Haz clic en cada componente para diferenciar <strong>magnitud</strong>, <strong>valor</strong>, <strong>unidad</strong> y <strong>dimensión</strong>:</p>
              </div>
              <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap; background:rgba(2,6,23,0.75); padding:10px 16px; border-radius:12px; border:1px solid rgba(56,189,248,0.28);">
                <button class="tab-btn active" onclick="inspectS3Part('mag', this)">\(d\)</button>
                <span style="font-weight:800; color:var(--text-muted);">=</span>
                <button class="tab-btn" onclick="inspectS3Part('val', this)">\(120\)</button>
                <button class="tab-btn" onclick="inspectS3Part('unit', this)">\(\text{m}\)</button>
                <span style="color:var(--text-muted);">→</span>
                <button class="tab-btn" onclick="inspectS3Part('dim', this)" style="border-color:var(--dim-L); color:var(--dim-L);">\([d] = L\)</button>
              </div>
            </div>
            <div class="callout" id="s3-part-explain" style="margin-top:4px;">
              <span>📌</span>
              <div><strong>Magnitud física (\(d\)):</strong> Es la propiedad observable que medimos (en este caso, la distancia recorrida). Sin unidad, un número solo no comunica qué se midió.</div>
            </div>
          </div>

          <!-- Diferenciación Fundamentales vs Derivadas -->
          <div class="grid-2-eq">
            <div class="card" style="border-color: rgba(0,229,255,0.32);">
              <div class="card-title" style="color:var(--dim-L);">🧱 Magnitudes Fundamentales</div>
              <p class="card-text">Son magnitudes <strong>independientes</strong> que se eligen como base del sistema y no se definen a partir de otras.</p>
              <div class="grid-3" style="margin-top:4px;">
                <div class="triad-pill">
                  <div style="font-size:1.3rem;">📏</div>
                  <div style="font-weight:700; font-size:0.84rem; color:var(--dim-L);">Longitud (\(L\))</div>
                  <div style="font-size:0.75rem; color:var(--text-muted);">Regla / cinta (\(\text{m}\))</div>
                </div>
                <div class="triad-pill">
                  <div style="font-size:1.3rem;">⚖️</div>
                  <div style="font-weight:700; font-size:0.84rem; color:var(--dim-M);">Masa (\(M\))</div>
                  <div style="font-size:0.75rem; color:var(--text-muted);">Balanza (\(\text{kg}\))</div>
                </div>
                <div class="triad-pill">
                  <div style="font-size:1.3rem;">⏱️</div>
                  <div style="font-weight:700; font-size:0.84rem; color:var(--dim-T);">Tiempo (\(T\))</div>
                  <div style="font-size:0.75rem; color:var(--text-muted);">Cronómetro (\(\text{s}\))</div>
                </div>
              </div>
            </div>

            <div class="card" style="border-color: rgba(129,140,248,0.35);">
              <div class="card-title" style="color:var(--accent-2);">⚙️ Magnitudes Derivadas</div>
              <p class="card-text">Se obtienen <strong>combinando matemáticamente</strong> magnitudes fundamentales mediante multiplicación o división.</p>
              <div class="grid-3" style="margin-top:4px;">
                <div class="triad-pill">
                  <div style="font-size:1.3rem;">🏎️</div>
                  <div style="font-weight:700; font-size:0.84rem; color:#e2e8f0;">Velocidad</div>
                  <div style="font-size:0.76rem; color:var(--dim-L);">\(v = \frac{d}{t} \;\; [LT^{-1}]\)</div>
                </div>
                <div class="triad-pill">
                  <div style="font-size:1.3rem;">🏋️</div>
                  <div style="font-weight:700; font-size:0.84rem; color:#e2e8f0;">Fuerza</div>
                  <div style="font-size:0.76rem; color:var(--dim-M);">\(F = ma \;\; [MLT^{-2}]\)</div>
                </div>
                <div class="triad-pill">
                  <div style="font-size:1.3rem;">🧊</div>
                  <div style="font-weight:700; font-size:0.84rem; color:#e2e8f0;">Densidad</div>
                  <div style="font-size:0.76rem; color:var(--dim-T);">\(\rho = \frac{m}{V} \;\; [ML^{-3}]\)</div>
                </div>
              </div>
            </div>
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 4: MAGNITUDES FUNDAMENTALES DEL SI
    # =========================================================================
    {
        "id": 4,
        "title": "Magnitudes Fundamentales del SI",
        "kicker": "Sistema Internacional de Unidades",
        "subtitle": "Siete pilares independientes con los cuales se construyen todas las magnitudes físicas.",
        "html": r"""
        <div style="display:flex; flex-direction:column; gap:14px; flex:1;">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
            <div class="tab-bar">
              <button class="tab-btn active" id="s4-btn-all" onclick="setS4Filter('all')">Ver las 7 del SI</button>
              <button class="tab-btn" id="s4-btn-mech" onclick="setS4Filter('mech')">⚙️ Destacar Mecánica (\(M, L, T\))</button>
            </div>
            <div style="font-size:0.82rem; color:var(--text-muted);">Haz clic en cualquier magnitud para explorar su ejemplo físico</div>
          </div>

          <div class="si-grid" id="s4-grid">
            <div class="si-card selected" data-mech="1" onclick="selectSI(0, this)" style="border-color:rgba(0,229,255,0.45);">
              <div class="si-symbol-circle" style="color:var(--dim-L); background:rgba(0,229,255,0.1);">\(L\)</div>
              <div style="font-weight:700; font-size:0.85rem;">Longitud</div>
              <div style="font-size:0.76rem; color:var(--text-muted);">metro (\(\text{m}\))</div>
            </div>
            <div class="si-card" data-mech="1" onclick="selectSI(1, this)" style="border-color:rgba(255,82,82,0.45);">
              <div class="si-symbol-circle" style="color:var(--dim-M); background:rgba(255,82,82,0.1);">\(M\)</div>
              <div style="font-weight:700; font-size:0.85rem;">Masa</div>
              <div style="font-size:0.76rem; color:var(--text-muted);">kilogramo (\(\text{kg}\))</div>
            </div>
            <div class="si-card" data-mech="1" onclick="selectSI(2, this)" style="border-color:rgba(255,214,0,0.45);">
              <div class="si-symbol-circle" style="color:var(--dim-T); background:rgba(255,214,0,0.1);">\(T\)</div>
              <div style="font-weight:700; font-size:0.85rem;">Tiempo</div>
              <div style="font-size:0.76rem; color:var(--text-muted);">segundo (\(\text{s}\))</div>
            </div>
            <div class="si-card" data-mech="0" onclick="selectSI(3, this)" style="border-color:rgba(167,139,250,0.38);">
              <div class="si-symbol-circle" style="color:var(--dim-I); background:rgba(167,139,250,0.1);">\(I\)</div>
              <div style="font-weight:700; font-size:0.85rem;">Corriente eléc.</div>
              <div style="font-size:0.76rem; color:var(--text-muted);">amperio (\(\text{A}\))</div>
            </div>
            <div class="si-card" data-mech="0" onclick="selectSI(4, this)" style="border-color:rgba(255,145,0,0.38);">
              <div class="si-symbol-circle" style="color:var(--dim-Theta); background:rgba(255,145,0,0.1);">\(\Theta\)</div>
              <div style="font-weight:700; font-size:0.85rem;">Temperatura</div>
              <div style="font-size:0.76rem; color:var(--text-muted);">kelvin (\(\text{K}\))</div>
            </div>
            <div class="si-card" data-mech="0" onclick="selectSI(5, this)" style="border-color:rgba(0,230,118,0.38);">
              <div class="si-symbol-circle" style="color:var(--dim-N); background:rgba(0,230,118,0.1);">\(N\)</div>
              <div style="font-weight:700; font-size:0.85rem;">Cant. sustancia</div>
              <div style="font-size:0.76rem; color:var(--text-muted);">mol (\(\text{mol}\))</div>
            </div>
            <div class="si-card" data-mech="0" onclick="selectSI(6, this)" style="border-color:rgba(255,64,129,0.38);">
              <div class="si-symbol-circle" style="color:var(--dim-J); background:rgba(255,64,129,0.1);">\(J\)</div>
              <div style="font-weight:700; font-size:0.85rem;">Int. luminosa</div>
              <div style="font-size:0.76rem; color:var(--text-muted);">candela (\(\text{cd}\))</div>
            </div>
          </div>

          <div class="grid-2" style="flex:0 1 auto;">
            <div class="card card-accent" id="s4-detail">
              <div class="card-title" style="color:var(--dim-L);">📏 Longitud — Dimensión \(L\) · Unidad SI: metro (\(\text{m}\))</div>
              <p class="card-text">Mide la distancia entre dos puntos en el espacio. Ejemplos: la altura de una persona (\(1{,}75\,\text{m}\)) o el radio de la Tierra (\(6{,}37\times 10^6\,\text{m}\)).</p>
            </div>
            <div class="callout ok" style="align-items:center;">
              <span style="font-size:1.5rem;">⚙️</span>
              <div>
                <strong>Enfoque en Mecánica:</strong> En cinemática, dinámica, trabajo y energía trabajamos casi exclusivamente con tres dimensiones fundamentales: <span class="dim-badge dim-M">\(M\)</span> <span class="dim-badge dim-L">\(L\)</span> <span class="dim-badge dim-T">\(T\)</span>.
              </div>
            </div>
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 5: MAGNITUDES DERIVADAS
    # =========================================================================
    {
        "id": 5,
        "title": "Magnitudes Derivadas",
        "kicker": "Construcción dimensional paso a paso",
        "subtitle": "Nacen al relacionar magnitudes fundamentales mediante leyes y definiciones físicas.",
        "html": r"""
        <div class="grid-2">
          <div class="card card-accent">
            <div class="card-title">🧩 Selecciona una magnitud derivada</div>
            <div class="tab-bar" id="s5-tabs">
              <button class="tab-btn active" onclick="selectS5Derived('v', this)">Velocidad</button>
              <button class="tab-btn" onclick="selectS5Derived('a', this)">Aceleración</button>
              <button class="tab-btn" onclick="selectS5Derived('F', this)">Fuerza</button>
              <button class="tab-btn" onclick="selectS5Derived('W', this)">Trabajo</button>
              <button class="tab-btn" onclick="selectS5Derived('rho', this)">Densidad</button>
            </div>

            <div id="s5-derivation" style="display:flex; flex-direction:column; gap:10px; margin-top:6px;">
              <!-- Se actualiza dinámicamente -->
            </div>

            <div class="step-controls" style="margin-top:auto;">
              <button class="btn-ui primary" onclick="nextS5Step()">Revelar siguiente paso →</button>
              <button class="btn-ui" onclick="resetS5Steps()">↺ Reiniciar pasos</button>
            </div>
          </div>

          <div class="diagram-box">
            <svg id="s5-svg" viewBox="0 0 420 295" width="100%" style="max-width:440px;">
              <!-- Árbol visual dinámico de construcción dimensional -->
            </svg>
            <div class="diagram-caption" id="s5-caption">
              Construcción modular: cada bloque de dimensión fundamental aporta su exponente a la magnitud derivada.
            </div>
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 6: ECUACIÓN DIMENSIONAL
    # =========================================================================
    {
        "id": 6,
        "title": "Ecuación Dimensional",
        "kicker": "Representación mediante potencias",
        "subtitle": "Expresa una magnitud física en función de potencias de las dimensiones fundamentales.",
        "html": r"""
        <div class="grid-2">
          <div class="card card-accent">
            <div class="card-title">📐 Forma general en Mecánica</div>
            <p class="card-text">Para cualquier magnitud mecánica \(X\), su ecuación dimensional tiene la estructura:</p>
            <div class="eq-box">
              \[
                [X] = {\color{#FF5252}M}^a \, {\color{#00E5FF}L}^b \, {\color{#FFD600}T}^c
              \]
            </div>
            <p class="card-text">Los exponentes \(a, b, c\) indican cuántas veces interviene cada dimensión fundamental. Veamos la <strong>Fuerza (\(F = ma\))</strong>:</p>

            <div id="s6-steps" style="display:flex; flex-direction:column; gap:8px;">
              <div class="eq-box step-item revealed" id="s6-step-1">
                <strong>Paso 1:</strong> Partimos de la segunda ley de Newton: \(F = m \cdot a\)
              </div>
              <div class="eq-box step-item" id="s6-step-2">
                <strong>Paso 2:</strong> Sustituimos \([m] = {\color{#FF5252}M}\) y \([a] = {\color{#00E5FF}L}{\color{#FFD600}T}^{-2}\): \([F] = {\color{#FF5252}M}({\color{#00E5FF}L}{\color{#FFD600}T}^{-2})\)
              </div>
              <div class="eq-box ok step-item" id="s6-step-3">
                <strong>Resultado:</strong> \(\boxed{[F] = {\color{#FF5252}M}^1{\color{#00E5FF}L}^1{\color{#FFD600}T}^{-2} = MLT^{-2}}\)
              </div>
            </div>

            <div class="step-controls" style="margin-top:auto;">
              <button class="btn-ui primary" onclick="advanceS6()">▶ Siguiente paso</button>
              <button class="btn-ui" onclick="playS6Auto()">⚡ Animar secuencia</button>
              <button class="btn-ui" onclick="resetS6()">↺ Reiniciar</button>
            </div>
          </div>

          <div class="diagram-box">
            <svg id="s6-svg" viewBox="0 0 400 295" width="100%" style="max-width:420px;">
              <!-- Medidor animado de exponentes a, b, c -->
            </svg>
            <div class="diagram-caption">
              Nota: Un exponente negativo (\(T^{-2}\)) significa que la dimensión está dividiendo en la fórmula original (\(1/s^2\)).
            </div>
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 7: PRINCIPIO DE HOMOGENEIDAD DIMENSIONAL
    # =========================================================================
    {
        "id": 7,
        "title": "Principio de Homogeneidad Dimensional",
        "kicker": "Regla de oro de las ecuaciones físicas",
        "subtitle": "En toda ecuación física correcta, todos los términos que se suman o restan deben tener exactamente las mismas dimensiones.",
        "html": r"""
        <div class="grid-2">
          <div class="card card-accent">
            <div class="tab-bar">
              <button class="tab-btn active" id="s7-btn-ok" onclick="setS7Mode('ok')">✅ Ecuación correcta</button>
              <button class="tab-btn" id="s7-btn-bad" onclick="setS7Mode('bad')">❌ Ecuación incorrecta</button>
            </div>

            <div id="s7-content" style="display:flex; flex-direction:column; gap:9px; margin-top:4px;">
              <!-- Renderizado inicial y dinámico -->
            </div>
          </div>

          <div class="diagram-box">
            <svg id="s7-svg" viewBox="0 0 420 295" width="100%" style="max-width:440px;">
              <!-- Balanza dimensional interactiva -->
            </svg>
            <div class="diagram-caption" id="s7-caption">
              Si los platillos de la balanza dimensional coinciden, la suma física es válida; si difieren, la ecuación es imposible.
            </div>
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 8: PROPIEDADES DEL ANÁLISIS DIMENSIONAL
    # =========================================================================
    {
        "id": 8,
        "title": "Propiedades del Análisis Dimensional",
        "kicker": "Reglas operatorias esenciales",
        "subtitle": "Cinco propiedades que permiten simplificar y evaluar cualquier expresión física.",
        "html": r"""
        <div class="grid-2">
          <div class="card card-accent">
            <div class="card-title">📋 Selecciona una propiedad</div>
            <div style="display:flex; flex-direction:column; gap:8px;" id="s8-list">
              <button class="tab-btn active" style="text-align:left;" onclick="selectS8Prop(0, this)">
                1. Suma y resta homogénea: \([A \pm B] = [A] = [B]\)
              </button>
              <button class="tab-btn" style="text-align:left;" onclick="selectS8Prop(1, this)">
                2. Argumentos de funciones (\(\sin, \cos, \exp, \ln\)) son adimensionales
              </button>
              <button class="tab-btn" style="text-align:left;" onclick="selectS8Prop(2, this)">
                3. Números puros y constantes numéricas no tienen dimensiones
              </button>
              <button class="tab-btn" style="text-align:left;" onclick="selectS8Prop(3, this)">
                4. Los exponentes de las potencias son adimensionales
              </button>
              <button class="tab-btn" style="text-align:left;" onclick="selectS8Prop(4, this)">
                5. Permiten verificar la coherencia de las relaciones físicas
              </button>
            </div>
          </div>

          <div class="card" id="s8-detail-card" style="justify-content:space-between; border-color: rgba(56,189,248,0.3);">
            <!-- Panel visual y ejemplo de la propiedad seleccionada -->
          </div>
        </div>
        """
    }
]
