# -*- coding: utf-8 -*-
"""
Diapositivas 16 y 17 de la presentación interactiva: Análisis Dimensional.
Incluye la evaluación interactiva de 10 preguntas y el desafío final integrador.
"""

SLIDES_16_TO_17 = [
    # =========================================================================
    # DIAPOSITIVA 16: EVALUACIÓN INTERACTIVA
    # =========================================================================
    {
        "id": 16,
        "title": "Evaluación Interactiva",
        "kicker": "Comprueba tu dominio · 10 preguntas",
        "subtitle": "Responde cada ítem y recibe retroalimentación inmediata sobre la opción correcta y los errores de las incorrectas.",
        "html": r"""
        <div style="display:flex; flex-direction:column; gap:12px; flex:1;">
          <!-- Barra de progreso y estado del cuestionario -->
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; background:rgba(15,26,52,0.85); padding:10px 14px; border-radius:12px; border:1px solid rgba(56,189,248,0.22);">
            <div class="quiz-pills" id="quiz-pills">
              <!-- Botones 1..10 generados por JS -->
            </div>
            <div style="display:flex; align-items:center; gap:12px;">
              <span style="font-size:0.86rem; color:var(--text-soft);">Puntuación: <strong id="quiz-score" style="color:var(--ok);">0 / 10</strong></span>
              <button class="btn-ui" onclick="resetQuiz()">↺ Repetir cuestionario</button>
            </div>
          </div>

          <!-- Contenedor de pregunta activa o resumen final -->
          <div class="card card-accent" id="quiz-stage" style="flex:1; justify-content:space-between;">
            <!-- Renderizado dinámico por JS -->
          </div>
        </div>
        """
    },

    # =========================================================================
    # DIAPOSITIVA 17: DESAFÍO FINAL
    # =========================================================================
    {
        "id": 17,
        "title": "Desafío Final Integrador",
        "kicker": "Pensamiento físico en acción",
        "subtitle": "Aplica el método de Rayleigh para poner a prueba una hipótesis física.",
        "html": r"""
        <div class="grid-2">
          <div class="card card-accent">
            <div class="card-title">🧠 Problema integrador</div>
            <p class="card-text">
              Un estudiante propone que el período \(T\) de un péndulo físico simple depende de su <strong>masa \(m\)</strong>, su <strong>longitud \(l\)</strong> y la <strong>aceleración de la gravedad \(g\)</strong>:
            </p>
            <div class="eq-box">
              \[
                T = k \, m^a \, l^b \, g^c \qquad ([k] = 1)
              \]
            </div>
            <p class="card-text">Determina \(a, b, c\) paso a paso e interpreta qué revela el resultado:</p>

            <div id="s17-steps" style="display:flex; flex-direction:column; gap:7px; font-size:0.88rem;">
              <div class="eq-box step-item revealed" id="s17-s1">
                <strong>Paso 1:</strong> Sustituimos dimensiones: \({\color{#FFD600}T} = {\color{#FF5252}M}^a \, {\color{#00E5FF}L}^b ({\color{#00E5FF}L}{\color{#FFD600}T}^{-2})^c = {\color{#FF5252}M}^a \, {\color{#00E5FF}L}^{b+c} \, {\color{#FFD600}T}^{-2c}\)
              </div>
              <div class="eq-box step-item" id="s17-s2">
                <strong>Paso 2:</strong> Igualamos exponentes en \(M^0 L^0 T^1\): \(\; a = 0, \quad b + c = 0, \quad -2c = 1\)
              </div>
              <div class="eq-box step-item" id="s17-s3">
                <strong>Paso 3:</strong> Resolvemos: \(\; a = 0, \quad b = \frac{1}{2}, \quad c = -\frac{1}{2} \implies \boxed{T = k\,m^0\sqrt{\frac{l}{g}} = k\sqrt{\frac{l}{g}}}\)
              </div>
              <div class="callout ok step-item" id="s17-s4">
                <span>🔬</span>
                <div>
                  <strong>Lectura física crítica:</strong> Como \(a = 0\), la masa \(m\) desaparece (\(m^0 = 1\)). ¡El análisis dimensional refuta la hipótesis inicial y demuestra que el período <strong>no depende de la masa</strong>!
                </div>
              </div>
            </div>

            <div class="step-controls" style="margin-top:auto;">
              <button class="btn-ui primary" onclick="advanceS17()">▶ Revelar siguiente paso</button>
              <button class="btn-ui" onclick="resetS17()">↺ Reiniciar desafío</button>
            </div>
          </div>

          <div class="diagram-box" style="justify-content:space-between; padding:18px;">
            <svg viewBox="0 0 380 205" width="100%" style="max-width:400px;">
              <!-- Comparación de dos péndulos de distinta masa pero igual longitud -->
              <line x1="40" y1="18" x2="340" y2="18" stroke="#475569" stroke-width="5" stroke-linecap="round"/>
              <!-- Péndulo A: masa pequeña -->
              <g id="s17-pend-a">
                <line x1="120" y1="18" x2="120" y2="145" stroke="#00E5FF" stroke-width="2.2"/>
                <circle cx="120" cy="145" r="10" fill="#FF5252" stroke="#ffd600" stroke-width="1.5"/>
                <text x="120" y="176" text-anchor="middle" fill="#cbd5e1" font-size="11" font-weight="700">m₁ = 0.2 kg</text>
              </g>
              <!-- Péndulo B: masa grande -->
              <g id="s17-pend-b">
                <line x1="260" y1="18" x2="260" y2="145" stroke="#00E5FF" stroke-width="2.2"/>
                <circle cx="260" cy="145" r="20" fill="#FF5252" stroke="#ffd600" stroke-width="1.5"/>
                <text x="260" y="182" text-anchor="middle" fill="#cbd5e1" font-size="11" font-weight="700">m₂ = 2.0 kg</text>
              </g>
              <text x="190" y="90" text-anchor="middle" fill="#FFD600" font-size="12" font-weight="800">Igual l ⇒ Igual T</text>
            </svg>

            <div style="width:100%; background:linear-gradient(135deg, rgba(0,229,255,0.14), rgba(129,140,248,0.18)); border:1px solid rgba(56,189,248,0.45); border-radius:14px; padding:16px; text-align:center;">
              <div style="font-size:0.75rem; text-transform:uppercase; letter-spacing:0.1em; color:var(--dim-L); font-weight:700; margin-bottom:6px;">
                Mensaje Final
              </div>
              <div style="font-size:1.08rem; font-weight:800; color:#ffffff; line-height:1.35;">
                “Comprender las dimensiones es aprender a pensar físicamente antes de calcular.”
              </div>
            </div>
          </div>
        </div>
        """
    }
]
