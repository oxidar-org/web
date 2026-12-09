---
theme: neocarbon
colorSchema: dark
layout: cover
# Fonts are self-hosted in style.css; keep Slidev from adding a Google Fonts
# <link>, and use the local logo so the page requests nothing off-machine.
fonts:
  provider: none
favicon: /logo.png
# Hash routing so the bundled file works when opened directly from disk;
# history mode reads the file path as a route and 404s.
routerMode: hash
---

<div style="display: flex; flex-direction: column; align-items: center; gap: 1rem;">
<img src="/logo.png" style="width: 90px; height: 90px; border-radius: 50%; object-fit: contain;" />

# <span class="pixel-font" style="font-size: 1.6rem; line-height: 1.7;">De C++ a Rust</span>

### Reescribiendo un Ray Tracer

**10 de septiembre de 2026**

UNICEN · Tandil, Argentina
</div>

---
layout: default
---

# Agenda

<NcSteps :steps="[
  { title: '17:00 — Bienvenida', description: 'Presentación de Oxidar y de la actividad', done: true },
  { title: '17:15 — De C++ a Rust', description: 'La charla: reescribiendo un ray tracer' },
  { title: '18:15 — Preguntas y respuestas', description: 'Espacio abierto para consultas' },
  { title: '18:30 — Quiz de Rust', description: 'Trivia con premios 🧠' },
  { title: '18:50 — Cierre', description: 'Cómo seguir participando de la comunidad' },
]" />

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">

<h1>Oxidar</h1>

<p>Oxidar es un espacio comunitario que nace para compartir, aprender y construir en torno al lenguaje de programación Rust desde y para Latinoamérica.</p>

<div style="display: flex; flex-direction: column; align-items: center; justify-content: center;">
<NcFeatureGrid :features="[
  { icon: '🌎', title: 'Comunidad', description: 'Developers de toda LATAM' },
  { icon: '🦀', title: 'Rust', description: 'Contenido en español' },
  { icon: '💻', title: 'Proyectos', description: 'Open source y colaboración' },
  { icon: '🎤', title: 'Eventos', description: 'Meetups, charlas y hackathons' },
]" :columns="4" />
</div>

<div style="display: flex; justify-content: center; gap: 3rem;">
<div style="text-align: center;">
<img src="/qr/oxidar.png" style="width: 100px; height: 100px;" />
<p style="font-size: 0.7rem; color: var(--nc-text-dim);">oxidar.org</p>
</div>
<div style="text-align: center;">
<img src="/qr/github.png" style="width: 100px; height: 100px;" />
<p style="font-size: 0.7rem; color: var(--nc-text-dim);">GitHub</p>
</div>
<div style="text-align: center;">
<img src="/qr/telegram.png" style="width: 100px; height: 100px;" />
<p style="font-size: 0.7rem; color: var(--nc-text-dim);">Telegram</p>
</div>
</div>

</div>

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">

<h1>Sumate a la comunidad</h1>

<p>Todo lo que hacemos es abierto: charlas, hackathons, proyectos y contenido en español. No hace falta ser experto, solo tener ganas.</p>

<div style="display: flex; justify-content: center; align-items: center; gap: 3rem;">
<div style="text-align: center;">
<img src="/qr/calendar.png" style="width: 150px; height: 150px;" />
<p style="font-size: 0.8rem; color: var(--nc-text-muted); margin-top: 0.5rem;">Calendario de eventos</p>
</div>
<div style="text-align: center;">
<img src="/qr/telegram.png" style="width: 150px; height: 150px;" />
<p style="font-size: 0.8rem; color: var(--nc-text-muted); margin-top: 0.5rem;">Grupo de Telegram</p>
</div>
</div>

<NcCallout type="accent" title="¿Querés dar una charla?">
Escribinos a admin@oxidar.org. Siempre estamos buscando gente que quiera compartir lo que está construyendo.
</NcCallout>

</div>

---
layout: default
---

# Gracias

Esta actividad es posible gracias a 🙏

<div style="display: flex; flex-direction: column; gap: 1.2rem; margin-top: 2.5rem;">

