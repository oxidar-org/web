+++
date = '2026-10-29T10:00:00-03:00'
draft = false
hiddenFromHomePage = false
title = 'Workshop de Rust Embebido: Bariloche, Santa Fe y online'
description = "El sábado 12 de diciembre hacemos un workshop de Rust embebido en dos sedes a la vez: Bariloche, en la Universidad Nacional de Río Negro con el equipo de INVAP, y Santa Fe, con la Universidad Nacional del Litoral. También se puede seguir online."
tags = ["rust", "embebidos", "no_std", "microcontroladores", "workshop"]
categories = ["Eventos", "Comunidad"]
translationKey = "rust-embebido"
+++

**El sábado 12 de diciembre Oxidar se multiplica**: hacemos un workshop de Rust embebido en dos ciudades al mismo tiempo, **Bariloche** y **Santa Fe**, y para quienes no puedan acercarse, también se va a poder seguir online.

<img src="/images/posts/rust-embebido/flyer.jpeg" alt="Workshop de Rust Embebido - flyer del evento" style="width:100%; max-width:600px; margin: 20px auto; display: block;">

## ¿Por qué Rust en sistemas embebidos?

Los sistemas embebidos están en todos lados: satélites, equipamiento médico, sensores, autos, electrodomésticos. Es software que corre directo sobre un microcontrolador, sin sistema operativo, con poca memoria y donde un error puede costar mucho más que un reinicio.

Ahí Rust tiene mucho para aportar. Con `#![no_std]` dejamos de lado la biblioteca estándar y nos quedamos con `core`: el mismo lenguaje, las mismas garantías de seguridad de memoria y el mismo sistema de tipos, pero corriendo sobre el metal. Sin garbage collector, sin runtime, y con el compilador cuidándonos de los errores que en C suelen aparecer recién en el campo.

En este workshop vamos a dar los primeros pasos en ese mundo.

## Dos sedes, un mismo día

Este evento lo hacemos de la mano de dos equipos locales que van a llevar adelante cada sede:

- **Bariloche**: a cargo de un equipo de **INVAP**, en la **Universidad Nacional de Río Negro (UNRN)**, Sede Ingeniería: Anasagasti 1463, San Carlos de Bariloche.
- **Santa Fe**: a cargo de la **Universidad Nacional del Litoral**. Edificio a confirmar.

Desde **Oxidar.org** coordinamos el evento y damos soporte online a las dos sedes durante toda la jornada.

## ¿Cómo va a ser el día?

La dinámica es parecida a la del [hackathon que hicimos en Buenos Aires](/snakear-recap/):

1. **Bienvenida**: presentaciones y cómo va a funcionar la jornada.
2. **Sesión de aprendizaje** (alrededor de una hora): cómo es programar en Rust sin sistema operativo, qué cambia con `no_std` y cómo se habla con un microcontrolador.
3. **Manos a la obra**: vamos a trabajar sobre un **starter kit preparado por INVAP**, pensado para quienes recién se acercan al mundo embebido.
4. **El clásico quiz de Oxidar**: porque no hay evento sin trivia de Rust.

> **Nota:** no hace falta experiencia previa con electrónica ni con microcontroladores. El workshop está pensado para que cualquiera que programe en Rust (o tenga ganas de empezar) se lleve algo nuevo.

## ¿Y si no estoy en Bariloche ni en Santa Fe?

¡También podés participar! Vamos a transmitir por **YouTube** y vas a poder seguir el workshop a tu ritmo con un **emulador** que vamos a compartir, de forma autoguiada, sin necesidad de tener el hardware. Las dudas y la charla, en nuestro canal de [Telegram](https://t.me/+7PgAQVPclxIzOGQ0).

<!-- TODO: link al stream de YouTube y al emulador cuando estén disponibles -->

---

### 📋 Detalles del evento

* **Fecha:** sábado 12 de diciembre de 2026
* **Horario:** 11:00 a 18:00 hs (Argentina)
* **Sedes:** Bariloche (UNRN Sede Ingeniería, Anasagasti 1463, con INVAP) y Santa Fe (Universidad Nacional del Litoral)
* **Online:** YouTube + emulador autoguiado
* **Requisitos:** traer tu laptop con el toolchain de Rust instalado
* **Entrada:** libre y gratuita, con inscripción previa

### Inscribite en tu sede

* **Bariloche** 👉 [luma.com/a46vcdf4](https://luma.com/a46vcdf4)
* **Santa Fe** 👉 [luma.com/s6xjsts6](https://luma.com/s6xjsts6)

Para seguirlo online no hace falta inscribirse.

---

Cualquier duda, escribinos a admin@oxidar.org o sumate a nuestro [Telegram](https://t.me/+7PgAQVPclxIzOGQ0).

**¡Nos vemos el 12 de diciembre, en Bariloche, en Santa Fe o del otro lado de la pantalla!**
