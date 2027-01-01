# KB: More Programming Languages and Their Tools

*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.*
*Use locally via `scripts/lookup_kb.py --domain languages -q <word>` — no web search needed.*

The first choices are in [languages-frameworks.md](./languages-frameworks.md). Start there. Come here when the team knows another tool, an existing system uses it, or a measured need asks for it.

**STOPPED**, **ENDING** and **QUIET** mean: never for a new system. Show the user one pick and one runner-up in plain words, never this list.

## 1. Languages
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **TypeScript** | JavaScript with types | All new JavaScript work | Open Source | **Apache-2.0** (types are not checked while running: check outside data) |
| **Kotlin** | Language for JVM and Android | Android, and servers in Java companies | Open Source | **Apache-2.0** (builds are slower than Java) |
| **Scala** | Language for JVM | Spark and strict business logic | Open Source | **Apache-2.0** (few developers) |
| **Swift** | Language from Apple | iPhone and Mac apps | Open Source | **Apache-2.0** (few server developers) |
| **Dart** | Language from Google | Flutter apps | Open Source | **BSD-3** (little used outside Flutter) |
| **C** | System language | Devices, drivers | Free | Open standard (memory mistakes are security holes) |
| **C++** | System language | Games, devices, very fast parts | Free | Open standard (memory mistakes are security holes) |
| **Elixir** | Language on the Erlang machine | Very many live connections | Open Source | **Apache-2.0** (few developers in many countries) |
| **Erlang/OTP** | Language and platform | Telecom, systems that never stop | Open Source | **Apache-2.0** (few developers) |
| **Gleam** | Typed language on the Erlang machine | Trying new ideas | Open Source | **Apache-2.0** (very young) |
| **Clojure** | Lisp for JVM | Data-rich systems by expert teams | Open Source | **⚠️ EPL-1.0** (few developers) |
| **Haskell (GHC)** | Functional language | Finance and research | Open Source | **BSD-3** (few developers) |
| **OCaml** | Functional language | Finance and compilers | Open Source | **⚠️ LGPL-2.1 with exception** (few developers) |
| **F#** | Functional language for .NET | Finance and science in .NET | Open Source | **MIT** (few developers) |
| **R** | Language for statistics | Statistics and research | Open Source | **⚠️ GPL-2.0** (not for a whole business app) |
| **Julia** | Language for science | Heavy calculations | Open Source | **MIT** (small community) |
| **MATLAB** | Language for engineers | Research and control systems | Paid | Proprietary (price per user; GNU Octave is a free follower) |
| **Zig** | System language | Small fast programs | Open Source | **MIT** (still below version 1) |
| **Lua** | Small script language | Inside games, Nginx and Redis | Open Source | **MIT** (few own libraries) |
| **Perl** | Script language | Existing systems | Open Source | **Artistic / GPL-1.0** (few new developers) |
| **COBOL** | Business language | Existing bank and government systems | Free | Open standard (plan knowledge transfer before the experts leave) |
| **Visual Basic .NET / VB6** | Business language | Existing programs | Free | Part of .NET (VB6 tools ended long ago: plan to move to C#) |
| **Bash / PowerShell** | Script languages | Small server jobs | Open Source | **⚠️ GPL-3.0 / MIT** (above about 100 lines use Python or Go) |
| **Crystal** | Ruby-like fast language | Small services | Open Source | **Apache-2.0** (small community) |
| **Nim** | Python-like fast language | Small tools | Open Source | **MIT** (small community) |
| **Mojo** | Python-like language for AI chips | Trying new ideas | Free | Apache-2.0 library parts, the compiler is not fully open (young) |

## 2. Package and Build Tools
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **npm** | Package manager (Node) | Comes with Node.js | Open Source | **Artistic-2.0** (keep the lock file, check new packages) |
| **uv** | Package manager (Python) | Fast, also installs Python itself | Open Source | **Apache-2.0** (still below version 1) |
| **Poetry** | Package manager (Python) | Existing projects | Open Source | **MIT** (slower than uv) |
| **Conda (Miniforge)** | Package manager for science | Python with C and graphics card parts | Open Source | **BSD-3** (the standard channel of Anaconda is paid for larger companies) |
| **Maven** | Build tool (Java) | The safe usual choice | Open Source | **Apache-2.0** (long settings files) |
| **Gradle** | Build tool (Java, Kotlin, Android) | Android and large builds | Open Source + Paid | **Apache-2.0** (more freedom, more to learn) |
| **Composer** | Package manager (PHP) | All PHP projects | Open Source | **MIT** (keep the lock file) |
| **Cargo** | Build and package tool (Rust) | All Rust projects | Open Source | **Apache-2.0** (comes with Rust) |
| **NuGet** | Package manager (.NET) | All .NET projects | Open Source | **Apache-2.0** (comes with .NET) |
| **Bundler / RubyGems** | Package manager (Ruby) | All Ruby projects | Open Source | **MIT** (keep the lock file) |
| **Bazel** | Build system for very large code | Hundreds of developers | Open Source | **Apache-2.0** (too heavy for normal teams) |
| **CMake** | Build tool (C, C++) | C and C++ projects | Open Source | **BSD-3** (own old-style language) |
| **Dev Containers** | Same workplace for everybody | Teams with several machines | Open Source | **MIT** (needs Docker) |
| **mise** | Tool versions per project | Right Node, Python or Java version in each folder | Open Source | **MIT** (mostly one maintainer) |
| **LocalStack** | AWS copy on your computer | Testing AWS code | Free Tier + Paid | **Proprietary since 2026** (the open project is archived; free plan only for non-commercial use, needs an account) |
