---
theme: neocarbon
colorSchema: dark
layout: cover
---

<style>
:root {
  --nc-accent: #CE422B;
  --nc-accent-rgb: 206, 66, 43;
}
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');
</style>

<div style="display: flex; flex-direction: column; align-items: center; gap: 1rem;">
<img src="https://github.com/oxidar-org.png" style="width: 90px; height: 90px; border-radius: 50%; object-fit: contain;" />

# <span style="font-family: 'Press Start 2P', monospace; font-size: 1.5rem; line-height: 1.6;">Distributed Snake Challenge</span>

**11 de abril de 2026**

Buenos Aires, Argentina · Medellín, Colombia
</div>

---
layout: default
---

# Oxidar

Oxidar es un espacio comunitario que nace para compartir, aprender y construir en torno al lenguaje de programación Rust desde y para Latinoamérica.

<div style="display: flex; flex-direction: column; align-items: center; justify-content: center; margin: 1rem 0;">
<NcFeatureGrid :features="[
  { icon: '🌎', title: 'Comunidad', description: 'Developers de toda LATAM' },
  { icon: '🦀', title: 'Rust', description: 'Contenido en español' },
  { icon: '💻', title: 'Proyectos', description: 'Open source y colaboración' },
  { icon: '🎤', title: 'Eventos', description: 'Meetups y hackathons' },
]" :columns="4" />
</div>

<div style="display: flex; justify-content: center; gap: 3rem; margin-top: 1rem;">
<div style="text-align: center;">
<img src="https://api.qrserver.com/v1/create-qr-code/?size=120x120&data=https://oxidar.org&color=141414&bgcolor=f5f5f5" style="width: 100px; height: 100px;" />
<p style="font-size: 0.7rem; color: rgba(0,0,0,0.45);">oxidar.org</p>
</div>
<div style="text-align: center;">
<img src="https://api.qrserver.com/v1/create-qr-code/?size=120x120&data=https://github.com/oxidar-org&color=141414&bgcolor=f5f5f5" style="width: 100px; height: 100px;" />
<p style="font-size: 0.7rem; color: rgba(0,0,0,0.45);">GitHub</p>
</div>
<div style="text-align: center;">
<img src="https://api.qrserver.com/v1/create-qr-code/?size=120x120&data=https://t.me/%2B7PgAQVPclxIzOGQ0&color=141414&bgcolor=f5f5f5" style="width: 100px; height: 100px;" />
<p style="font-size: 0.7rem; color: rgba(0,0,0,0.45);">Telegram</p>
</div>
</div>

---
layout: default
---

# Sponsors

Gracias a quienes hacen posible este evento 🙏

<div style="display: flex; justify-content: center; gap: 4rem; align-items: center; margin-top: 3rem;">
<div class="nc-card" style="padding: 2rem 3rem; text-align: center; display: flex; flex-direction: column; align-items: center; gap: 1rem;">
  <img src="https://github.com/txpipe.png" style="width: 80px; height: 80px; border-radius: 12px; object-fit: contain;" />
  <p style="font-size: 1.3rem; font-weight: 700;">TxPipe</p>
</div>
<div class="nc-card" style="padding: 2rem 3rem; text-align: center; display: flex; flex-direction: column; align-items: center; gap: 1rem;">
  <img src="https://github.com/input-output-hk.png" style="width: 80px; height: 80px; border-radius: 12px; object-fit: contain;" />
  <p style="font-size: 1.3rem; font-weight: 700;">Input Output Global</p>
</div>
</div>

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">

<h1>Rust Foundation</h1>

<p>Gracias a la <strong>Rust Foundation</strong> por su confianza y apoyo a las comunidades de Rust en todo el mundo.</p>

<div style="display: flex; justify-content: center; align-items: center; gap: 3rem;">
<img src="https://github.com/rust-lang.png" style="width: 100px; height: 100px; border-radius: 16px; object-fit: contain;" />
<img src="https://api.qrserver.com/v1/create-qr-code/?size=120x120&data=https://foundation.rust-lang.org&color=141414&bgcolor=f5f5f5" style="width: 100px; height: 100px;" />
</div>

