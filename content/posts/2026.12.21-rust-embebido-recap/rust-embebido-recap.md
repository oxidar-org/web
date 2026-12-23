+++
date = '2026-12-21T10:00:00-03:00'
draft = false
hiddenFromHomePage = false
title = '¡Del código al hardware! Así fue el workshop de Rust Embebido en tres ciudades'
description = "Tres ciudades, una comunidad: el 12 de diciembre, junto a INVAP, la Universidad Nacional de Río Negro (UNRN), la Universidad Tecnológica Nacional (UTN), la  Universidad Nacional del Litoral (UNL) y la Universidad Nacional de Tucumán (UNT) programamos Rust embebido sobre hardware real en Bariloche, Santa Fe y Tucumán a la vez, y online ¡Gracias a todas las personas y equipos que lo hicieron posible!"
tags = ["rust", "embebidos", "no_std", "microcontroladores", "workshop", "comunidad"]
categories = ["Eventos", "Comunidad"]
translationKey = "rust-embebido-recap"
+++

<img src="/images/posts/rust-embebido-recap/sedes-cierre.jpg" alt="Las tres sedes y Oxidar conectadas en el stream al cierre del workshop: Bariloche, Tucumán y Santa Fe" style="width:100%; margin: 20px auto; display: block;">

**¡Del código al hardware!** El sábado 12 de diciembre, junto a **INVAP**, la Universidad Nacional de Río Negro (UNRN), la Universidad Tecnológica Nacional (UTN), la  Universidad Nacional del Litoral (UNL) y la Universidad Nacional de Tucumán (UNT), Oxidar se multiplicó: tres ciudades, una comunidad y un mismo objetivo, dar los primeros pasos en Rust embebido aprendiendo con las manos sobre hardware real. Bariloche, Santa Fe y Tucumán programaron al mismo tiempo, conectadas en un mismo stream, y del otro lado de la pantalla se sumó gente de toda Latinoamérica. Fue nuestro primer evento en varias sedes a la vez, y salió mejor de lo que esperábamos: **unas 100 personas en las sedes**, alrededor de 30 en Bariloche, 30 en Santa Fe y 40 en Tucumán, más quienes lo siguieron online.

## Rust sin sistema operativo

Arrancamos con una sesión sobre qué cambia cuando programamos sin sistema operativo: `#![no_std]`, `#![no_main]`, el `#[panic_handler]`, el tipo `!` y cómo un programa en Rust termina corriendo directo sobre un microcontrolador **RP2350**.

<img src="/images/posts/rust-embebido-recap/bariloche-charla.jpg" alt="La sesión de aprendizaje en la sede Bariloche, con las slides y el stream de las otras sedes en pantalla" style="width:100%; margin: 20px auto; display: block;">

<img src="/images/posts/rust-embebido-recap/tucuman-charla.jpg" alt="El público de la sede Tucumán siguiendo la charla" style="width:100%; margin: 20px auto; display: block;">

## Manos a la obra

Después tocó abrir las cajas. En las sedes se trabajó con el **Mini Lab** de INVAP: una Raspberry Pi Pico 2, un acelerómetro MPU6050, LEDs, botones y protoboard.

<img src="/images/posts/rust-embebido-recap/kit-mini-lab.jpg" alt="El kit Mini Lab abierto: Raspberry Pi Pico 2, protoboard, cables, LED y sensor MPU6050" style="width:100%; margin: 20px auto; display: block;">

<img src="/images/posts/rust-embebido-recap/tucuman-kits.jpg" alt="En Tucumán, los kits en alto" style="width:100%; margin: 20px auto; display: block;">

