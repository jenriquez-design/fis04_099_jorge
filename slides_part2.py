# -*- coding: utf-8 -*-
"""
Diapositivas 9 a 15 de la presentación interactiva: Análisis Dimensional.
"""

SLIDES_9_TO_15 = [
    # =========================================================================
    # DIAPOSITIVA 9: DETERMINACIÓN DE DIMENSIONES DE CONSTANTES FÍSICAS
    # =========================================================================
    {
        "id": 9,
        "title": "Dimensiones de Constantes Físicas",
        "kicker": "Constantes con dimensión vs. adimensionales",
        "subtitle": "No todas las constantes son números puros: muchas poseen dimensiones necesarias para equilibrar las leyes físicas.",
        "html": r"""
        <div class="grid-2">
          <div class="card card-accent">
            <div class="tab-bar">
              <button class="tab-btn active" id="s9-tab-g" onclick="selectS9Const('G')">🌌 Gravitación Universal (\(G\))</button>
              <button class="tab-btn" id="s9-tab-k" onclick="selectS9Const('k')">🌀 Ley de Hooke (\(k\))</button>
            </div>

            <div id="s9-derivation" style="display:flex; flex-direction:column; gap:8px; margin-top:4px;">
              <!-- Actualizado por JS -->
            </div>

            <div class="callout warn" style="margin-top:auto;">
              <span>💡</span>
              <div>
                <strong>¿Por qué no todas son adimensionales?</strong> Una constante matemática (\(\pi\), \(2\)) compara cantidades de igual naturaleza; una <strong>constante física</strong> (\(G\), \(k\)) conecta magnitudes de distinta naturaleza (masa y distancia con fuerza), por lo que requiere unidades propias.
              </div>
            </div>
          </div>

          <div class="diagram-box">
            <svg id="s9-svg" viewBox="0 0 420 295" width="100%" style="max-width:440px;">
              <!-- Diagrama dinámico de Gravitación o Resorte de Hooke -->
            </svg>
            <div class="diagram-caption" id="s9-caption">
              Interacción gravitacional entre dos masas \(m_1\) y \(m_2\) separadas por una distancia \(r\).
            </div>
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 10: APLICACIONES DEL ANÁLISIS DIMENSIONAL
    # =========================================================================
    {
        "id": 10,
        "title": "Aplicaciones del Análisis Dimensional",
        "kicker": "¿Para qué sirve en la práctica?",
        "subtitle": "Cinco usos fundamentales en la resolución de problemas científicos e ingenieriles.",
        "html": r"""
        <div style="display:flex; flex-direction:column; gap:12px; flex:1;">
          <div class="grid-3" style="grid-template-columns: repeat(5, 1fr); gap:10px;" id="s10-cards">
            <button class="si-card selected" onclick="selectS10App(0, this)">
              <div style="font-size:1.5rem;">✅</div>
              <div style="font-weight:700; font-size:0.82rem;">1. Verificar coherencia</div>
              <div style="font-size:0.74rem; color:var(--text-muted);">Validar ecuaciones</div>
            </button>
            <button class="si-card" onclick="selectS10App(1, this)">
              <div style="font-size:1.5rem;">🧪</div>
              <div style="font-weight:700; font-size:0.82rem;">2. Hallar constantes</div>
              <div style="font-size:0.74rem; color:var(--text-muted);">Dimensiones de \(G, k, C\)</div>
            </button>
            <button class="si-card" onclick="selectS10App(2, this)">
              <div style="font-size:1.5rem;">🔗</div>
              <div style="font-weight:700; font-size:0.82rem;">3. Deducir leyes</div>
              <div style="font-size:0.74rem; color:var(--text-muted);">Método de Rayleigh</div>
            </button>
            <button class="si-card" onclick="selectS10App(3, this)">
              <div style="font-size:1.5rem;">🔄</div>
              <div style="font-weight:700; font-size:0.82rem;">4. Convertir unidades</div>
              <div style="font-size:0.74rem; color:var(--text-muted);">Equivalencias en el SI</div>
            </button>
            <button class="si-card" onclick="selectS10App(4, this)">
              <div style="font-size:1.5rem;">🚨</div>
              <div style="font-weight:700; font-size:0.82rem;">5. Detectar errores</div>
              <div style="font-size:0.74rem; color:var(--text-muted);">Despejes defectuosos</div>
            </button>
          </div>

          <div class="card card-accent" id="s10-detail" style="flex:1; justify-content:center;">
            <!-- Detalle interactivo de la aplicación seleccionada -->
          </div>

          <div class="callout warn">
            <span>⚠️</span>
            <div>
              <strong>Alcance real:</strong> El análisis dimensional es una brújula poderosa, pero <strong>no permite por sí solo</strong> hallar los coeficientes numéricos de las constantes adimensionales ni demostrar de forma absoluta que una ecuación sea físicamente verdadera.
            </div>
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 11: MÉTODO DE RAYLEIGH
    # =========================================================================
    {
        "id": 11,
        "title": "Método de Rayleigh",
        "kicker": "Deducción de relaciones funcionales",
        "subtitle": "Cómo descubrir la estructura matemática de un fenómeno físico a partir de sus variables relevantes.",
        "html": r"""
        <div class="grid-2">
          <div class="card card-accent">
            <div class="card-title">🕰️ Ejemplo clásico: El péndulo simple</div>
            <p class="card-text">Experimentalmente, el período \(T_p\) depende de la longitud \(l\) y la gravedad \(g\). Proponemos:</p>
            <div class="eq-box">
              \[
                T_p = k \, l^a \, g^b \qquad ([k] = 1)
              \]
            </div>

            <div id="s11-steps" style="display:flex; flex-direction:column; gap:7px; font-size:0.88rem;">
              <div class="eq-box step-item revealed" id="s11-s1">
                <strong>1. Sustituir dimensiones:</strong> \({\color{#FFD600}T} = {\color{#00E5FF}L}^a ({\color{#00E5FF}L}{\color{#FFD600}T}^{-2})^b = {\color{#00E5FF}L}^{a+b}{\color{#FFD600}T}^{-2b}\)
              </div>
              <div class="eq-box step-item" id="s11-s2">
                <strong>2. Igualar exponentes:</strong> \(\begin{cases} a + b = 0 & (\text{para } L) \\ -2b = 1 & (\text{para } T) \end{cases}\)
              </div>
              <div class="eq-box step-item" id="s11-s3">
                <strong>3. Resolver sistema:</strong> \(b = -\frac{1}{2} \implies a = \frac{1}{2}\)
              </div>
              <div class="eq-box ok step-item" id="s11-s4">
                <strong>4. Ley deducida:</strong> \(\boxed{T_p = k\sqrt{\frac{l}{g}}}\) &nbsp;(la teoría física da \(k = 2\pi\))
              </div>
            </div>

            <div class="step-controls" style="margin-top:auto;">
              <button class="btn-ui primary" onclick="advanceS11()">▶ Siguiente paso</button>
              <button class="btn-ui" onclick="resetS11()">↺ Reiniciar</button>
            </div>
          </div>

          <div class="diagram-box" style="justify-content:space-between;">
            <svg id="s11-svg" viewBox="0 0 380 235" width="100%" style="max-width:400px;">
              <!-- Péndulo animado en tiempo real -->
              <line x1="80" y1="20" x2="300" y2="20" stroke="#475569" stroke-width="5" stroke-linecap="round"/>
              <circle cx="190" cy="20" r="4" fill="#38bdf8"/>
              <g id="s11-pendulum-arm">
                <line id="s11-rod" x1="190" y1="20" x2="190" y2="155" stroke="#00E5FF" stroke-width="2.5"/>
                <circle id="s11-bob" cx="190" cy="155" r="15" fill="#FF5252" stroke="#ffd600" stroke-width="2"/>
                <text id="s11-bob-txt" x="190" y="159" text-anchor="middle" fill="#fff" font-size="10" font-weight="800">m</text>
              </g>
              <!-- Vector gravedad g -->
              <line x1="320" y1="70" x2="320" y2="130" stroke="#FFD600" stroke-width="2.5"/>
              <polygon points="320,138 315,128 325,128" fill="#FFD600"/>
              <text x="334" y="106" fill="#FFD600" font-size="12" font-weight="800">g</text>
            </svg>

            <div style="width:100%; background:rgba(2,6,23,0.75); border:1px solid rgba(56,189,248,0.24); border-radius:10px; padding:10px 14px;">
              <div style="display:flex; justify-content:space-between; font-size:0.84rem; margin-bottom:6px;">
                <span>Longitud del péndulo \(l\): <strong id="s11-len-val" style="color:var(--dim-L);">1.0 m</strong></span>
                <span>Período \(T_p = 2\pi\sqrt{l/g}\): <strong id="s11-t-val" style="color:var(--dim-T);">2.01 s</strong></span>
              </div>
              <input type="range" id="s11-slider" min="0.4" max="3.6" step="0.1" value="1.0" oninput="updatePendulumLength(this.value)" style="width:100%; accent-color:#00E5FF; cursor:pointer;">
            </div>
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 12: LIMITACIONES DEL ANÁLISIS DIMENSIONAL
    # =========================================================================
    {
        "id": 12,
        "title": "Limitaciones del Análisis Dimensional",
        "kicker": "Pensamiento crítico en Física",
        "subtitle": "Reconocer qué NO puede hacer el análisis dimensional evita errores de interpretación.",
        "html": r"""
        <div style="display:flex; flex-direction:column; gap:14px; flex:1;">
          <div class="grid-2-eq" style="flex:1;">
            <div class="card" style="border-color: rgba(245,158,11,0.35);">
              <div class="card-title" style="color:var(--warn);">1️⃣ No determina constantes adimensionales</div>
              <p class="card-text">El método deduce la forma \(E_c = k\,m v^2\), pero <strong>no puede saber</strong> que \(k = \frac{1}{2}\).</p>
              <div class="eq-box warn">
                \([mv^2] = [\frac{1}{2}mv^2] = [2\pi mv^2] = ML^2T^{-2}\)
              </div>
            </div>

            <div class="card" style="border-color: rgba(245,158,11,0.35);">
              <div class="card-title" style="color:var(--warn);">2️⃣ No garantiza que la relación sea única</div>
              <p class="card-text">Varias combinaciones físicas distintas pueden compartir exactamente la misma dimensión.</p>
              <div class="eq-box warn">
                \([v_0 t] = L \quad \text{y} \quad [v_0 t + \frac{1}{2}at^2] = L\)
              </div>
            </div>

            <div class="card" style="border-color: rgba(239,68,68,0.35);">
              <div class="card-title" style="color:#fca5a5;">3️⃣ Homogénea \(\neq\) Físicamente correcta</div>
              <p class="card-text">Una ecuación puede cuadrar perfectamente en dimensiones y aun así ser falsa por un error físico o numérico.</p>
              <div class="eq-box err">
                \(E_c = 5\,m v^2 \;\; \text{es homogénea, pero ¡incorrecta!}\)
              </div>
            </div>

            <div class="card" style="border-color: rgba(167,139,250,0.35);">
              <div class="card-title" style="color:var(--dim-I);">4️⃣ Invisible ante funciones adimensionales</div>
              <p class="card-text">No detecta factores como \(\sin\theta\), \(\cos(\omega t)\) o \(e^{-t/\tau}\), porque todos tienen dimensión \(1\).</p>
              <div class="eq-box">
                \(x = A\sin(\omega t) \;\implies\; [\sin(\omega t)] = 1\)
              </div>
            </div>
          </div>

          <div class="callout">
            <span>🧭</span>
            <div>
              <strong>Conclusión metodológica:</strong> El análisis dimensional es una condición <em>necesaria</em>, pero no <em>suficiente</em>, para validar una ley física. Siempre se complementa con la teoría y el experimento.
            </div>
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 13: EJEMPLOS RESUELTOS
    # =========================================================================
    {
        "id": 13,
        "title": "Ejemplos Resueltos",
        "kicker": "Práctica guiada con dificultad progresiva",
        "subtitle": "Resuelve paso a paso verificando cada transformación dimensional.",
        "html": r"""
        <div style="display:flex; flex-direction:column; gap:14px; flex:1;">
          <div class="tab-bar" id="s13-tabs">
            <button class="tab-btn active" onclick="selectS13Ex(0, this)">Ejercicio 1 · Energía cinética (Básico)</button>
            <button class="tab-btn" onclick="selectS13Ex(1, this)">Ejercicio 2 · Homogeneidad (Intermedio)</button>
            <button class="tab-btn" onclick="selectS13Ex(2, this)">Ejercicio 3 · Constante viscosa \(C\) (Avanzado)</button>
          </div>

          <div class="grid-2" style="flex:1;">
            <div class="card card-accent" id="s13-problem-card">
              <!-- Enunciado y pasos progresivos -->
            </div>

            <div class="card" id="s13-summary-card" style="justify-content:space-between;">
              <!-- Resumen conceptual y clave del ejercicio -->
            </div>
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 14: ERRORES FRECUENTES
    # =========================================================================
    {
        "id": 14,
        "title": "Errores Frecuentes",
        "kicker": "Prevención de fallos típicos en exámenes",
        "subtitle": "Haz clic en cada error común para revelar su diagnóstico y la forma correcta de razonar.",
        "html": r"""
        <div style="display:flex; flex-direction:column; gap:12px; flex:1;">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
            <span style="font-size:0.86rem; color:var(--text-muted);">Haz clic sobre una tarjeta para alternar entre el <strong>Error común</strong> y la <strong>Corrección</strong>.</span>
            <div class="step-controls">
              <button class="btn-ui primary" onclick="toggleAllErrors(true)">👁️ Ver todas las correcciones</button>
              <button class="btn-ui" onclick="toggleAllErrors(false)">↺ Ocultar correcciones</button>
            </div>
          </div>

          <div class="grid-3" id="s14-grid" style="flex:1;">
            <!-- 6 tarjetas generadas por JS o aquí directamente -->
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 15: MAPA CONCEPTUAL Y RESUMEN
    # =========================================================================
    {
        "id": 15,
        "title": "Mapa Conceptual y Resumen",
        "kicker": "Síntesis integradora de la unidad",
        "subtitle": "Haz clic en cualquier nodo de la ruta conceptual para repasar la idea clave o navegar a su diapositiva.",
        "html": r"""
        <div class="grid-2">
          <div class="card card-accent" style="justify-content:space-between;">
            <div class="card-title">🗺️ Ruta Conceptual Interactiva</div>
            <svg viewBox="0 0 460 220" width="100%" style="background:rgba(2,6,23,0.55); border-radius:12px; border:1px solid rgba(56,189,248,0.2);">
              <!-- Conectores -->
              <g stroke="#38bdf8" stroke-width="2" fill="none" opacity="0.65">
                <line x1="82" y1="45" x2="178" y2="45"/>
                <line x1="258" y1="45" x2="352" y2="45"/>
                <line x1="395" y1="68" x2="395" y2="112"/>
                <line x1="352" y1="135" x2="258" y2="135"/>
                <line x1="178" y1="135" x2="82" y2="135"/>
                <line x1="82" y1="158" x2="178" y2="188"/>
                <line x1="258" y1="188" x2="352" y2="188"/>
              </g>
              <!-- Nodos clicables -->
              <g style="cursor:pointer;" onclick="selectConceptNode(0)">
                <rect x="14" y="22" width="112" height="44" rx="8" fill="#0f1e40" stroke="#00E5FF" stroke-width="1.8"/>
                <text x="70" y="42" text-anchor="middle" fill="#fff" font-size="10.5" font-weight="700">1. Magnitudes</text>
                <text x="70" y="56" text-anchor="middle" fill="#00E5FF" font-size="9.5">Físicas</text>
              </g>
              <g style="cursor:pointer;" onclick="selectConceptNode(1)">
                <rect x="158" y="22" width="124" height="44" rx="8" fill="#0f1e40" stroke="#FF5252" stroke-width="1.8"/>
                <text x="220" y="42" text-anchor="middle" fill="#fff" font-size="10.5" font-weight="700">2. Fundamentales</text>
                <text x="220" y="56" text-anchor="middle" fill="#FF5252" font-size="9.5">y Derivadas</text>
              </g>
              <g style="cursor:pointer;" onclick="selectConceptNode(2)">
                <rect x="330" y="22" width="116" height="44" rx="8" fill="#0f1e40" stroke="#FFD600" stroke-width="1.8"/>
                <text x="388" y="42" text-anchor="middle" fill="#fff" font-size="10.5" font-weight="700">3. Dimensiones</text>
                <text x="388" y="56" text-anchor="middle" fill="#FFD600" font-size="9.5">M, L, T ...</text>
              </g>
              <g style="cursor:pointer;" onclick="selectConceptNode(3)">
                <rect x="320" y="112" width="126" height="44" rx="8" fill="#0f1e40" stroke="#A78BFA" stroke-width="1.8"/>
                <text x="383" y="132" text-anchor="middle" fill="#fff" font-size="10.5" font-weight="700">4. Ecuaciones</text>
                <text x="383" y="146" text-anchor="middle" fill="#A78BFA" font-size="9.5">Dimensionales</text>
              </g>
              <g style="cursor:pointer;" onclick="selectConceptNode(4)">
                <rect x="158" y="112" width="126" height="44" rx="8" fill="#0f1e40" stroke="#00E676" stroke-width="1.8"/>
                <text x="221" y="132" text-anchor="middle" fill="#fff" font-size="10.5" font-weight="700">5. Principio de</text>
                <text x="221" y="146" text-anchor="middle" fill="#00E676" font-size="9.5">Homogeneidad</text>
              </g>
              <g style="cursor:pointer;" onclick="selectConceptNode(5)">
                <rect x="14" y="112" width="116" height="44" rx="8" fill="#0f1e40" stroke="#38bdf8" stroke-width="1.8"/>
                <text x="72" y="132" text-anchor="middle" fill="#fff" font-size="10.5" font-weight="700">6. Aplicaciones</text>
                <text x="72" y="146" text-anchor="middle" fill="#38bdf8" font-size="9.5">y Rayleigh</text>
              </g>
              <g style="cursor:pointer;" onclick="selectConceptNode(6)">
                <rect x="168" y="168" width="176" height="42" rx="8" fill="#1e1b4b" stroke="#FF9100" stroke-width="1.8"/>
                <text x="256" y="187" text-anchor="middle" fill="#fff" font-size="10.5" font-weight="700">7. Limitaciones</text>
                <text x="256" y="201" text-anchor="middle" fill="#FF9100" font-size="9.5">Criterio físico necesario</text>
              </g>
            </svg>

            <div class="callout" id="s15-node-detail">
              <span>🧭</span>
              <div><strong>Magnitudes físicas:</strong> Propiedades medibles expresadas con número y unidad. <button class="btn-ui" style="padding:2px 8px; margin-left:6px;" onclick="goToSlide(3)">Ir a Diap. 3</button></div>
            </div>
          </div>

          <div class="card">
            <div class="card-title">📊 Tabla Resumen de Mecánica (SI)</div>
            <table class="sci-table">
              <thead>
                <tr>
                  <th>Magnitud</th>
                  <th>Relación base</th>
                  <th>Dimensión</th>
                  <th>Unidad SI</th>
                </tr>
              </thead>
              <tbody>
                <tr><td>Área (\(A\))</td><td>\(l \cdot l\)</td><td><span class="dim-badge dim-L">\(L^2\)</span></td><td>\(\text{m}^2\)</td></tr>
                <tr><td>Volumen (\(V\))</td><td>\(l^3\)</td><td><span class="dim-badge dim-L">\(L^3\)</span></td><td>\(\text{m}^3\)</td></tr>
                <tr><td>Velocidad (\(v\))</td><td>\(d / t\)</td><td>\(LT^{-1}\)</td><td>\(\text{m/s}\)</td></tr>
                <tr><td>Aceleración (\(a\))</td><td>\(\Delta v / t\)</td><td>\(LT^{-2}\)</td><td>\(\text{m/s}^2\)</td></tr>
                <tr><td>Fuerza (\(F\))</td><td>\(m \cdot a\)</td><td>\(MLT^{-2}\)</td><td>\(\text{N}\)</td></tr>
                <tr><td>Trabajo / Energía (\(W, E\))</td><td>\(F \cdot d\)</td><td>\(ML^2T^{-2}\)</td><td>\(\text{J}\)</td></tr>
                <tr><td>Potencia (\(P\))</td><td>\(W / t\)</td><td>\(ML^2T^{-3}\)</td><td>\(\text{W}\)</td></tr>
                <tr><td>Densidad (\(\rho\))</td><td>\(m / V\)</td><td>\(ML^{-3}\)</td><td>\(\text{kg/m}^3\)</td></tr>
                <tr><td>Presión (\(p\))</td><td>\(F / A\)</td><td>\(ML^{-1}T^{-2}\)</td><td>\(\text{Pa}\)</td></tr>
              </tbody>
            </table>
          </div>
        </div>
        """
    }
]