<NcCallout type="accent" title="RustConf 2026">
Las inscripciones para RustConf están abiertas. Se realiza en septiembre.
</NcCallout>

</div>

---
layout: default
---

# Agenda

<NcSteps :steps="[
  { title: '12:00 — Bienvenida + snacks', description: 'Networking y bienvenida', done: true },
  { title: '12:30 — Intro al desafío', description: 'Reglas, protocolo y código' },
  { title: '13:00 — Preguntas y respuestas', description: 'Resolvemos dudas' },
  { title: '13:15 — Break + Quiz', description: 'Trivia de Rust con premios' },
  { title: '13:45 — A hackear', description: 'Manos al código' },
  { title: '15:15 — Premios y cierre', description: 'Leaderboard y premios' },
]" />

---
layout: section
---

# El Desafío

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">

<h1>Concepto</h1>

<p><strong>Distributed Snake</strong> es un juego de serpientes multijugador en tiempo real.</p>

<NcFeatureGrid :features="[
  { icon: '🌐', title: 'Multijugador', description: 'Hasta 128 jugadores simultáneos' },
  { icon: '⚡', title: 'Tiempo real', description: '5 ticks por segundo via WebSocket' },
  { icon: '🏆', title: 'Coronas', description: 'Llegá a largo 16 y ganá una corona' },
  { icon: '🔧', title: 'Tu cliente', description: 'Construí tu propio cliente en Rust' },
]" :columns="4" />

<NcCallout type="accent" title="El foco está en construir el cliente">
Conectate al servidor, recibí el estado del juego, y enviá movimientos.
</NcCallout>

</div>

---
layout: default
---

# Reglas del Juego

<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1.5rem; margin-top: 1rem;">
<div class="nc-card" style="padding: 1.2rem;">
<p style="font-size: 0.9rem; font-weight: 700; color: var(--nc-accent);">📐 Tablero</p>
<p style="font-size: 0.85rem;">64×32 celdas, toroidal (los bordes se conectan)</p>
</div>
<div class="nc-card" style="padding: 1.2rem;">
<p style="font-size: 0.9rem; font-weight: 700; color: var(--nc-accent);">👻 Sin colisiones</p>
<p style="font-size: 0.85rem;">Las serpientes se atraviesan entre sí</p>
</div>
<div class="nc-card" style="padding: 1.2rem;">
<p style="font-size: 0.9rem; font-weight: 700; color: var(--nc-accent);">🐍 Largo inicial</p>
<p style="font-size: 0.85rem;">4 celdas, crecés al comer</p>
</div>
<div class="nc-card" style="padding: 1.2rem;">
<p style="font-size: 0.9rem; font-weight: 700; color: var(--nc-accent);">👑 Victoria</p>
<p style="font-size: 0.85rem;">Largo 16 → corona + reset a 4</p>
</div>
<div class="nc-card" style="padding: 1.2rem;">
<p style="font-size: 0.9rem; font-weight: 700; color: var(--nc-accent);">🍎 Comida</p>
<p style="font-size: 0.85rem;">Siempre 1 en el tablero, respawnea al comer</p>
</div>
<div class="nc-card" style="padding: 1.2rem;">
<p style="font-size: 0.9rem; font-weight: 700; color: var(--nc-accent);">⚡ Tick rate</p>
<p style="font-size: 0.85rem;">200ms (5 ticks/seg), max 128 jugadores</p>
</div>
</div>

---
layout: default
---

# Protocolo

<div style="display: flex; gap: 1rem; margin-bottom: 1.5rem;">
<NcBadge type="accent" glow>WebSocket Binary</NcBadge>
<NcBadge type="info">MessagePack</NcBadge>
<NcBadge type="neutral">serde internally-tagged</NcBadge>
</div>

**Cliente → Servidor:**

| Mensaje | Campos | Descripción |
|---------|--------|-------------|
| `join` | `username: String` | Unirse como jugador |
| `turn` | `dir: u8` | Cambiar dirección (0=↑ 1=→ 2=↓ 3=←) |

