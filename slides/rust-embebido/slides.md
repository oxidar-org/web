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

# <span class="pixel-font" style="font-size: 1.6rem; line-height: 1.7;">Rust Embebido</span>

### Workshop · <code>#![no_std]</code> sobre el metal

**Sábado 12 de diciembre de 2026**

Bariloche · Santa Fe · Tucumán · Online
</div>

---
layout: default
---

# Agenda

<NcSteps :steps="[
  { title: '11:00 — Bienvenida', description: 'Oxidar, las sedes y cómo funciona la jornada', done: true },
  { title: '11:30 — Sesión de aprendizaje', description: 'Rust sin sistema operativo: no_std, core y el microcontrolador' },
  { title: '12:30 — Almuerzo', description: 'Pausa para comer y armar la mesa de trabajo' },
  { title: '13:30 — Manos a la obra', description: 'Mini Lab: LED, botón y sensor MPU6050 sobre la Pico 2' },
  { title: '17:00 — Quiz de Rust', description: 'Trivia con premios 🧠' },
  { title: '17:40 — Cierre', description: 'Cómo seguir participando de la comunidad' },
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
<div style="text-align: center;">
<img src="/qr/discord.png" style="width: 100px; height: 100px;" />
<p style="font-size: 0.7rem; color: var(--nc-text-dim);">Discord</p>
</div>
</div>

</div>

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">

<h1>Venimos de Tandil</h1>

<div style="display: flex; gap: 2.5rem; align-items: center;">

<img src="/images/tandil.jpg" style="width: 420px; height: 315px; object-fit: cover; border-radius: 12px;" />

<div style="flex: 1; display: flex; flex-direction: column; gap: 1rem;">

<div class="nc-card" style="padding: 1rem 1.5rem;">
<p style="color: var(--nc-text-dim); font-size: 0.8rem;">10 de septiembre · UNICEN, Tandil</p>
<p style="font-weight: 700;">Ray tracing en Rust, en dispositivos médicos</p>
<p style="color: var(--nc-text-muted); font-size: 0.85rem;">Gonzalo Dicosimo reescribió un ray tracer de C++ a Rust: rendimiento y seguridad donde un error importa.</p>
</div>

<div class="nc-card" style="padding: 1rem 1.5rem; border-color: var(--nc-accent);">
<p style="color: var(--nc-accent); font-size: 0.8rem;">Hoy · 12 de diciembre</p>
<p style="font-weight: 700;">Bajamos al metal</p>
<p style="color: var(--nc-text-muted); font-size: 0.85rem;">Las mismas garantías, ahora sin sistema operativo, sobre un microcontrolador.</p>
</div>

</div>

<div style="text-align: center;">
<img src="/qr/tandil.png" style="width: 120px; height: 120px;" />
<p style="font-size: 0.75rem; color: var(--nc-text-muted); margin-top: 0.5rem;">Mirá la charla</p>
</div>

</div>

</div>

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">

<h1>Tres sedes, un mismo día</h1>

<div style="display: flex; gap: 1.2rem;">

<div class="nc-card" style="flex: 1; padding: 1.4rem 1.6rem;">
<p style="font-size: 1.2rem; font-weight: 700;">Bariloche</p>
<p style="color: var(--nc-accent); font-size: 0.85rem; margin-bottom: 0.6rem;">UNRN + UTN · con INVAP</p>
<p style="color: var(--nc-text-muted); font-size: 0.85rem;">Sede Ingeniería, Anasagasti 1463</p>
</div>

<div class="nc-card" style="flex: 1; padding: 1.4rem 1.6rem;">
<p style="font-size: 1.2rem; font-weight: 700;">Santa Fe</p>
<p style="color: var(--nc-accent); font-size: 0.85rem; margin-bottom: 0.6rem;">UNL</p>
<p style="color: var(--nc-text-muted); font-size: 0.85rem;">Universidad Nacional del Litoral</p>
</div>

<div class="nc-card" style="flex: 1; padding: 1.4rem 1.6rem;">
<p style="font-size: 1.2rem; font-weight: 700;">Tucumán</p>
<p style="color: var(--nc-accent); font-size: 0.85rem; margin-bottom: 0.6rem;">UNT</p>
<p style="color: var(--nc-text-muted); font-size: 0.85rem;">Facultad de Medicina, Lamadrid 875</p>
</div>

<div class="nc-card" style="flex: 1; padding: 1.4rem 1.6rem;">
<p style="font-size: 1.2rem; font-weight: 700;">Online</p>
<p style="color: var(--nc-accent); font-size: 0.85rem; margin-bottom: 0.6rem;">YouTube + emulador</p>
<p style="color: var(--nc-text-muted); font-size: 0.85rem;">Autoguiado, sin hardware</p>
</div>