Seguimos la guía del [Mini Lab](https://invap.github.io/mini-lab/), primero preparando el entorno y después con los tutoriales sobre el RP2350: el emulador **Velxio**, **UART**, **GPIO** e **I²C**.

<img src="/images/posts/rust-embebido-recap/tucuman-manos-a-la-obra.jpg" alt="La sala de Tucumán llena de laptops y kits durante los tutoriales" style="width:100%; margin: 20px auto; display: block;">

<img src="/images/posts/rust-embebido-recap/bariloche-participantes.jpg" alt="Participantes de la sede Bariloche con su kit y la laptop" style="width:100%; margin: 20px auto; display: block;">

<img src="/images/posts/rust-embebido-recap/sedes-manos-a-la-obra.jpg" alt="Las tres sedes en el stream durante la sección Manos a la obra" style="width:100%; margin: 20px auto; display: block;">

Y hubo de todo: LEDs que parpadeaban a la primera, otros que necesitaron cambiar de pin, toolchains en Windows, Linux, WSL y hasta una Raspberry Pi Zero, y un LED RGB que cambiaba de color según la inclinación del acelerómetro. Cerramos con el clásico **quiz de Oxidar**.

<img src="/images/posts/rust-embebido-recap/tucuman-sedes-en-pantalla.jpg" alt="Bariloche, Tucumán, Santa Fe y Oxidar en la pantalla de la sede Tucumán" style="width:100%; margin: 20px auto; display: block;">

<img src="/images/posts/rust-embebido-recap/bariloche-grupo.jpg" alt="Foto grupal de la sede Bariloche al cierre, con las otras sedes en la pantalla" style="width:100%; margin: 20px auto; display: block;">

## También online

El workshop se transmitió completo por YouTube y el soporte se hizo en el [Discord de Oxidar](https://discord.gg/MQ4auD4gGq), donde las preguntas se respondieron entre todos durante toda la jornada.

- **286** reproducciones del stream
- **48** personas conectadas en simultáneo en el pico
- **52** mensajes en el chat del stream
- **20** nuevos suscriptores al canal

Si te lo perdiste, la grabación completa está acá: casi seis horas de Rust, ideales para ver por partes.

{{< youtube ch8O7Lcj8zQ >}}

## Descargar las slides

[**Descargar slides del workshop (PDF)**](/slides/rust-embebido.pdf)

La guía completa para hacer el recorrido a tu ritmo sigue disponible en el sitio del [Mini Lab](https://invap.github.io/mini-lab/), y se puede hacer entera con [Velxio](https://velxio.dev/), sin hardware.

## Gracias

Un evento en tres ciudades no se hace solo. Gracias a:

- **INVAP** y **Fundación INVAP**, que organizaron la jornada con nosotros, diseñaron el Mini Lab y su guía, y llevaron adelante la sede de Bariloche.
- La **Universidad Nacional de Río Negro (UNRN)** y la **Universidad Tecnológica Nacional (UTN)**, que nos recibieron en Bariloche.
- La **Universidad Nacional del Litoral (UNL)**, por la sede de Santa Fe.
- La **Universidad Nacional de Tucumán (UNT)**, por la sede de Tucumán.
- Y a cada persona que se acercó a una sede, siguió el stream o respondió una pregunta en el Discord. 🦀

<!-- TODO: nombres de las personas a cargo de cada sede, si quieren aparecer -->

## Conectá con la comunidad

¿Te quedaste con ganas de más Rust embebido? ¡La comunidad **Oxidar** siempre está abierta a nuevos colaboradores!

### Formas de participar:
- **Sumate a las discusiones** en [Telegram](https://t.me/+7PgAQVPclxIzOGQ0) o en nuestro [Discord](https://discord.gg/MQ4auD4gGq)
- **Explorá los proyectos** en nuestro [GitHub](https://github.com/oxidar-org)
- **Seguí nuestros eventos** en el [calendario público de Oxidar](https://calendar.google.com/calendar/embed?src=c_ac1102f85b1a406dd0a442876323f149a9c72aa29381a26e2af2c82cabc28661%40group.calendar.google.com&ctz=America%2FArgentina%2FBuenos_Aires)
- **¿Querés que el próximo workshop sea en tu facultad o en tu ciudad?** Escribinos a [admin@oxidar.org](mailto:admin@oxidar.org) 🦀
