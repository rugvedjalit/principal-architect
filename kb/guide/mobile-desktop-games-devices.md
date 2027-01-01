# Where, when and why: mobile-desktop-games-devices

One row for each tool in [`../mobile-desktop-games-devices.md`](../mobile-desktop-games-devices.md), which has the use, the price and the licence.

## 1. Phone Apps

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Jetpack Compose** | Android apps | New Android app | Much less code than the old way; official |
| **SwiftUI** | iPhone apps | New iPhone app | Less code than UIKit; some special cases still need it |
| **Kotlin Multiplatform / Compose Multiplatform** | Android and iPhone | Kotlin team, shared rules | Share logic and keep native screens; Flutter has more parts |
| **.NET MAUI** | Phone and desktop | C# team | Reuses C# code and people; Flutter is smoother and has more users |
| **Xamarin** | Only old phone apps | Until moved to .NET MAUI | Not better any more: no support since May 2024; .NET MAUI or Flutter for new apps |
| **Capacitor** | Web app in the stores | You have a good web app | Nearly no new code; native feels better |
| **Ionic Framework** | Phone-like web screens | Web team with Capacitor | Parts look like phone apps; check its future |
| **Apache Cordova** | Existing apps | Only when it already runs | First of its kind; Capacitor is the follower |
| **NativeScript** | Existing apps | Only when it already runs | Native parts from JavaScript; React Native is larger |
| **Lynx** | Trying | You may take risks | Shows the first picture very quickly; much younger than React Native and Flutter |
| **Unity / Flutter kiosk modes** | Counters, self-service | Device shows only your app | Together with the lock mode of Android, iOS or the device manager customers cannot leave the app; the app alone does not lock the device |

## 2. Desktop Programs

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **WPF / WinUI** | Windows programs | Only Windows | Use every Windows function, which web-based programs cannot; Avalonia also runs on Mac and Linux |
| **Avalonia** | Desktop programs in C# | Windows, Mac and Linux | People who know WPF can build for all three systems; fewer ready parts than WPF |
| **Qt** | Machines, cars, tools | C++ and real-time screens | Runs on small devices, Electron does not; check licence |
| **GTK** | Linux programs | Linux desktop | Fits the Linux desktop best; on Windows and Mac Qt looks better |
| **JavaFX** | Desktop programs in Java | Java team | Looks more modern than old Swing and stays in Java; fewer ready parts than web-based screens |
| **Wails** | Desktop programs in Go | Go team with web screens | Small like Tauri, in Go instead of Rust |
| **Neutralinojs** | Tiny tools | Very small download | Smaller than Electron; few functions |
| **Delphi / Lazarus** | Existing programs | Only when it already runs | Forms are made very quickly; few new people know it, so new work is better in C# or as a web app |

## 3. Games and 3D

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Unity** | Phone and 3D games | Most game projects | Most guides and ready parts; check the price rules |
| **Unreal Engine** | Large 3D games, film | Best pictures matter | Strongest graphics; heavy for phones |
| **Godot** | 2D, small 3D games | No fees wanted | Free for good and light; consoles are harder |
| **Phaser** | Games in the browser | Small 2D game | The game opens by a link, nothing to install; for 3D use Babylon.js or Unity |
| **Babylon.js** | 3D in the browser | Games or product viewers | Has physics, sound and input ready, three.js leaves them to you; larger download |
| **PixiJS** | 2D in the browser | Thousands of moving pictures | Draws thousands of moving pictures faster than normal web pages; has no game rules, Phaser adds them |
| **Bevy** | Games in Rust | You love Rust | Clean and fast; young, most work is done in code |
| **ARKit / ARCore** | Furniture, repair help | Show things in the real room | Made by Apple and Google, so they use the phone best; two systems to build, Unity covers both |

## 4. Small Devices

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Arduino** | Learning, first models | Trying an idea | The easiest start with most examples; a product to sell needs ESP-IDF or Zephyr for safe updates |
| **ESP-IDF** | Wi-Fi devices | Product with ESP32 | Full control and safe updates; harder than Arduino |
| **PlatformIO** | Device projects | Several chips | One tool for many boards and safer library versions than the Arduino program; check that your chip is supported |
| **Zephyr** | Sold devices | Many radio kinds and long life | More drivers and safety than FreeRTOS; harder |
| **FreeRTOS** | Very small chips | Little memory | Needs only a few kilobytes and is known everywhere; network and updates are extra, Zephyr includes them |
| **MicroPython** | First models, schools | Quick changes | Change and test at once, without building; slower and hungrier than C, so products use ESP-IDF |
| **Yocto / Buildroot** | Devices with Linux | Screen or camera | Only what you need is inside; Buildroot is easier |
| **ROS 2** | Robots | Sensors and movement together | Ready parts for maps, arms and sensors that would take years; too heavy for a simple device |
| **Home Assistant / ESPHome** | Homes | Own home, trials | Knows thousands of devices ready-made; for your own home, not as the base of a product you sell |
| **Mender / RAUC** | Devices at customers | Updates from far away | Goes back after a bad update; own scripts do not |

## 5. Browser, Add-ons and Blockchain

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **WebAssembly** | Video, CAD in the browser | JavaScript was measured too slow | Near the speed of programs; more work |
| **WXT** | Browser add-ons | Chrome and Firefox | One project gives the add-on for all browsers and reloads while you write; by hand you keep several versions |
| **Ethereum (Solidity, Foundry)** | Shared public records | Parties do not trust each other | Nobody can change the rules alone; slow, public, mistakes stay |
| **Hyperledger Fabric** | Groups of companies | Partners insist on a shared record | Private next to Ethereum; a database is simpler |