</div>

<NcCallout type="info" title="Oxidar coordina">
Damos soporte online a las tres sedes durante toda la jornada. Las preguntas, en Discord.
</NcCallout>

</div>

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">

<h1>Preguntas durante el evento</h1>

<div style="display: flex; gap: 3rem; align-items: center;">

<div style="flex: 1; display: flex; flex-direction: column; gap: 1rem;">
<p>Estemos en la sede que estemos, o del otro lado de la pantalla, las preguntas van todas al mismo lugar: <strong>el Discord de Oxidar</strong>.</p>

<div class="nc-card" style="padding: 1rem 1.5rem;">
<p style="font-weight: 700;">Preguntá ahí, en cualquier momento</p>
<p style="color: var(--nc-text-muted); font-size: 0.85rem;">Durante la sesión de aprendizaje y mientras trabajás con el kit</p>
</div>

<div class="nc-card" style="padding: 1rem 1.5rem;">
<p style="font-weight: 700;">Te responde quien esté conectado</p>
<p style="color: var(--nc-text-muted); font-size: 0.85rem;">Oxidar, los equipos de cada sede y el resto de la comunidad</p>
</div>
</div>

<div style="text-align: center;">
<img src="/qr/discord.png" style="width: 200px; height: 200px;" />
<p style="font-size: 0.9rem; color: var(--nc-text-muted); margin-top: 0.5rem;">Sumate al Discord</p>
</div>

</div>

</div>

---
layout: default
---

# Gracias

Esta actividad es posible gracias a 🙏

<div style="display: flex; flex-direction: column; gap: 0.45rem; margin-top: 1rem;">

<div class="nc-card" style="padding: 0.5rem 2rem; display: flex; align-items: center; justify-content: space-between; gap: 2rem;">
<div>
<p style="font-size: 1.15rem; font-weight: 700;">INVAP y Fundación INVAP</p>
<p style="color: var(--nc-text-muted);">Por el kit Mini Lab y por llevar adelante la sede Bariloche</p>
</div>
<div style="height: 52px;" class="logo-pill"><img src="/images/logos/invap.png" /></div>
</div>

<div class="nc-card" style="padding: 0.5rem 2rem; display: flex; align-items: center; justify-content: space-between; gap: 2rem;">
<div>
<p style="font-size: 1.15rem; font-weight: 700;">Universidad Nacional de Río Negro</p>
<p style="color: var(--nc-text-muted);">Por abrirnos la Sede Ingeniería en Bariloche</p>
</div>
<div style="height: 52px;" class="logo-pill"><img src="/images/logos/unrn.png" /></div>
</div>

<div class="nc-card" style="padding: 0.5rem 2rem; display: flex; align-items: center; justify-content: space-between; gap: 2rem;">
<div>
<p style="font-size: 1.15rem; font-weight: 700;">Universidad Tecnológica Nacional</p>
<p style="color: var(--nc-text-muted);">Por sumarse a la sede Bariloche</p>
</div>
<div style="height: 52px;" class="logo-pill"><img src="/images/logos/utn.png" /></div>
</div>

<div class="nc-card" style="padding: 0.5rem 2rem; display: flex; align-items: center; justify-content: space-between; gap: 2rem;">
<div>
<p style="font-size: 1.15rem; font-weight: 700;">Universidad Nacional del Litoral</p>
<p style="color: var(--nc-text-muted);">Por organizar la sede Santa Fe</p>
</div>
<div style="height: 52px;" class="logo-pill"><img src="/images/logos/unl.png" /></div>
</div>

<div class="nc-card" style="padding: 0.5rem 2rem; display: flex; align-items: center; justify-content: space-between; gap: 2rem;">
<div>
<p style="font-size: 1.15rem; font-weight: 700;">Universidad Nacional de Tucumán</p>
<p style="color: var(--nc-text-muted);">Por recibirnos en la Facultad de Medicina</p>
</div>
<div style="height: 52px;" class="logo-pill on-dark"><img src="/images/logos/unt.png" /></div>
</div>

</div>

---
layout: section
---

# Sesión de aprendizaje

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">

<h1>Rust sin sistema operativo</h1>

<p>Satélites, equipamiento médico, sensores, autos. Software que corre directo sobre un microcontrolador, con poca memoria, donde un error cuesta mucho más que un reinicio.</p>

<div style="display: flex; flex-direction: column; align-items: center; justify-content: center;">
<NcFeatureGrid :features="[
  { icon: '🧱', title: 'no_std', description: 'Sin biblioteca estándar: nos quedamos con core' },
  { icon: '🛡️', title: 'Mismas garantías', description: 'Seguridad de memoria y tipos, sobre el metal' },
  { icon: '⚡', title: 'Sin runtime', description: 'Sin garbage collector ni sistema operativo' },
  { icon: '🔌', title: 'El micro', description: 'Pines, periféricos y cómo hablarles' },
]" :columns="4" />
</div>

