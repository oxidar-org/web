+++
date = '2026-10-29T10:00:00-03:00'
draft = false
hiddenFromHomePage = false
title = "Embedded Rust Workshop: Bariloche, Santa Fe, Tucumán, and Online"
description = "On Saturday, December 12, we're holding an embedded Rust workshop at three venues at once: Bariloche, with the INVAP team, the Universidad Nacional de Río Negro and UTN; Santa Fe, with the Universidad Nacional del Litoral; and Tucumán, at the Universidad Nacional de Tucumán. You can also follow along online."
tags = ["rust", "embedded", "no_std", "microcontrollers", "workshop"]
categories = ["Events", "Community"]
translationKey = "rust-embebido"
+++
**On Saturday, December 12th, Oxidar multiplies**: we're running an embedded Rust workshop in three cities at the same time, **Bariloche**, **Santa Fe**, and **Tucumán**, and for those who can't make it in person, it will also be possible to follow along online.

<img src="/images/posts/rust-embebido/flyer.jpeg" alt="Embedded Rust Workshop - event flyer" style="width:100%; max-width:600px; margin: 20px auto; display: block;">

## Why Rust for embedded systems?

Embedded systems are everywhere: satellites, medical equipment, sensors, cars, home appliances. This is software that runs directly on a microcontroller, without an operating system, with little memory, and where a bug can cost far more than a reboot.

That's where Rust has a lot to offer. With `#![no_std]` we leave the standard library behind and stick with `core`: the same language, the same memory safety guarantees, and the same type system, but running on bare metal. No garbage collector, no runtime, and with the compiler watching out for the kinds of errors that in C usually only show up in the field.

In this workshop we'll take our first steps in that world.

## Three venues, one day

We're organizing this event together with three local teams who will run each venue:

- **Bariloche**: run by a team from **INVAP**, together with the **Universidad Nacional de Río Negro (UNRN)** and the **Universidad Tecnológica Nacional (UTN)**. We meet at UNRN's Engineering campus (Sede Ingeniería): Anasagasti 1463, San Carlos de Bariloche.
- **Santa Fe**: run by the **Universidad Nacional del Litoral**. Building to be confirmed.
- **Tucumán**: at the **Universidad Nacional de Tucumán (UNT)**, School of Medicine (Facultad de Medicina): Lamadrid 875, San Miguel de Tucumán.

From **Oxidar.org** we coordinate the event and provide online support to all three venues throughout the day.

## What will the day look like?

The format is similar to the [hackathon we held in Buenos Aires](/snakear-recap/):

1. **Welcome**: introductions and how the day will work.
2. **Learning session** (about an hour): what it's like to program in Rust without an operating system, what changes with `no_std`, and how to talk to a microcontroller.
3. **Hands-on**: we'll work with a **starter kit prepared by INVAP**, designed for those who are just getting started with the embedded world.
4. **The classic Oxidar quiz**: because there's no event without a Rust trivia.

> **Note:** no prior experience with electronics or microcontrollers is required. The workshop is designed so that anyone who programs in Rust (or wants to get started) walks away with something new.

## The kit

At the venues we'll work with **Mini Lab**, the starter kit for embedded systems with Rust put together by INVAP and Fundación INVAP. It includes everything you need to build your first circuits, no soldering required:

- **Raspberry Pi Pico 2**: the main board, with the **RP2350** microcontroller (up to 150 MHz, 4 MB of flash, 26 GPIO pins and 3.3 V logic).
- **MPU6050 sensor**: accelerometer and gyroscope on a single chip, talking over **I2C**.
- **Red LED** and **push button**, for your first outputs and inputs.
- **Resistors**: 220 Ω, 1 kΩ, 4.7 kΩ and 10 kΩ.
- **Breadboard** and **40 male-to-male Dupont jumper wires** to wire it all up.

You can explore each component, what it's for and how we'll use it on the kit page (in Spanish): 👉 [Conocé tu kit](https://invap.github.io/mini-lab/pages/conoce-tu-kit/).

## What if I'm not in Bariloche, Santa Fe, or Tucumán?

You can participate too! We'll stream on **[YouTube](https://www.youtube.com/live/ch8O7Lcj8zQ)**, and you'll be able to follow the workshop at your own pace with the **[Velxio](https://velxio.dev/)** emulator, in a self-guided way, with no need to have the hardware. Questions during the event go to the [Oxidar Discord](https://discord.gg/MQ4auD4gGq).

{{< youtube ch8O7Lcj8zQ >}}

---

### 📋 Event details

* **Date:** Saturday, December 12, 2026
* **Time:** 11:00 to 18:00 (Argentina)
* **Venues:** Bariloche (UNRN Sede Ingeniería, Anasagasti 1463, with INVAP and UTN), Santa Fe (Universidad Nacional del Litoral), and Tucumán (UNT, Facultad de Medicina, Lamadrid 875)
* **Online:** [YouTube](https://www.youtube.com/live/ch8O7Lcj8zQ) + self-guided emulator ([Velxio](https://velxio.dev/))
* **Requirements:** bring your laptop with the Rust toolchain installed
* **Admission:** free, with prior registration

### Sign up for your venue

<div class="luma-register-group">
{{< luma-register id="evt-liSKPktvigxImms" url="https://luma.com/a46vcdf4" label="Register · Bariloche" >}}
{{< luma-register id="evt-v3m7tKwAFWQd9Of" url="https://luma.com/s6xjsts6" label="Register · Santa Fe" >}}
{{< luma-register id="evt-OXw51Mtr96zKGPC" url="https://luma.com/6qoek9ub" label="Register · Tucumán" >}}
</div>

No registration is needed to follow along online.

---

If you have any questions, write to us at admin@oxidar.org or join our [Telegram](https://t.me/+7PgAQVPclxIzOGQ0).

**See you on December 12th, in Bariloche, in Santa Fe, in Tucumán, or on the other side of the screen!**