<br>

**Servidor → Cliente:**

| Mensaje | Frecuencia | Descripción |
|---------|-----------|-------------|
| `state` | Cada tick (~200ms) | Snapshot completo del juego |
| `crown` | Al ganar corona | Notificación a todos |
| `leaderboard` | Cada 25 ticks | Tabla de posiciones |
| `error` | On error | Mensaje de error |

---
layout: code
---

# State Message

```json
{
  "type": "state",
  "tick": 12345,
  "food": [32, 16],
  "snakes": [
    {
      "name": "mi_serpiente",
      "body": [[10, 5], [10, 6], [10, 7], [10, 8]],
      "dir": 0,
      "crowns": 3,
      "color": "#CE422B",
      "country": "AR"
    }
  ]
}
```

<NcCallout type="info" title="body: head first">
El array body va de la cabeza a la cola. dir: 0=Up, 1=Right, 2=Down, 3=Left.
</NcCallout>

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">

<h1>Arquitectura</h1>

<div style="display: flex; align-items: center; justify-content: center; gap: 0; margin: 1rem 0;">

  <div class="nc-card" style="padding: 1.5rem 2rem; text-align: center; min-width: 160px;">
    <div style="font-size: 2rem;">🖥️</div>
    <div style="font-weight: 700; margin-top: 0.5rem;">Tu Cliente</div>
  </div>

  <div style="display: flex; flex-direction: column; align-items: center; gap: 0.5rem; margin: 0 1.5rem; min-width: 220px;">
    <div style="display: flex; align-items: center; gap: 0.5rem; color: var(--nc-accent); font-size: 0.8rem; font-family: monospace;">
      <span>join / turn</span>
      <span style="font-size: 1.2rem;">→</span>
    </div>
    <div style="width: 100%; height: 2px; background: linear-gradient(90deg, var(--nc-accent), rgba(206,66,43,0.3));"></div>
    <div style="display: flex; align-items: center; gap: 0.5rem; color: rgba(0,0,0,0.5); font-size: 0.8rem; font-family: monospace;">
      <span style="font-size: 1.2rem;">←</span>
      <span>state / crown / leaderboard</span>
    </div>
  </div>

  <div class="nc-card nc-highlight" style="padding: 1.5rem 2rem; text-align: center; min-width: 160px;">
    <div style="font-size: 2rem;">🐍</div>
    <div style="font-weight: 700; margin-top: 0.5rem;">snakes.oxidar.org</div>
    <div style="font-size: 0.7rem; color: rgba(0,0,0,0.4); margin-top: 0.25rem;">WebSocket · MessagePack</div>
  </div>

</div>

<NcCallout type="accent" title="Servidor siempre activo">
Conectate en cualquier momento a <strong>wss://snakes.oxidar.org</strong> para probar antes del hackathon.
</NcCallout>

</div>

---
layout: default
---

# Cómo Empezar

<NcSteps :steps="[
  { title: 'Cloná el repo', description: 'github.com/oxidar-org/snake-engine', done: true },
  { title: 'Agregá dependencias', description: 'tokio, tokio-tungstenite, rmp-serde, serde', done: true },
  { title: 'Conectate', description: 'wss://snakes.oxidar.org' },
  { title: 'Enviá join', description: 'Con tu username' },
  { title: 'Recibí state', description: 'Parseá snakes y food' },
  { title: 'Enviá turns', description: 'Implementá tu lógica' },
]" />

<NcCallout type="accent" title="Frontend libre">
Bevy, SDL2, Ratatui, terminal cruda... usá lo que quieras.
</NcCallout>

---
layout: code
---

# Código Ejemplo