<NcCallout type="accent" title="No hace falta experiencia previa">
Ni con electrónica ni con microcontroladores. Si programás en Rust, o tenés ganas de empezar, te vas a llevar algo nuevo.
</NcCallout>

</div>

---
layout: section
---

# Manos a la obra

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">

<h1>El kit: Mini Lab</h1>

<div style="display: flex; gap: 2.5rem; align-items: center;">

<div style="flex: 1; display: flex; flex-direction: column; gap: 0.9rem;">

<div class="nc-card" style="padding: 1rem 1.5rem;">
<p style="font-weight: 700;">Raspberry Pi Pico 2</p>
<p style="color: var(--nc-text-muted); font-size: 0.85rem;">RP2350 · hasta 150 MHz · 4 MB de flash · 26 GPIO · lógica de 3.3 V</p>
</div>

<div class="nc-card" style="padding: 1rem 1.5rem;">
<p style="font-weight: 700;">Sensor MPU6050</p>
<p style="color: var(--nc-text-muted); font-size: 0.85rem;">Acelerómetro + giroscopio, se comunica por I2C</p>
</div>

<div class="nc-card" style="padding: 1rem 1.5rem;">
<p style="font-weight: 700;">LED, botón y resistencias</p>
<p style="color: var(--nc-text-muted); font-size: 0.85rem;">220 Ω, 1 kΩ, 4.7 kΩ y 10 kΩ · protoboard y 40 cables Dupont, sin soldar</p>
</div>

</div>

<div style="text-align: center;">
<img src="/qr/kit.png" style="width: 170px; height: 170px;" />
<p style="font-size: 0.8rem; color: var(--nc-text-muted); margin-top: 0.5rem;">Conocé tu kit</p>
<p style="font-size: 0.7rem; color: var(--nc-text-dim);">Kit de INVAP y Fundación INVAP</p>
</div>

</div>

</div>

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">

<h1>¿Lo seguís online?</h1>

<p>Seguí el workshop a tu ritmo con el emulador, sin necesidad de tener el hardware. Las preguntas, en Discord.</p>

<div style="display: flex; justify-content: center; align-items: center; gap: 3rem;">
<div style="text-align: center;">
<img src="/qr/stream.png" style="width: 150px; height: 150px;" />
<p style="font-size: 0.8rem; color: var(--nc-text-muted); margin-top: 0.5rem;">Stream en YouTube</p>
</div>
<div style="text-align: center;">
<img src="/qr/emulador.png" style="width: 150px; height: 150px;" />
<p style="font-size: 0.8rem; color: var(--nc-text-muted); margin-top: 0.5rem;">Emulador · velxio.dev</p>
</div>
<div style="text-align: center;">
<img src="/qr/discord.png" style="width: 150px; height: 150px;" />
<p style="font-size: 0.8rem; color: var(--nc-text-muted); margin-top: 0.5rem;">Discord</p>
</div>
</div>

</div>

---
layout: section
---

# Quiz

---
layout: center
---

# 🧠 Hora del Quiz!

<div style="margin-top: 2rem; display: flex; flex-direction: column; align-items: center;">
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
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; align-items: center; height: 100%; padding: 2.5rem;">

<h1>¡Gracias!</h1>

<div style="display: flex; justify-content: center; gap: 2.2rem;">
<div style="text-align: center;">
<img src="/qr/oxidar.png" style="width: 120px; height: 120px;" />
<p style="font-size: 0.85rem; color: var(--nc-text-muted); margin-top: 0.5rem;">oxidar.org</p>
</div>
<div style="text-align: center;">
<img src="/qr/github.png" style="width: 120px; height: 120px;" />
<p style="font-size: 0.85rem; color: var(--nc-text-muted); margin-top: 0.5rem;">GitHub</p>
</div>
<div style="text-align: center;">
<img src="/qr/telegram.png" style="width: 120px; height: 120px;" />
<p style="font-size: 0.85rem; color: var(--nc-text-muted); margin-top: 0.5rem;">Telegram</p>
</div>
<div style="text-align: center;">
<img src="/qr/discord.png" style="width: 120px; height: 120px;" />
<p style="font-size: 0.85rem; color: var(--nc-text-muted); margin-top: 0.5rem;">Discord</p>
</div>
<div style="text-align: center;">
<img src="/qr/linkedin.png" style="width: 120px; height: 120px;" />
<p style="font-size: 0.85rem; color: var(--nc-text-muted); margin-top: 0.5rem;">LinkedIn</p>
</div>
</div>

<p style="color: var(--nc-text-dim);">admin@oxidar.org</p>

</div>
