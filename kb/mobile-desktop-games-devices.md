# KB: More Phone, Desktop, Game, Device and Browser Technology

*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.*
*Use locally via `scripts/lookup_kb.py --domain mobile -q <word>` — no web search needed.*

The first choices are in [languages-frameworks.md](./languages-frameworks.md). Start there. Come here when the team knows another tool, an existing system uses it, or a measured need asks for it.

**STOPPED**, **ENDING** and **QUIET** mean: never for a new system. Show the user one pick and one runner-up in plain words, never this list.

## 1. Phone Apps
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Jetpack Compose** | Android screens (Kotlin) | New Android apps | Open Source | **Apache-2.0** (Android only) |
| **SwiftUI** | iPhone screens (Swift) | New iPhone, iPad and Mac apps | Free | Proprietary, free with Apple tools (needs a Mac; store account costs yearly) |
| **Kotlin Multiplatform / Compose Multiplatform** | Shared code for Android, iPhone, desktop | Kotlin teams | Open Source | **Apache-2.0** (smaller choice of parts than Flutter) |
| **.NET MAUI** | Phone and desktop apps (C#) | .NET teams | Open Source | **MIT** (smaller community than Flutter) |
| **Xamarin** | Phone apps (C#) | None: move away | Open Source | **MIT** (**STOPPED: support ended in May 2024**; move to .NET MAUI) |
| **Capacitor** | Puts a web app into a phone app | One web app also in the stores | Open Source | **MIT** (feels less native; stores may refuse a plain website) |
| **Ionic Framework** | Phone-style web parts | Web teams with Capacitor | Open Source | **MIT** (the company stopped its paid products: check activity) |
| **Apache Cordova** | Puts a web app into a phone app | Existing apps | Open Source | **Apache-2.0** (few changes: Capacitor for new work) |
| **NativeScript** | Native apps (JavaScript) | Existing apps | Open Source | **MIT** (small community) |
| **Lynx** | Native apps with web skills | Trying a newcomer from ByteDance | Open Source | **Apache-2.0** (young) |
| **Unity / Flutter kiosk modes** | Fixed-use devices | Counters and self-service screens | Free | See the chosen tool (plan locking, updates and power cuts) |

## 2. Desktop Programs
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **WPF / WinUI** | Windows programs (C#) | Windows-only business programs | Open Source | **MIT** (Windows only) |
| **Avalonia** | Desktop programs (C#) | .NET programs on Windows, Mac and Linux | Open Source + Paid | **MIT** core (some tools are paid) |
| **Qt** | Desktop and device programs (C++, Python) | Machines, cars, professional tools | Open Source + Paid | **⚠️ LGPL-3.0, GPL or paid** (read the rules for closed products) |
| **GTK** | Desktop programs (C and others) | Linux programs | Open Source | **⚠️ LGPL-2.1** (best on Linux) |
| **JavaFX** | Desktop programs (Java) | Java teams | Open Source | **GPL-2.0 with Classpath Exception** (few designers know it) |
| **Wails** | Desktop programs (Go and web) | Go teams | Open Source | **MIT** (version 3 is the new main line: check which version is finished) |
| **Neutralinojs** | Small desktop programs (web) | Very small tools | Open Source | **MIT** (few features) |
| **Delphi / Lazarus** | Desktop programs (Pascal) | Existing programs | Open Source + Paid | **⚠️ GPL / LGPL with exception** for Lazarus, Delphi is paid (few developers) |

## 3. Games and 3D
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Unity** | Game engine (C#) | Phone and 3D games | Free Tier + Paid | Proprietary (read the price rules for your income) |
| **Unreal Engine** | Game engine (C++) | Large 3D games, buildings, film | Free Tier + Paid | Proprietary (a share of large income) |
| **Godot** | Game engine | 2D and smaller 3D games without fees | Open Source | **MIT** (game consoles need a partner) |
| **Phaser** | 2D games in the browser | Small web games | Open Source | **MIT** (2D only) |
| **Babylon.js** | 3D in the browser | Games and product viewers | Open Source | **Apache-2.0** (larger than three.js, more ready parts) |
| **PixiJS** | Fast 2D drawing | Many moving pictures | Open Source | **MIT** (drawing only) |
| **Bevy** | Game engine (Rust) | Rust teams | Open Source | **Apache-2.0** (young: large changes between versions) |
| **ARKit / ARCore** | Camera with 3D objects | Furniture or machine in the room | Free | Proprietary, free (only on suitable phones) |

## 4. Small Devices
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Arduino** | Simple device programs | Learning and first models | Open Source | **⚠️ AGPL-3.0 for the program, LGPL-2.1 for the libraries** (not for a product as it is) |
| **ESP-IDF** | Programs for ESP32 chips | Wi-Fi and Bluetooth devices | Open Source | **Apache-2.0** (plan safe updates over the air) |
| **PlatformIO** | Builds device programs | Many chips with one tool | Open Source | **Apache-2.0** (some chip makers do not support it) |
| **Zephyr** | Small system for devices | Products with strict needs | Open Source | **Apache-2.0** (much to learn) |
| **FreeRTOS** | Small system for devices | Very small chips | Open Source | **MIT** (you add network and updates) |
| **MicroPython** | Python on small chips | First models and small series | Open Source | **MIT** (slower, needs more memory) |
| **Yocto / Buildroot** | Own Linux for devices | Products with a screen or camera | Open Source | **MIT / GPL-2.0 ⚠️** (long builds, experts) |
| **ROS 2** | Robot software | Robots and vehicles | Open Source | **Apache-2.0** (follow one long-support version) |
| **Home Assistant / ESPHome** | Home control | Own home or a first trial | Open Source | **Apache-2.0 / GPL-3.0 ⚠️** (not a base for a sold product) |
| **Mender / RAUC** | Safe updates for devices | Devices at customers | Open Source + Paid | **Apache-2.0** (test a broken update before you sell) |

## 5. Browser, Add-ons and Blockchain
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **WebAssembly** | Fast code in the browser | Video, CAD, existing C++ or Rust code | Free | Open standard (needed only after you measured slowness) |
| **WXT** | Browser add-ons (TypeScript) | Chrome, Firefox and Safari add-ons | Open Source | **MIT** (store checks take days) |
| **Ethereum (Solidity, Foundry)** | Public blockchain programs | Only when several parties who do not trust each other share a record | Open Source | **MIT / Apache-2.0** for Foundry (mistakes cannot be undone: outside check needed; laws differ) |
| **Hyperledger Fabric** | Company blockchain | Groups of companies with a shared record | Open Source | **Apache-2.0** (a normal database with signed records is nearly always enough) |