<div class="nc-card" style="padding: 1.5rem 2rem;">
<p style="font-size: 1.2rem; font-weight: 700;">UNICEN — Facultad de Ciencias Exactas</p>
<p style="color: var(--nc-text-muted);">Por abrirnos las puertas del Auditorio de la Biblioteca</p>
</div>

<div class="nc-card" style="padding: 1.5rem 2rem;">
<p style="font-size: 1.2rem; font-weight: 700;">José M. Massa</p>
<p style="color: var(--nc-text-muted);">Por la organización conjunta como actividad de libre elección (ALE)</p>
</div>

<div class="nc-card" style="padding: 1.5rem 2rem;">
<p style="font-size: 1.2rem; font-weight: 700;">FLISOL</p>
<p style="color: var(--nc-text-muted);">Festival Latinoamericano de Software Libre</p>
</div>

</div>

---
layout: section
---

# La Charla

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">

<h1>Quiénes presentan</h1>

<div style="display: flex; gap: 2rem;">

<div class="nc-card" style="flex: 1; padding: 1.8rem 2rem;">
<p style="font-size: 1.3rem; font-weight: 700;">José M. Massa</p>
<p style="color: var(--nc-accent); font-size: 0.9rem; margin-bottom: 0.8rem;">UNICEN · abre la actividad</p>
<p style="color: var(--nc-text-muted);">Coorganizador de la charla como actividad de libre elección. Presenta el contexto y nos da la bienvenida.</p>
</div>

<div class="nc-card" style="flex: 1; padding: 1.8rem 2rem;">
<p style="font-size: 1.3rem; font-weight: 700;">Gonzalo</p>
<p style="color: var(--nc-accent); font-size: 0.9rem; margin-bottom: 0.8rem;">De C++ a Rust</p>
<p style="color: var(--nc-text-muted);">Reescribió, línea por línea, un ray tracer que empezó en C++ y terminó en Rust. Viene a contar cómo fue.</p>
</div>

</div>

<NcCallout type="info" title="En la charla vas a ver">
Ownership, borrowing, type safety, mutabilidad, smart pointers y SIMD — en la práctica. Más benchmarks de C++ vs Rust y la pregunta del final: ¿vale la pena aprender Rust, o lo que vale es lo que te enseña sobre programar?
</NcCallout>

</div>

---
layout: section
---

# Break + Quiz

---
layout: center
---

# 🧠 Hora del Quiz!

<div style="margin-top: 2rem; text-align: center;">
<img src="/qr/quiz.png" style="width: 200px; height: 200px;" />
<p style="margin-top: 1rem; font-size: 1.2rem;">Escaneá el QR para entrar</p>
</div>

---
layout: default
---

# Premios del Quiz

<div style="display: flex; justify-content: center; gap: 3rem; margin-top: 4rem;">
<NcStatCard value="1er lugar" label="Remera de Oxidar" icon="🥇" />
<NcStatCard value="2do lugar" label="Remera de Oxidar" icon="🥈" />
<NcStatCard value="3er lugar" label="Remera de Oxidar" icon="🥉" />
</div>

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; align-items: center; height: 100%; padding: 2.5rem;">

<h1>¡Gracias!</h1>

<div style="display: flex; justify-content: center; gap: 3rem;">
<div style="text-align: center;">
<img src="/qr/oxidar.png" style="width: 140px; height: 140px;" />
<p style="font-size: 0.85rem; color: var(--nc-text-muted); margin-top: 0.5rem;">oxidar.org</p>
</div>
<div style="text-align: center;">
<img src="/qr/github.png" style="width: 140px; height: 140px;" />
<p style="font-size: 0.85rem; color: var(--nc-text-muted); margin-top: 0.5rem;">GitHub</p>
</div>
<div style="text-align: center;">
<img src="/qr/telegram.png" style="width: 140px; height: 140px;" />
<p style="font-size: 0.85rem; color: var(--nc-text-muted); margin-top: 0.5rem;">Telegram</p>
</div>
<div style="text-align: center;">
<img src="/qr/linkedin.png" style="width: 140px; height: 140px;" />
<p style="font-size: 0.85rem; color: var(--nc-text-muted); margin-top: 0.5rem;">LinkedIn</p>
</div>
</div>

<p style="color: var(--nc-text-dim);">admin@oxidar.org</p>

</div>
