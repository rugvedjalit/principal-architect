# Where, when and why: languages-more

One row for each tool in [`../languages-more.md`](../languages-more.md), which has the use, the price and the licence.

## 1. Languages

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **TypeScript** | All JavaScript projects | Always for new work | Finds mistakes while writing, JavaScript does not |
| **Kotlin** | Android, servers | Android app or Java company | Shorter and safer than Java; works with it |
| **Scala** | Data systems | Spark or strict rules | Strong types and the home language of Spark; hard to learn and hard to hire, Kotlin is easier |
| **Swift** | Apple apps | iPhone app | Apple's own language, safer than the older Objective-C; little used outside Apple |
| **Dart** | Flutter apps | You chose Flutter | Easy to learn and quick to reload; hardly used outside Flutter |
| **C** | Devices, drivers | Very small chips | Runs everywhere; easy to make dangerous mistakes |
| **C++** | Games, devices, engines | Speed and existing code | Most power; Rust is safer for new work |
| **Elixir** | Chat, live systems | Very many connections | Faults stay small and it runs on; few people |
| **Erlang/OTP** | Phone networks | Must never stop | Proven for decades; Elixir is friendlier |
| **Gleam** | Trying | You like types and Erlang | Types that Elixir lacks in this form; very young |
| **Clojure** | Data-rich systems | Expert team | Needs little code for complicated data and can be changed while running; few people know it |
| **Haskell (GHC)** | Finance, research | Expert team | The compiler stops most mistakes; few people know it, so hiring is hard |
| **OCaml** | Finance, compilers | Expert team | Strict like Haskell but easier and fast; few people know it |
| **F#** | Finance in .NET | .NET and much calculating | Short safe code beside C#; few people |
| **R** | Statistics | Studies and charts | Best statistics packages; Python for apps |
| **Julia** | Science | Heavy calculations | Nearly as fast as C for mathematics and easy to read like Python; smaller community than Python |
| **MATLAB** | Engineers | University or car maker uses it | Ready tool boxes; expensive, Python is free |
| **Zig** | System programs | You may take risks | Simpler than C++ and modern; not finished |
| **Lua** | Inside other programs | Small scripts in games or Nginx | Tiny and made to be built into other programs; too small for a whole app |
| **Perl** | Existing systems | Only when it already runs | Strong with text; Python for new work |
| **COBOL** | Banks, government | Only when it already runs | Runs reliably for decades; people retire |
| **Visual Basic .NET / VB6** | Existing programs | Only when it already runs | Easy to read; C# gets the new functions |
| **Bash / PowerShell** | Server jobs | A few commands in order | Already on the server; longer jobs in Python |
| **Crystal** | Small services | You like Ruby and need speed | Reads like Ruby, runs like Go; few packages |
| **Nim** | Small tools | You like Python and need speed | Reads like Python but becomes a small fast program; few users, Go is the safer choice |
| **Mojo** | AI research | Trying | Python style on AI chips; young and not fully open |

## 2. Package and Build Tools

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **npm** | Node projects | Nothing special | Comes with Node.js, so nothing to install; pnpm is quicker and saves disk space |
| **uv** | Python projects | New project | Does the work of pip, venv and Poetry many times faster, and installs Python too; made by one company |
| **Poetry** | Existing Python projects | Only when the project already uses it | Keeps exact versions in clear files; uv does the same and is much faster |
| **Conda (Miniforge)** | Science | Parts in C or for graphics cards | Also installs parts that are not Python, such as graphics libraries; for web apps uv is lighter |
| **Maven** | Java projects | Normal Java | Every Java project looks the same, so new people find their way; Gradle is faster and freer |
| **Gradle** | Android, large Java | Android, or slow builds | Faster with caching; harder settings |
| **Composer** | PHP projects | Always in PHP | The only usual way in PHP, and it keeps exact versions; there is no rival to compare |
| **Cargo** | Rust projects | Always in Rust | Builds, tests and fetches packages in one tool, C++ needs several; no rival in Rust |
| **NuGet** | .NET projects | Always in .NET | Comes with .NET and holds nearly every package; no rival in .NET |
| **Bundler / RubyGems** | Ruby projects | Always in Ruby | Gives every computer the same versions; no rival in Ruby |
| **Bazel** | Huge repositories | Hundreds of developers | Builds only changes in many languages; heavy |
| **CMake** | C and C++ projects | Several systems or compilers | Every C++ tool and editor understands it; its language is odd, but rivals have less support |
| **Dev Containers** | Teams | New people need days to start | New people work in minutes with the same tools as all others; needs Docker and some memory |
| **mise** | Developer computer | Several projects with other versions | One tool for all languages instead of one each |
| **LocalStack** | Tests of AWS code | Much AWS code, private trial | No AWS bill for tests; now needs an account |
