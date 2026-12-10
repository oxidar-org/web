+++
date = '2026-10-29T10:00:00-03:00'
draft = false
hiddenFromHomePage = false
title = 'Workshop de Rust Embebido: Bariloche, Santa Fe, Tucumán y online'
description = "El sábado 12 de diciembre hacemos un workshop de Rust embebido en tres sedes a la vez: Bariloche, con el equipo de INVAP, la Universidad Nacional de Río Negro y la UTN; Santa Fe, con la Universidad Nacional del Litoral; y Tucumán, en la Universidad Nacional de Tucumán. También se puede seguir online."
tags = ["rust", "embebidos", "no_std", "microcontroladores", "workshop"]
categories = ["Eventos", "Comunidad"]
translationKey = "rust-embebido"
+++

**El sábado 12 de diciembre Oxidar se multiplica**: hacemos un workshop de Rust embebido en tres ciudades al mismo tiempo, **Bariloche**, **Santa Fe** y **Tucumán**, y para quienes no puedan acercarse, también se va a poder seguir online.

<img src="/images/posts/rust-embebido/flyer.jpeg" alt="Workshop de Rust Embebido - flyer del evento" style="width:100%; max-width:600px; margin: 20px auto; display: block;">

## ¿Por qué Rust en sistemas embebidos?

Los sistemas embebidos están en todos lados: satélites, equipamiento médico, sensores, autos, electrodomésticos. Es software que corre directo sobre un microcontrolador, sin sistema operativo, con poca memoria y donde un error puede costar mucho más que un reinicio.

Ahí Rust tiene mucho para aportar. Con `#![no_std]` dejamos de lado la biblioteca estándar y nos quedamos con `core`: el mismo lenguaje, las mismas garantías de seguridad de memoria y el mismo sistema de tipos, pero corriendo sobre el metal. Sin garbage collector, sin runtime, y con el compilador cuidándonos de los errores que en C suelen aparecer recién en el campo.

En este workshop vamos a dar los primeros pasos en ese mundo.

## Tres sedes, un mismo día

Este evento lo hacemos de la mano de tres equipos locales que van a llevar adelante cada sede:

- **Bariloche**: a cargo de un equipo de **INVAP**, junto con la **Universidad Nacional de Río Negro (UNRN)** y la **Universidad Tecnológica Nacional (UTN)**. Nos encontramos en la UNRN, Sede Ingeniería: Anasagasti 1463, San Carlos de Bariloche.
- **Santa Fe**: a cargo de la **Universidad Nacional del Litoral**. Edificio a confirmar.
- **Tucumán**: en la **Universidad Nacional de Tucumán (UNT)**, Facultad de Medicina: Lamadrid 875, San Miguel de Tucumán.

Desde **Oxidar.org** coordinamos el evento y damos soporte online a las tres sedes durante toda la jornada.

## ¿Cómo va a ser el día?

La dinámica es parecida a la del [hackathon que hicimos en Buenos Aires](/snakear-recap/):

1. **Bienvenida**: presentaciones y cómo va a funcionar la jornada.
2. **Sesión de aprendizaje** (alrededor de una hora): cómo es programar en Rust sin sistema operativo, qué cambia con `no_std` y cómo se habla con un microcontrolador.
3. **Manos a la obra**: vamos a trabajar sobre un **starter kit preparado por INVAP**, pensado para quienes recién se acercan al mundo embebido.
4. **El clásico quiz de Oxidar**: porque no hay evento sin trivia de Rust.

> **Nota:** no hace falta experiencia previa con electrónica ni con microcontroladores. El workshop está pensado para que cualquiera que programe en Rust (o tenga ganas de empezar) se lleve algo nuevo.

## El kit

En las sedes vamos a trabajar con **Mini Lab**, el kit de iniciación a sistemas embebidos con Rust que prepararon INVAP y Fundación INVAP. Trae todo lo necesario para armar los primeros circuitos sin soldar:

- **Raspberry Pi Pico 2**: la placa principal, con el microcontrolador **RP2350** (hasta 150 MHz, 4 MB de flash, 26 pines GPIO y lógica de 3.3 V).
- **Sensor MPU6050**: acelerómetro y giroscopio en un mismo chip, que se comunica por **I2C**.
- **LED rojo** y **botón pulsador**, para las primeras salidas y entradas.
- **Resistencias** de 220 Ω, 1 kΩ, 4.7 kΩ y 10 kΩ.
- **Protoboard** y **40 cables Dupont macho-macho** para conectar todo.

Podés conocer cada componente, para qué sirve y cómo lo vamos a usar en la página del kit: 👉 [Conocé tu kit](https://invap.github.io/mini-lab/pages/conoce-tu-kit/).

## ¿Y si no estoy en Bariloche, Santa Fe ni Tucumán?

¡También podés participar! Vamos a transmitir por **[YouTube](https://www.youtube.com/live/ch8O7Lcj8zQ)** y vas a poder seguir el workshop a tu ritmo con el emulador **[Velxio](https://velxio.dev/)**, de forma autoguiada, sin necesidad de tener el hardware. Las preguntas durante el evento, en el [Discord de Oxidar](https://discord.gg/MQ4auD4gGq).

{{< youtube ch8O7Lcj8zQ >}}

---

### 📋 Detalles del evento

* **Fecha:** sábado 12 de diciembre de 2026
* **Horario:** 11:00 a 18:00 hs (Argentina)
* **Sedes:** Bariloche (UNRN Sede Ingeniería, Anasagasti 1463, con INVAP y la UTN), Santa Fe (Universidad Nacional del Litoral) y Tucumán (UNT, Facultad de Medicina, Lamadrid 875)
* **Online:** [YouTube](https://www.youtube.com/live/ch8O7Lcj8zQ) + emulador autoguiado ([Velxio](https://velxio.dev/))
* **Requisitos:** traer tu laptop con el toolchain de Rust instalado
* **Entrada:** libre y gratuita, con inscripción previa

### Inscribite en tu sede

<div class="luma-register-group">
{{< luma-register id="evt-liSKPktvigxImms" url="https://luma.com/a46vcdf4" label="Inscribirme · Bariloche" >}}
{{< luma-register id="evt-v3m7tKwAFWQd9Of" url="https://luma.com/s6xjsts6" label="Inscribirme · Santa Fe" >}}
{{< luma-register id="evt-OXw51Mtr96zKGPC" url="https://luma.com/6qoek9ub" label="Inscribirme · Tucumán" >}}
</div>

Para seguirlo online no hace falta inscribirse.

---

Cualquier duda, escribinos a admin@oxidar.org o sumate a nuestro [Telegram](https://t.me/+7PgAQVPclxIzOGQ0).

**¡Nos vemos el 12 de diciembre, en Bariloche, en Santa Fe, en Tucumán o del otro lado de la pantalla!**
