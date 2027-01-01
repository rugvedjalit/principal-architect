# Where, when and why: languages-more

One row for each tool in [`../languages-more.md`](../languages-more.md), which has the use, the price and the licence.

## 1. Languages

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **TypeScript** | All JavaScript projects | Always for new work | Finds mistakes while writing, JavaScript does not |
| **Kotlin** | Android, servers | Android app or Java company | Shorter and safer than Java; works with it |
| **Scala** | Data systems | Spark or strict rules | Strong types; hard to hire |
| **Swift** | Apple apps | iPhone app | Official and safe; little used elsewhere |
| **Dart** | Flutter apps | You chose Flutter | Easy to learn; only for Flutter |
| **C** | Devices, drivers | Very small chips | Runs everywhere; easy to make dangerous mistakes |
| **C++** | Games, devices, engines | Speed and existing code | Most power; Rust is safer for new work |
| **Elixir** | Chat, live systems | Very many connections | Faults stay small and it runs on; few people |
| **Erlang/OTP** | Phone networks | Must never stop | Proven for decades; Elixir is friendlier |
| **Gleam** | Trying | You like types and Erlang | Types that Elixir lacks in this form; very young |
| **Clojure** | Data-rich systems | Expert team | Little code for complex data; few people |
| **Haskell (GHC)** | Finance, research | Expert team | Very few mistakes slip through; few people |
| **OCaml** | Finance, compilers | Expert team | Strict and fast; few people |
| **F#** | Finance in .NET | .NET and much calculating | Short safe code beside C#; few people |
| **R** | Statistics | Studies and charts | Best statistics packages; Python for apps |
| **Julia** | Science | Heavy calculations | Fast without C; small community |
| **MATLAB** | Engineers | University or car maker uses it | Ready tool boxes; expensive, Python is free |
| **Zig** | System programs | You may take risks | Simpler than C++ and modern; not finished |
| **Lua** | Inside other programs | Small scripts in games or Nginx | Tiny and easy to build in |
| **Perl** | Existing systems | Only when it already runs | Strong with text; Python for new work |
| **COBOL** | Banks, government | Only when it already runs | Runs reliably for decades; people retire |
| **Visual Basic .NET / VB6** | Existing programs | Only when it already runs | Easy to read; C# gets the new functions |
| **Bash / PowerShell** | Server jobs | A few commands in order | Already on the server; longer jobs in Python |
| **Crystal** | Small services | You like Ruby and need speed | Reads like Ruby, runs like Go; few packages |
| **Nim** | Small tools | You like Python and need speed | Small fast programs; few users |
| **Mojo** | AI research | Trying | Python style on AI chips; young and not fully open |

## 2. Package and Build Tools

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **npm** | Node projects | Nothing special | Already there; pnpm saves space |
| **uv** | Python projects | New project | Very fast and installs Python too; replaces several tools |
| **Poetry** | Existing Python projects | Already there | Clear files; uv is faster |
| **Conda (Miniforge)** | Science | Parts in C or for graphics cards | Installs more than Python; uv for web apps |
| **Maven** | Java projects | Normal Java | Same order everywhere; Gradle is more flexible |
| **Gradle** | Android, large Java | Android, or slow builds | Faster with caching; harder settings |
| **Composer** | PHP projects | Always in PHP | The only usual way |
| **Cargo** | Rust projects | Always in Rust | Builds, tests and packages in one |
| **NuGet** | .NET projects | Always in .NET | Comes with .NET |
| **Bundler / RubyGems** | Ruby projects | Always in Ruby | Same versions everywhere |
| **Bazel** | Huge repositories | Hundreds of developers | Builds only changes in many languages; heavy |
| **CMake** | C and C++ projects | Several systems or compilers | All tools know it; odd language |
| **Dev Containers** | Teams | New people need days to start | Same workplace in minutes; needs Docker |
| **mise** | Developer computer | Several projects with other versions | One tool for all languages instead of one each |
| **LocalStack** | Tests of AWS code | Much AWS code, private trial | No AWS bill for tests; now needs an account |