```rust
use rmp_serde as rmps;
use tokio_tungstenite::{connect_async, tungstenite::Message};
use futures_util::{SinkExt, StreamExt};

const SERVER: &str = "wss://snakes.oxidar.org";

#[tokio::main]
async fn main() {
    let (mut ws, _) = connect_async(SERVER).await.expect("connect");

    // Unirse como jugador
    let join = rmps::to_vec_named(
        &serde_json::json!({"type": "join", "username": "mi_serpiente"})
    ).expect("encode");
    ws.send(Message::Binary(join.into())).await.expect("send");

    while let Some(Ok(Message::Binary(data))) = ws.next().await {
        let msg: serde_json::Value =
            rmps::from_slice(&data).expect("decode");
        if msg["type"] != "state" { continue; }
        // TODO: tu IA acá
        let turn = rmps::to_vec_named(
            &serde_json::json!({"type": "turn", "dir": 1})
        ).expect("encode");
        ws.send(Message::Binary(turn.into())).await.expect("send");
    }
}
```

---
layout: center
---

# ¿Preguntas?

<br>

<NcTypewriter :lines="['¿Dudas sobre las reglas?', '¿Sobre el protocolo?', '¿Sobre el código?', 'Ahora es el momento...']" :speed="40" />

---
layout: section
---

# Break + Quiz

---
layout: center
---

# 🧠 Hora del Quiz!

<div style="margin-top: 2rem; text-align: center;">
<img src="https://api.qrserver.com/v1/create-qr-code/?size=250x250&data=https://quiz.com&color=141414&bgcolor=f5f5f5" style="width: 200px; height: 200px;" />
<p style="margin-top: 1rem; font-size: 1.2rem;">Escaneá el QR para entrar</p>
<p style="color: rgba(0,0,0,0.4);">El código de entrada se muestra en pantalla</p>
</div>

---
layout: default
---

# Premios del Quiz

<div style="text-align: center; margin-top: 3rem; font-size: 1.3rem;">

🥇 **1er lugar**

<br>

🥈 **2do lugar**

</div>

---
layout: spotlight
---

# <span style="font-family: 'Press Start 2P', monospace; font-size: 1.4rem;">¡A Hackear!</span>

<br>

<div style="font-size: 1.1rem;">

**Servidor:** `wss://snakes.oxidar.org`

**Repo:** `github.com/oxidar-org/snake-engine`

</div>

---
layout: default
---

# Leaderboard

<div style="text-align: center; margin-top: 4rem; font-size: 2rem;">
🏆
</div>

<p style="text-align: center; color: rgba(0,0,0,0.4);">Tabla de posiciones final</p>

---
layout: default
---

# Premios

<div style="display: flex; justify-content: center; gap: 2rem; margin-top: 3rem;">
<NcStatCard value="1ro" label="Primer lugar" icon="🥇" />
<NcStatCard value="2do" label="Segundo lugar" icon="🥈" />
<NcStatCard value="3ro" label="Tercer lugar" icon="🥉" />
</div>

---
layout: full
---

<div style="display: flex; flex-direction: column; justify-content: space-evenly; align-items: center; height: 100%; padding: 2.5rem;">

<h1>¡Gracias!</h1>

<div style="display: flex; justify-content: center; gap: 4rem;">
<div style="text-align: center;">
<img src="https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=https://oxidar.org&color=141414&bgcolor=f5f5f5" style="width: 160px; height: 160px;" />
<p style="font-size: 0.85rem; color: rgba(0,0,0,0.5); margin-top: 0.5rem;">oxidar.org</p>
</div>
<div style="text-align: center;">
<img src="https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=https://github.com/oxidar-org&color=141414&bgcolor=f5f5f5" style="width: 160px; height: 160px;" />
<p style="font-size: 0.85rem; color: rgba(0,0,0,0.5); margin-top: 0.5rem;">GitHub</p>
</div>
<div style="text-align: center;">
<img src="https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=https://t.me/%2B7PgAQVPclxIzOGQ0&color=141414&bgcolor=f5f5f5" style="width: 160px; height: 160px;" />
<p style="font-size: 0.85rem; color: rgba(0,0,0,0.5); margin-top: 0.5rem;">Telegram</p>
</div>
</div>

<p style="color: rgba(0,0,0,0.4);">admin@oxidar.org</p>

</div>
