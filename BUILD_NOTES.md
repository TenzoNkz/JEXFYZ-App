## Current package baseline — Build #174 RELEASED / VERIFIED — 2026-11-28

- Current published package: Build #174 / Actions run 46128979174 / job 140929762652 / source SHA c1408fff0fae10bf6b98237c4485c2c5fb77c368; terminal SUCCESS. Owner trigger Issue #51; all workflow steps 1–21 and cleanup 39–43 passed.
- Release ID 403010611 / tag jexfyz-latest; Release body, Release target, direct Git tag ref and corresponding-source marker all match the immutable package SHA. Exactly one APK and one matching source ZIP; step 21 fresh-download checks passed.
- Analyzer 157 info-level diagnostics / zero warnings-errors; Flutter tests 362/362; Android Gradle BUILD SUCCESSFUL in 2m41s (162 actionable tasks: 161 executed, 1 up-to-date). Native :app:testDebugUnitTest is NO-SOURCE; no native JUnit source tests ran.
- APK asset ID 803959642, 56,213,595 bytes, SHA-256 dc5576c0018175878ef708721ebcb77098cd1ab03c742be7a0cbe616d5c58288. Corresponding source ZIP asset ID 803959641, 3,340,231 bytes, SHA-256 5ed5e3dd18e6fc7bf42aae3b5c5dbe9ddaaad6fa0602a7889efdf85c66805968.
- One RSA-4096 production signer; DN CN=JE X FYZ, OU=JE X FYZ, O=JE X FYZ, L=Indonesia, ST=Central Java, C=ID; pinned certificate SHA-256 dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0. V1/V2/V3 verify on original and freshly downloaded APK.
- Android Gradle versionName remains exactly Telegram @horizontalzzz; Flutter version 1.0.0+3. Full attempt details, checksums and warnings are in APP_BUILD_REPORT.md.
- Non-blocking warnings: 157 analyzer info findings; 31 packages have newer versions outside constraints; Android/Kotlin/Gradle deprecations; three ELF libraries contain unobfuscated DWARF; JAR verifier notes missing timestamp and META-INF entries outside its JarInputStream signature view; one transient runner "Already watching path" diagnostic. No gate failed or was weakened.
- **Post-build owner visual update (2026-11-29):** the owner supplied a 691 × 1536 px Home / English / Light / disconnected screenshot labelled as the latest App. It shows the informational locked card without Connect/Hubungkan and retains the top-left Bluetooth entry point. This screenshot is REVIEWED for the changed Home lock-card state; the owner attributes it to the latest App, but the image contains no embedded source/build marker. The current repository Release remains Build #174 on source `c1408fff0fae10bf6b98237c4485c2c5fb77c368`.
- Physical installation/OEM coverage beyond the reviewed Home capture, remaining unshown App screens, native Floating Monitor, BLE/cooler discovery and commands, telemetry, Firmware interaction, thermal/electrical performance and OTA are not established by hosted CI or this screenshot. Cooler/hardware testing remains DEFERRED / NOT TESTED. Any new Build requires a fresh explicit owner command.

---

## Guarded App Build workflow security baseline — 2026-11-24 (source-only; no package built)

- **Source change:** commit `39c33cabe549a9199d118bafa6390ec21081daa6` hardens `.github/workflows/jexfyz-app-build-trigger.yml`. The four direct actions now pin to immutable, upstream-tag-verified commits: checkout v6 `d23441a48e516b6c34aea4fa41551a30e30af803`; setup-java v6 `d1374f8ac74474200d16ef8ecee22c7ae7a51880`; Flutter action v2 `1a449444c387b1966244ae4d4f8c696479add0b2`; Gradle setup v6 `8da46b539cd8fe6ab27ca75128919a18d757604c`.
- **Token/checkout boundary:** checkout uses `persist-credentials: false`; workflow token permissions default to none, with `contents: write` granted at the single guarded `build` job because that job creates/updates Release tag/assets. The explicit `GH_TOKEN` environment variable is injected only into the publish/final-verification steps, but this is not a true step-level permission boundary: GitHub documents that actions can access `github.token` even when it is not explicitly passed, and the job-level `contents: write` therefore applies to every step/action in this job. Static review did not identify explicit token injection outside the two Release steps; no post-hardening Build App run has exercised this workflow. A stricter future design could split read-only build/signing from a narrowly write-enabled publish job (requiring controlled cross-job artifact transfer) or use a minimal short-lived GitHub App token for Release operations. This is a separate hardening follow-up, not evidence of a token leak.
- **Composite action boundary:** Flutter action cache is disabled because the pinned composite itself references `actions/cache@v5` for Flutter/pub caches. This prevents that nested mutable ref from executing; the independently SHA-pinned Gradle setup retains its Gradle cache.
- **Signing-secret lifetime:** the preparation step receives only `ANDROID_KEYSTORE_BASE64` to decode the temporary keystore. The path alone (`ANDROID_KEYSTORE_FILE`) is placed in `GITHUB_ENV`. Store password, alias and key password are injected only into the Gradle APK build step and the V1/V2/V3 apksigner step. `GH_TOKEN` remains limited to Release publication and the final downloaded-asset verification.
- **Protected contracts retained:** issue-open/reopen trigger, repository-owner/title/body-token guard, serialized non-cancelling queue, dependency/analyzer/Flutter-test/Android unit-test/build/signing/certificate/tag/source-integrity/two-asset checks, and release publication semantics were not weakened or bypassed.
- **Regression coverage:** `test/github_actions_workflow_contract_test.dart` locks the trigger guard, immutable direct action SHAs, checkout credential persistence, token permissions, signing-secret scope, Release-token scope and key release gates.
- **Hosted source validation:** Validation Only run #56 / ID `45408666963` on source `9f40c6f73881133327b9227654617eb64c51f4e0` completed SUCCESS. Dart format precheck/final PASS (no auto-format patch/commit), analyzer completed with 107 info diagnostics and no warning/error findings, and Flutter tests passed **212/212**. This was a non-publishing validation run, not the guarded Build App workflow.
- **Boundary:** no APK was built, no Release/tag/asset changed, and no App Build issue was opened. Build #167 remains the latest published package; the runtime/device and visual acceptance boundaries are unchanged.

---

## Historical guarded App Build #165 — TERMINAL SUCCESS / RELEASE VERIFIED — 2026-11-16

- **Disposition: COMPLETED / SUCCESS.** Owner-authorized Issue #42 created exactly one guarded Build #165 run 43905426531 / job 133432846684, source SHA cbe8a8df5dfac7427dafca9b372beb3c3fa81b0d; all steps 1–21 and cleanup 39–43 completed successfully.
- **CI evidence:** Flutter 3.47.2 / Dart 3.13.2; Java 17; Gradle 9.3.1. App security/architecture audit and dependencies PASS; analyzer 107 info-level findings / 0 warnings / 0 errors; Flutter tests 205/205 PASS. Android Gradle BUILD SUCCESSFUL in 3m20s; 162 actionable tasks (161 executed, 1 up-to-date); native app JUnit tasks NO-SOURCE.
- **APK:** obfuscated release APK built with --obfuscate --split-debug-info=build/symbols; V1/V2/V3 signatures true, one signer, pinned certificate SHA-256 dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0. APK asset JEXFYZ-release.apk, ID 755548795, 55,881,819 bytes, SHA-256 1934f9223ea4d5ffbd540601c69157d13923b996c41cf0694128e19372809687. [Download APK](https://github.com/TenzoNkz/JEXFYZ-App/releases/download/jexfyz-latest/JEXFYZ-release.apk).
- **Matching source archive:** JEXFYZ-corresponding-source.zip, asset ID 755548797, 2,945,408 bytes, exact source cbe8a8df5dfac7427dafca9b372beb3c3fa81b0d, SHA-256 6f98df3633c00d74a7687697a3332a16606d7edea76f82d1a00d8d201e82bd29; embedded source marker and original/downloaded ZIP integrity passed. [Download source ZIP](https://github.com/TenzoNkz/JEXFYZ-App/releases/download/jexfyz-latest/JEXFYZ-corresponding-source.zip).
- **Release:** ID 403010611, tag jexfyz-latest, Release target/tag/source marker all match cbe8a8df5dfac7427dafca9b372beb3c3fa81b0d. Exactly two assets. Step 21 freshly downloaded both assets; hashes matched Release API digests, ZIP integrity passed, and downloaded APK V1/V2/V3 plus pinned certificate verification passed. Delivery is via GitHub Release assets; no Actions artifacts were created.
- **Bluetooth correction included:** Connection row prioritizes advertised name, falls back to platform name, and uses generic localized placeholder only when both are empty; the validated 205-test source is in this package. Firmware and BLE protocol were not changed.
- **Protected versions:** Flutter 1.0.0+3; Android Gradle versionName "Telegram @horizontalzzz" unchanged.
- **Warnings retained:** self-signed PKIX chain / META-INF signature coverage; Kotlin 2.2.20 and Firebase KGP future compatibility, Android Gradle properties and Gradle 10 deprecations, Notification priority deprecations, native ELF DWARF remains visible. Native App JUnit tasks were NO-SOURCE. These did not fail current gates.
- **Boundary:** hosted CI/release integrity only. Physical installation/OEM visual, actual BLE advertising/display, Firmware/BIN, Firebase, OTA/flash, long-session, thermal/electrical acceptance remain unverified. No Firmware/device operation was performed.
- Build #164, Build #163 and earlier failures/repairs remain below as history; do not rewrite prior results.

---
## Previous guarded App Build #164 — TERMINAL SUCCESS / RELEASE VERIFIED — 2026-11-16

- **Disposition: COMPLETED / SUCCESS.** Owner-authored Issue #41 created exactly one guarded Build #164 run `43863417641` / job `133285765871`, source SHA `a41baaf3bc53a02d72e12a4f3840f0c84c493497`; all steps 1–21 and cleanup 39–43 completed successfully.
- **CI evidence:** Flutter 3.47.2 / Dart 3.13.2; Java 17; Gradle 9.3.1. App security/architecture audit and dependencies PASS; analyzer PASS with 107 infos and zero warning/error diagnostics; Flutter tests 200/200 PASS. Android Gradle gate BUILD SUCCESSFUL in 2m35s; native app:testDebugUnitTest task was NO-SOURCE.
- **APK:** obfuscated release APK built; V1/V2/V3 signatures true; one RSA-4096 signer; pinned certificate SHA-256 `dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0`. APK asset `JEXFYZ-release.apk`, 55,881,819 bytes, SHA-256 `6553af0d07162e804bea838cbd1c391432471630db0de6d56bdd303c713eaa8c`.
- **Matching source archive:** `JEXFYZ-corresponding-source.zip`, 2,944,808 bytes, source commit a41baaf3bc53a02d72e12a4f3840f0c84c493497, SHA-256 `1c15f4bc5bfe112594212f42eea925514a7ab138071915c9fe486f6c909bb576`.
- **Release:** ID 403010611, tag `jexfyz-latest`, tag/Release/source all match a41baaf3bc53a02d72e12a4f3840f0c84c493497. Exactly two assets. Step 21 re-downloaded both assets, matched SHA-256 byte identity, and re-verified APK V1/V2/V3 signature/certificate. [Open release](https://github.com/TenzoNkz/JEXFYZ-App/releases/tag/jexfyz-latest).
- **Protected versions:** Flutter version `1.0.0+3`; Android `versionName "Telegram @horizontalzzz"` unchanged.
- **Warnings retained:** self-signed cert/PKIX trust warnings, no signing timestamp (validity through 2054-02-05), upstream META-INF entries not protected by APK signature, Kotlin 2.2.20/Firebase KGP future Flutter compatibility warning, Gradle deprecations for future Gradle 10, and native ELF DWARF visibility warning. These did not fail current gates; no warning is represented as fixed.
- **Boundary:** hosted CI/release integrity only. Physical installation/OEM visual, BLE field behavior, Firmware/BIN, Firebase, OTA/flash and thermal/electrical acceptance remain unverified. No Firmware/device operation was performed.
- Build #163 and every earlier failure/repair record are retained below as history; do not rewrite them as part of this current-state update.

---

## Latest guarded App Build #163 — terminal SUCCESS / Release verified — 2026-11-15

- Owner trigger Issue #40; Actions run `43679305537`, workflow 374946166, attempt 1; job `132706236782`; immutable source `9466e8eeb269da5bc8806f0df1d4212cf24e1746`.
- All required steps 1–21 and post-job cleanup 39–43 SUCCESS. Analyzer 118 info / 0 warning / 0 error; Flutter tests 197/197.
- Android Gradle gate BUILD SUCCESSFUL in 2m43s (162 actionable tasks: 161 executed, 1 up-to-date); native App Kotlin/Java test tasks NO-SOURCE.
- Release ID `403010611`, tag `jexfyz-latest`, target exact build SHA. APK 55,881,819 bytes / SHA-256 `97c7cf99bef5d89f82b13d8f1c4b3c02dede541c2642a751ba61c8f9290a245c`; matching source ZIP 2,943,100 bytes / SHA-256 `866117d208d38d2c04a2f7f097b5dc8941850a16bd52172a35d761af71334c00`. Exactly two assets, freshly downloaded and checksum/ZIP/signature verified.
- V1/V2/V3 signature validation and one-signer pinned fingerprint `dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0) passed. Certificate remains self-signed / PKIX chain untrusted. Kotlin 2.2.20 upcoming support drop, deprecated Android Gradle properties and unobfuscated native ELF DWARF warnings remain documented.
- Android `versionName "Telegram @horizontalzzz"` preserved. No Firmware/BIN/Firebase/OTA/flash/device operations performed.


> The following Build #163 step-by-step entries are historical in-progress snapshots captured before the run closed. The terminal SUCCESS evidence above supersedes their pending/active wording.

---

## Historical progress snapshot — Build #163 — Release publication — 2026-11-15

- Run `43679305537`, job `132706236782`, Issue #40, immutable source `9466e8eeb269da5bc8806f0df1d4212cf24e1746`, attempt 1.
- Steps 1–19 SUCCESS, including Android Gradle, obfuscated release APK build, V1/V2/V3 signing enforcement, certificate verification, and corresponding source ZIP packaging.
- Step 20 GitHub Release publish IN_PROGRESS; step 21 downloaded-asset identity/checksum/signature verification pending. Do not call the package released until step 21 passes and live tag/assets match.
- Exact analyzer/test/Gradle log counts, asset hashes and sizes await terminal job logs/API verification.

---

## Historical progress snapshot — Build #163 — obfuscated APK build — 2026-11-15

- Run `43679305537`, job `132706236782`, Issue #40, immutable source `9466e8eeb269da5bc8806f0df1d4212cf24e1746`, attempt 1.
- Steps 1–14 SUCCESS, including Android Gradle gate. Step 15 `flutter build apk --release --obfuscate --split-debug-info=build/symbols` IN_PROGRESS; steps 16–21 pending.
- Exact analyzer/test/Gradle totals await full job log retrieval after completion. Continue only this run.
- Build #162 remains the latest published package until all #163 release and downloaded-asset checks pass.

---

## Historical progress snapshot — Build #163 — Android Gradle gate — 2026-11-15

- Run `43679305537`, job `132706236782`, Issue #40, immutable source `9466e8eeb269da5bc8806f0df1d4212cf24e1746`, attempt 1.
- Steps 1–13 SUCCESS (including security/architecture audit, dependencies, analyzer and Flutter tests). Step 14 Android Gradle gate IN_PROGRESS; steps 15–21 pending.
- Full job logs are not yet available while active; exact analyzer/test totals remain pending terminal log retrieval. Do not infer these from prior runs. Continue only this run.
- Build #162 remains the current Release baseline until #163 completes every mandatory gate and downloaded-asset verification.

---

## Historical progress snapshot — Build #163 — Java setup — 2026-11-15

- Trigger Issue #40, exact owner/title/token guard, opened once by TenzoNkz. Exactly one Actions run exists: #163 / run `43679305537`, job `132706236782`, attempt 1; immutable source SHA `9466e8eeb269da5bc8806f0df1d4212cf24e1746`.
- Runner ubuntu-24.04 allocated. Steps 1–2 SUCCESS; step 3 Set up Java 17 IN_PROGRESS; steps 4–21 pending. No downstream results or release mutation claimed yet. Continue only this run.
- Latest App code Validation Only #19 / run `43677560315` tested `8fca2ecebf8b2ffb83fc9475a817c832f8269dc5`: formatter clean, analyzer 118 infos / 0 warnings / 0 errors, Flutter 197/197. Commit `fc39de16a5480347ce13083760424a309957c311` is a formatter-only line-wrap adjustment in a test assertion.
- Build #162 / run `43430275967` remains latest published baseline / Release ID `403010611` / tag `jexfyz-latest`, target source `6854d8eb58a5f077cbc99749a35d37a4f55b8efa`. Do not call #163 successful/released before every step 1–21, cleanup and downloaded-asset checks pass.
- Preserve Android `versionName "Telegram @horizontalzzz"`. No Firmware/BIN/Firebase/OTA/flash/device work.

---

## Current verified App release — Build #162 SUCCESS (2026-11-13)

- **Run / job:** [Build #162 / Actions run 43430275967](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/43430275967), job `131901744336`, attempt 1; terminal SUCCESS. Required workflow steps 1–21 and post-job cleanup 39–43 succeeded.
- **Immutable package source:** `6854d8eb58a5f077cbc99749a35d37a4f55b8efa`. Release ID `403010611` and tag `jexfyz-latest` target this exact SHA.
- **Hosted validation:** security/architecture audit passed; Dart analyzer **23 info-level findings / 0 warnings / 0 errors**; Flutter suite **188/188 passed**; Android Gradle `:app:testDebugUnitTest` gate **BUILD SUCCESSFUL in 3m56s**.
- **Native Android caveat:** Kotlin/Java JUnit compile, resource processing and test tasks were `NO-SOURCE`; no native Android App JUnit test case executed. Kotlin Notification-priority and Gradle 10 deprecation notices remain non-blocking.
- **APK:** `JEXFYZ-release.apk`, obfuscated with split debug info; **55,881,819 bytes**; SHA-256 `56c08bd490e52a8616627613675141a91c14ab6893cca0e1e54d5e5ac1a053f2`. [Download APK](https://github.com/TenzoNkz/JEXFYZ-App/releases/download/jexfyz-latest/JEXFYZ-release.apk).
- **Corresponding source ZIP:** **2,933,316 bytes**; SHA-256 `86bd61edfe59acd6063367f7b8704356d2bf192d8c55c150f0f0e6b6285db42e`. [Download source ZIP](https://github.com/TenzoNkz/JEXFYZ-App/releases/download/jexfyz-latest/JEXFYZ-corresponding-source.zip). The downloaded ZIP integrity and source marker passed.
- **Release signing:** original and downloaded APKs passed V1/JAR, V2 and V3 verification with one signer and pinned certificate SHA-256 `dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0`. The certificate is self-signed; it is not publicly CA-trusted.
- **Included source changes:** exact lowercase About handle, Usage Statistics presentation/selector/timeline/readout changes and the Floating Monitor Fan glyph correction are included in this package.
- **Protected version:** Android Gradle `versionName "Telegram @horizontalzzz"` remains unchanged; Flutter version is `1.0.0+3`.
- **History:** Build #160 and #161 remain failed historical attempts; preserve their diagnostics in APP_BUILD_REPORT.md. Build #162 is the verified success, not a reason to rewrite earlier failures.
- **Formatter/visual boundary:** the release workflow has no Dart formatter step; no formatter result is claimed. Build #162 installation by the owner and actual 350-dp/420-dp, EN/ID, Light/Dark screenshots remain **NOT VERIFIED**. App CI does not prove physical BLE, cooling/thermal/electrical, Firmware, BIN, Firebase, OTA, flash or OEM behavior.

---

## Previous verified App release — Build #159 SUCCESS (2026-11-13)

- **Run:** [43376503987](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/43376503987), job 131724120379, attempt 1, immutable source SHA `cdca38b9e4f2f99006db8feae40c07c6f9bdfb0a`. All required workflow steps 1–21 and cleanup 39–43 passed.
- **Validation:** security/architecture audit passed; Dart analyzer **23 infos / 0 warnings / 0 errors**; Flutter suite **187/187 passed**; Android Gradle **BUILD SUCCESSFUL in 2m51s**.
- **Native Android coverage caveat:** `:app:compileDebugUnitTestKotlin`, `:app:compileDebugUnitTestJavaWithJavac`, `:app:processDebugUnitTestJavaRes` and `:app:testDebugUnitTest` were `NO-SOURCE`; no native Android app JUnit cases executed. Kotlin has deprecated Notification priority and duplicate branch condition warning at `FloatingMonitorService.kt:738`; Gradle reports deprecation ahead of Gradle 10.
- **APK:** `JEXFYZ-release.apk`, release obfuscated with `--obfuscate --split-debug-info=build/symbols`; **55,914,587 bytes**; SHA-256 `02bef5960e0b23bea360d2cf8a0532e7dbd202e05f5420e055c98b4dc7a61321`. [Download APK](https://github.com/TenzoNkz/JEXFYZ-App/releases/download/jexfyz-latest/JEXFYZ-release.apk).
- **Source ZIP:** `JEXFYZ-corresponding-source.zip`; **2,932,978 bytes**; SHA-256 `5dbb29ebc7629775835bc65d655069a1a077f6d3240114387c965b5ad4789558`. [Download source ZIP](https://github.com/TenzoNkz/JEXFYZ-App/releases/download/jexfyz-latest/JEXFYZ-corresponding-source.zip).
- **Release parity:** Release ID 403010611 and tag `jexfyz-latest` point to exact tested source SHA `cdca38b9e4f2f99006db8feae40c07c6f9bdfb0a`. Exactly one APK + one matching source ZIP. Re-downloaded byte hashes, ZIP integrity/source marker and downloaded APK signature/certificate all verified.
- **Signing:** V1/V2/V3 verified on generated and downloaded APK; exactly one RSA-4096 signer; JE X FYZ DN; pinned certificate SHA-256 `dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0`. Self-signed / PKIX trust-chain failure caveat remains; not publicly CA-trusted.
- **Source changes included:** four owner-approved App UI refinements from source commit `a5d45866bb244a2f260330a0e2ea332c391a9fcd`; test-only About Indonesian role assertion repair `2c75c5b96db21937ec66c46f954d672a45384a7f`.
- **History:** Build #158 / run 43375621769 remains FAILED (185 pass / 2 stale About role assertion failures), no artifact. Only two test assertions were corrected; Build #159 validates them at 187/187. See APP_BUILD_REPORT.md; do not rewrite the failed attempt.
- **Protected version:** Android Gradle `versionName "Telegram @horizontalzzz"` unchanged; Flutter version 1.0.0+3.
- **Formatter/cache caveat:** workflow has no Dart formatter step; no `dart format` result is claimed. Optional cache writes lacked writable token scope but post actions and cleanup remained successful.
- **Next:** owner installs #159 and performs actual screenshot/physical acceptance at 350-dp/420-dp, portrait/constrained height, EN/ID and Light/Dark, including BLE reconnect and Lock Voltage behavior. Firmware compile/BIN, Firebase, OTA/flash, NVS/rail/LED, cooling/electrical and OEM visual acceptance remain NOT RUN / UNVERIFIED.

---

## Build #152 — Flutter test gate failure (2026-11-12)

- Run `43144337555`, job 130938510090, tested source `04ec48a53bef308f0817470d2d758697a1592cc4`. Analyzer passed; Flutter suite reported **171 passed / 5 failed**; Android/ APK/Release steps skipped; no artifact.
- Five issues were three stale source-contract assertions, one localization-copy assertion in the wrong file/casing, and one Statistics widget test that had no isolated viewport. Three test-only repairs were committed and then all **176/176** tests passed in Build #153.
- Do not rewrite Build #152 as success. Exact diagnostics and repair hashes are preserved in APP_BUILD_REPORT.md.

---

## Previous verified App release — Build #151 SUCCESS (2026-11-12)

- **Run:** [43080954412](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/43080954412), job 130733048413, attempt 1, source SHA `e383924067b7ab2da27f2e41f21232cfb7144ec0`. All workflow steps 1–21 and cleanup 39–43 passed.
- **Validation:** security/architecture audit passed; Dart analyzer **23 infos, 0 warnings/errors**; Flutter suite **171/171 passed**; Android Gradle gate **BUILD SUCCESSFUL in 3m01**. Native Android app JUnit compile/test tasks were `NO-SOURCE`; no Android native JUnit test cases executed.
- **APK:** `JEXFYZ-release.apk`, release/obfuscated with `--obfuscate --split-debug-info=build/symbols`; **55,881,819 bytes**; SHA-256 `4e69ee9bdbc716fc7dfe9679fd630e5ddde8694c61a5b618450026eae83f0935`. [Download APK](https://github.com/TenzoNkz/JEXFYZ-App/releases/download/jexfyz-latest/JEXFYZ-release.apk).
- **Source ZIP:** `JEXFYZ-corresponding-source.zip`; **2,923,217 bytes**; SHA-256 `2ad9f745196665e667fdff02ae0d92900665667ee2358f57d14b7e0da0273ac1`. [Download corresponding source](https://github.com/TenzoNkz/JEXFYZ-App/releases/download/jexfyz-latest/JEXFYZ-corresponding-source.zip).
- **Release parity:** Release ID 403010611 and tag `jexfyz-latest` target exact source SHA `e383924067b7ab2da27f2e41f21232cfb7144ec0`. Exactly one APK + one matching ZIP; downloaded bytes, both SHA-256 values, ZIP integrity and embedded source marker were verified.
- **Signing:** V1/V2/V3 verified on original and downloaded APK; one signer; RSA 4096; JE X FYZ DN; pinned cert SHA-256 `dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0`. Android `versionName "Telegram @horizontalzzz"` unchanged; app version 1.0.0+3.
- **Warnings:** native Android JUnit `NO-SOURCE`; Kotlin 2.2.20 future compatibility warning; Gradle 10/plugin deprecations; native ELF DWARF debug info; self-signed/PKIX/no-timestamp jarsigner warnings despite successful pinned-cert and V1/V2/V3 checks. CI does not establish device acceptance.
- **Scope boundary:** Build #151 proves hosted App QC and release only. Firmware compile/BIN/Firebase/OTA/flash, physical BLE/device/NVS/rail/LED, thermal/electrical and owner/OEM visual acceptance remain NOT RUN / UNVERIFIED.

---

## Previous verified App release — Build #149 SUCCESS (2026-11-11)

- **Run:** 42967289995, job 130347345586, source SHA 0507e3e11b67b8f8d042e49b74cc14a53bfc4f21. All 21 required steps and cleanup 39–43 succeeded.
- **Validation:** security/architecture audit passed; analyzer 23 infos, zero warnings/errors; Flutter tests 166/166 passed; Android Gradle gate BUILD SUCCESSFUL in 3m04. Native app JUnit compile/test tasks were NO-SOURCE.
- **Cursor fix:** the selected-time readout now remains visible in Scaffold.bottomNavigationBar after scrolling/tapping the Peltier timeline. The widget test for Waktu dipilih passed.
- **APK:** JEXFYZ-release.apk, 55,881,819 bytes; SHA-256 84a9165f67420e99d6ae7585340e0ef7e29e80de1d413fbc9c7352866d0670d5; download https://github.com/TenzoNkz/JEXFYZ-App/releases/download/jexfyz-latest/JEXFYZ-release.apk.
- **Source ZIP:** JEXFYZ-corresponding-source.zip, 2,918,953 bytes; SHA-256 521a06c1f804a3f04a9b0f7165796e806c60bbd9e027c9986ff91e5f2e326782; download https://github.com/TenzoNkz/JEXFYZ-App/releases/download/jexfyz-latest/JEXFYZ-corresponding-source.zip.
- Release ID 403010611, tag jexfyz-latest targets the exact tested SHA. Exactly one APK plus one source ZIP. Gate 21 download/checksum/source marker/ZIP integrity/downloaded APK signature verification passed.
- Production certificate: RSA 4096; DN CN=JE X FYZ, OU=JE X FYZ, O=JE X FYZ, L=Indonesia, ST=Central Java, C=ID; SHA-256 dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0. V1/V2/V3 all verified on original/downloaded APK.
- Android versionName "Telegram @horizontalzzz" preserved; app version 1.0.0+3.
- Warnings: native Android JUnit tasks NO-SOURCE; Kotlin 2.2.20 compatibility/Built-in Kotlin warning; Gradle 10 deprecations; native ELF DWARF debugging symbols; jarsigner trust-chain/META-INF warnings although pinned certificate and apksigner schemes passed; cache writes denied; 29 package updates constrained.
- Open performance gaps: full summary recomputed per one-second flush, unbounded SQLite write queue, long-session CPU/memory/backpressure, animation lifecycle and 60–120-Hz stress tests. No field/device/Firmware validation inferred.

---
## Build #149 — Android gate passed; APK build active (2026-11-11)

- Run 42967289995, job 130347345586, source SHA 0507e3e11b67b8f8d042e49b74cc14a53bfc4f21.
- Steps 1–14 success, including analyzer, Flutter tests and Android Gradle gate. Step 15 release APK build in_progress; steps 16–21 pending. No release asset yet.
- Pinned cursor readout panel and its existing tapped-Peltier-lane widget regression are included in passing Flutter tests.
- Open performance risks remain: full summary recompute per 1Hz flush; unbounded SQLite queue/backpressure; long-session CPU/memory and animation lifecycle/60–120-Hz stress.
- Preserve Android versionName Telegram @horizontalzzz; no Firmware/BIN/Firebase/OTA/flash/device operations.

---
## Active guarded attempt — Build #149 (2026-11-11)

- Run 42967289995, job 130347345586, source SHA 0507e3e11b67b8f8d042e49b74cc14a53bfc4f21, issue event, attempt 1.
- Issue #33 exact guarded trigger closed/reopened once. One run exists.
- Initial steps 1–3 passed; Flutter setup step 4 in progress; no analyzer/test results or artifacts yet.
- Source includes pinned Statistics selected-cursor readout repair f56b2a9a4893a1a0810cfdfb38524fd79df87d05; existing widget test still validates Waktu dipilih after tapping Peltier lane while scrolled.
- #144–#148 failed before packaging; Build #143 remains latest Release. Performance risks remain: full-session recompute per 1Hz flush; unbounded SQLite queue/backpressure; long-session CPU/memory; animation lifecycle/60–120-Hz stress.
- Keep all workflow gates and Android versionName Telegram @horizontalzzz; App-only scope.

---
## Build #144–#148 failure summary and cursor repair — pre-build #149 (2026-11-11)

- #144 run 42943589237/job 130270923510/source e1d624bc0990ed3552ebbefaac1164cf025b794f: analyzer failed with 12 errors, 3 warnings and 25 infos; malformed helper/method scope/named arguments in usage_statistics.dart.
- #145 run 42944293567/job 130273243595/source 264469a80b49f70a09f2d705b6ad339ae3ba5fe4: analyzer failed on double? passed to double plus redundant ! warning.
- #146 run 42944693211/job 130274555621/source d5bc688cc14243cd944f2d8d653bbcb59d2805fe: analyzer passed (23 infos); Flutter 161/5. Failures were fractional max-height precision, obsolete 16ms timer source assertion, stale LED/Peltier UI source contracts, and Peltier cursor label.
- #147 run 42946048711/job 130278994451/source ad21a36ab496e5323fa35ba090121eda359107a4: analyzer passed (23 infos); Flutter 164/2. Stale LED maxWidth assertion and cursor label remained.
- #148 run 42946808657/job 130281466870/source 8662d7d0f4b8a67521e0a80c7fdd95656cc84235: analyzer passed (23 infos); Flutter 165/1. Only selected cursor readout remained absent after tapping Peltier chart. None of #144–#148 produced an APK or Release update.
- **Root cause/fix:** _sharedCursorReadout sat as an early child inside the lazy ListView and could be unmounted when scrolling to Peltier. Source commit f56b2a9a4893a1a0810cfdfb38524fd79df87d05 moves the selected state into a conditional Scaffold.bottomNavigationBar; unselected helper remains in ListView. Existing Listener/tap-up/drag interaction and widget assertion remain intact.
- New code is NOT YET HOSTED-VALIDATED. Do not claim fixed until the full Flutter test gate passes.
- Remaining performance gaps: full-session summary recompute per one-second batch; unbounded/unbatched SQLite write queue; long-session CPU/memory/backpressure and animation lifecycle/60–120-Hz tests.
- Keep Android versionName "Telegram @horizontalzzz", App-only scope.

---
## Build #148 cursor widget test still failing — hit-area expansion committed (2026-11-11)

- Run 42946808657, job 130281466870, source 8662d7d0f4b8a67521e0a80c7fdd95656cc84235. Analyzer 23 infos, zero warnings/errors; Flutter 165 passed / 1 failed; Android/release skipped.
- LED 312dp contract and all earlier #146/147 test repairs pass. Only cursor readout test remains.
- Follow-up commit 98dd3657d225292a1d1f395693ad7f02d65b240d expands the lane using SizedBox.expand and adds onTapUp update, retaining keyed Listener onPointerDown and horizontal drag. Hosted validation pending.
- Cursor Listener source 2963faaf8052aa3cca791a0f66d43f0d13800c87; test key 8ba15dd2647f96a407efda82ae8ae2ec0e0bc676. Do not claim cursor fix passes before next workflow.
- Risks remain: full summary recompute every 1Hz batch, unbounded recorder queue, long-session CPU/memory/backpressure, animation lifecycle/60–120-Hz tests.

---
## Active App QC — Build #148 (2026-11-11)

- Run 42946808657, job 130281466870, source SHA 8662d7d0f4b8a67521e0a80c7fdd95656cc84235.
- Steps 1–3 passed; step 4 Flutter setup in progress; later gates pending.
- Includes #147 follow-up: compact LED width assertion 312dp; keyed opaque Listener sets Statistics cursor at pointer-down, keeps horizontal drag; test targets Listener hit-area key.
- #147 analyzer passed (23 infos, zero warnings/errors); Flutter 164 passed / 2 failed; no downstream APK or Release.
- Risks remain: selected summary recompute each 1Hz batch; unbounded/unbatched SQLite queue; long session CPU/memory/backpressure; animation lifecycle/60–120-Hz tests.

---
## HISTORICAL Build #147 Flutter suite — two remaining tests repaired

## Active App QC — Build #147 (2026-11-11)

- Run 42946048711, job 130278994451, source SHA ad21a36ab496e5323fa35ba090121eda359107a4, issue-triggered attempt 1.
- Steps 1–3 passed; step 4 Flutter setup in progress; later gates pending. No artifact.
- Includes Build #146 repair commits: 4028949dca6c2f5ced55f54861b6c5197426c1dd; fb845d88567503de4a78668c2b6b08eeb61de5e5; b1609b01d4dee470b96e2030cb5583df1efc1351.
- #146 analyzer passed 23 info only; Flutter failed 161/5. Steps 14–21 skipped; no Release mutation.
- Risks remain: full summary recompute each 1Hz batch; unbounded/unbatched SQLite queue; long-session CPU/memory/backpressure; animation lifecycle and 60–120-Hz stress tests.

---
## HISTORICAL Build #147 pre-trigger ready — Build #146 Flutter tests repaired (2026-11-11)

- Candidate main before this checkpoint: 245f9870f7bd75b1c7f18827a4f4fb6ae5588b4b; latest executable code/test commit b1609b01d4dee470b96e2030cb5583df1efc1351.
- #146 run 42944693211/job 130274555621: analyzer 23 infos, zero warnings/errors; Flutter suite 161 passed / 5 failed; Android/build/signing/source/Release/download skipped. No #146 artifact.
- Fixes: round LED picker max height; replace stale fixed-16ms animation contract with vsync/Ticker checks; ensure full Peltier timeline lane is visible before cursor tap; update old LED and Peltier UI contracts to current compact sizes.
- Preflight: no active run/queued job, no open PR, issue #33 exact OPEN title/token, workflow issue-only guard unchanged, versionName preserved, tree complete. #143 remains current published baseline.
- Explicit Build App authorization permits one guarded retry; capture new source SHA/run/job and don't duplicate.
- Risk register unchanged: summary full recompute per 1-second batch; unbounded/unbatched SQLite writes; long-session CPU/memory/backpressure; animation lifecycle/60–120-Hz test coverage.

---
## Build #146 Flutter test failure — five concrete repairs committed (2026-11-11)

- Run 42944693211, job 130274555621, source d5bc688cc14243cd944f2d8d653bbcb59d2805fe. Analyzer passed (23 info only); Flutter suite 161 passed / 5 failed; Android and Release steps skipped.
- Exact failures: max-height exact double (245.99999999999997 vs 246); outdated storage contract expected a fixed 16ms timer; old LED picker contract expected 22sp/42dp; cursor lane could be partially visible when tapped; old Peltier contract expected 24/17sp and larger buttons.
- Repairs: 4028949dca6c2f5ced55f54861b6c5197426c1dd rounds bounded LED max height to whole dp; fb845d88567503de4a78668c2b6b08eeb61de5e5 asserts Ticker/vsync animation instead of fixed timer and ensures chart lane fully visible before tap; b1609b01d4dee470b96e2030cb5583df1efc1351 refreshes LED/Peltier source contracts to current compact sizes.
- New hosted validation pending. Do not claim #146 produced a package; no artifact.
- Performance gaps persist: full-session recompute per 1Hz batch; unbounded/unbatched SQLite queue; long-session CPU/memory/backpressure; animation lifecycle/60–120-Hz testing.

---
## HISTORICAL App QC — Build #146 before Flutter test failure (2026-11-11)

- Run 42944693211, job 130274555621, source SHA `d5bc688cc14243cd944f2d8d653bbcb59d2805fe`. Steps 1–2 success; step 3 Java setup in progress.
- Includes repairs for #144 helper/method scope, timeline widget key, imports and #145 nullability/path assertion.
- #144 ended at analyzer (12 errors, 3 warnings); #145 ended at analyzer (1 error, 1 warning). Neither reached Flutter tests/Android/APK/Release.
- Existing performance risks remain: full selected-session summary recomputation every one-second batch, unbounded/unbatched recorder queue, long-session CPU/memory/backpressure, animation lifecycle/60–120-Hz tests.

---
## Build #145 analyzer failure — follow-up nullable-field fix committed (2026-11-11)

- Run 42944293567, job 130273243595, source `264469a80b49f70a09f2d705b6ad339ae3ba5fe4`. Steps 1–11 passed, step 12 failed with 1 error, 1 warning, 23 infos; downstream gates skipped.
- #144 structural errors (helper method scope, action parameter, cursor methods and timeline key) are now resolved in the #145 analyzer log.
- Remaining error: class painter field `referenceValue` did not flow-promote through the field null check before passing to `yFor(double)`. Warning: unnecessary `path!` in the else branch after a branch predicate already establishes non-null.
- Fix commit `250d2a031667c0b7ceab98e3077a35a97408d8ce`: local alias `reference` is null-checked then passed to `yFor`; redundant path assertion removed. Read-back verified; no hosted revalidation yet.
- A new guarded retry is authorized by the original Build App command after current preflight. Keep all original gates and risk register.

---
## Active validation — Build #145 (2026-11-11)

- Run 42944293567, job 130273243595, immutable source `264469a80b49f70a09f2d705b6ad339ae3ba5fe4`; issue-triggered attempt 1.
- Steps 1–3 success; Step 4 Flutter setup in progress; later gates pending. No package yet.
- Repair commits: `80b8874c9d851d1422009cfdbb85f33eec74f8b2` and `1e04495416426ea5f4b3c9280704b1deee9a821c`.
- #144 stopped at analyzer; 12 errors, 3 warnings, 25 infos. No downstream test/build/release. Root cause was cursor helpers embedded in `_messageState` parameter list plus missing key forwarding on timeline widget.
- Known open performance gaps: selected-session full-summary recompute each one-second UI batch; unbounded/unbatched recorder write queue; long-session CPU/memory/backpressure; animation lifecycle/60–120-Hz testing. Do not claim these are solved by normal CI gates.

---
## Build #144 analyzer failure — concrete App repair committed, hosted retry pending (2026-11-11)

- Run 42943589237, job 130270923510, source `e1d624bc0990ed3552ebbefaac1164cf025b794f`. Steps 1–11 success, step 12 analyzer failure, downstream 13–21 skipped; no package/Release mutation.
- Analyzer: 40 findings = 12 errors, 3 warnings, 25 infos. Core failure: cursor helper methods were inserted inside the _messageState named parameter list; action became undefined, helpers were out of class scope, parser/private-parameter errors cascaded. Timeline widget constructor also did not accept `key`.
- Repairs: commit `80b8874c9d851d1422009cfdbb85f33eec74f8b2` moves helpers back to class scope, restores optional action parameter, forwards key in timeline widget, removes unused previousY and unnecessary non-null assertion. Commit `1e04495416426ea5f4b3c9280704b1deee9a821c` removes redundant imports. Read-back confirms changes; no Flutter toolchain means no local analyzer/test evidence.
- Next guarded retry is authorized under same owner Build App command. Preflight must re-confirm #144 terminal, issue #33 guard, no active run/PR and exact repaired source SHA. Never weaken tests.
- Still open: incremental summary optimization, SQLite queue bounds/backpressure and long-session CPU/memory, animation lifecycle/60–120-Hz test coverage.

---
## Active guarded release attempt — Build #144 (2026-11-11)

- Run 42943589237, job 130270923510, workflow 374946166, issue event, attempt 1; source SHA `e1d624bc0990ed3552ebbefaac1164cf025b794f`.
- Issue #33 exact guarded trigger closed/reopened once. Exactly one run created; no duplicate.
- Initial runner status in_progress at step 1 Set up job; no later result/artifact at this checkpoint.
- Candidate source includes compact Peltier/LED overlays, six-metric Usage Statistics, Peltier telemetry, synchronized cursor, interpolation/decimation, one-second page refresh and new tests.
- Open risk register: selected-session summary recompute per one-second batch, unbounded/unbatched SQLite recorder queue, long-session CPU/memory/backpressure and animation lifecycle/60–120-Hz stress tests. Not independently validated by a passing CI run.
- Keep every existing gate. Preserve Android versionName `Telegram @horizontalzzz`; App-only scope.

---
## Current candidate — guarded Build App requested (2026-11-11)

- Owner command: explicit `Eksekusi Build App!`; one new guarded issue-triggered App Build/QC attempt is authorized, without weakening gates.
- Candidate main before this documentation checkpoint: `18787069be826cad3027dc1a1eb9952cfaf92641`; latest executable source/test commit `33fe9a545d7a8594e6e3a5119d3b1f564a93d868`.
- New App changes since Build #143: compact Peltier and LED overlays; Peltier telemetry state and seeded baseline; six synchronized Usage Statistics charts; shared cursor, temperature interpolation, discrete operating-state lanes, HOT freshness bound and display decimation; one-second UI batch refresh. Widget and Statistics regression source added.
- Open risk register: selected-session full summary is recomputed per one-second batch; SQLite serialized write queue remains unbounded/unbatched; long-session CPU/memory/backpressure and animation lifecycle/60–120-Hz stress tests incomplete. Current local session has no Flutter/Dart/Gradle, so no local format/analyzer/test execution. Hosted workflow is now the authorized validation path; these risks must remain in final report even if gates pass.
- Preflight: workflow blob `9dc1e61ba49f19cad4edbb99a832d5333d9f0f12`, issue-only exact guard, issue #33 OPEN exact, no active Actions run/open PR. Release baseline Build #143 / tag SHA `121ef9e0f5ed6a0003837d32e4c8b1701f38631a`.
- Keep Android `versionName "Telegram @horizontalzzz"`; App-only scope.

---
## Current verified App release — Build #143 SUCCESS (2026-11-10)

- **Latest verified package:** Build #143 / run 42783474515, job 129718855331, final conclusion success; all 21 workflow gates and cleanup passed.
- **Exact App source:** 121ef9e0f5ed6a0003837d32e4c8b1701f38631a; the jexfyz-latest tag / Release ID 403010611 targets that same SHA. Main's later documentation checkpoints do not alter the tested App source.
- **Validation:** security/architecture audit passed; analyzer 25 info-only, zero warnings/errors; Flutter tests 159/159 passed. Android Gradle :app:testDebugUnitTest returned NO-SOURCE; no native Android app JUnit tests ran, even though the Gradle gate completed successfully.
- **Build/signing:** Flutter release build used --obfuscate --split-debug-info=build/symbols; production APK one signer, RSA 4096, V1/V2/V3 all verified. Pinned certificate SHA-256 dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0; expected JE X FYZ DN matched. Same checks passed on the downloaded Release APK.
- **APK asset:** JEXFYZ-release.apk, 55,685,211 bytes, SHA-256 65d001c7a8df708dd35d5c80665c4cb7e377d47f11bdb675022c00817b251cd0; download https://github.com/TenzoNkz/JEXFYZ-App/releases/download/jexfyz-latest/JEXFYZ-release.apk.
- **Source asset:** JEXFYZ-corresponding-source.zip, 2,911,348 bytes, SHA-256 b7682a0d73a1d494d5d187481115480465bdb6aaf3fa9db79fcebca8279e4fc6; download https://github.com/TenzoNkz/JEXFYZ-App/releases/download/jexfyz-latest/JEXFYZ-corresponding-source.zip. Workflow confirmed exactly one APK plus one source ZIP, matching tag/source SHA, archive integrity, source marker, local/downloaded SHA equality and downloaded APK signature.
- **Release:** jexfyz-latest, Release ID 403010611, target 121ef9e0f5ed6a0003837d32e4c8b1701f38631a. Android versionName "Telegram @horizontalzzz" remains intact; release metadata reports 1.0.0+3.
- **Warnings:** Android test task NO-SOURCE; Flutter/Kotlin warning (Kotlin 2.2.20 soon below compatibility recommendation 2.3.20); Gradle deprecations before Gradle 10; native ELF DWARF debug info remains present despite Dart obfuscation; jarsigner PKIX trust-chain/META-INF warnings (expected pinned certificate matched; apksigner V1/V2/V3 passed). Optional cache writes were denied during cleanup but job succeeded. Native ELF debug-symbol stripping and toolchain modernization are follow-up App hardening work, not reasons to misstate this build.
- **Not covered:** physical install/OEM QA, responsive layout at 350-dp/420-dp, real BLE/device telemetry and Statistics soak, thermal/electrical behavior, Firmware/BIN/Firebase/OTA/flash.

## Superseded failure repairs included in Build #143

- #139 analyzer failure repaired by 93b1ba7b859089eeccd30719ddfb8b8ab2dabaf6 and 2656b6eb9071cf878de2373cfab03d1872e089f8.
- #140 stale test identifier repaired by 2a0b1b94f7ebce1607ba26067441accb31a105c7.
- #141 Indonesian localized assertion repaired by bafff332f406fdb75e4534d3d9c426d13e83a31b.
- #142 elapsed label changed to stable-key lookup by f210e6b9036723150f1596d3d54ed270f401ca63.
- Build #143 passed analyzer and Flutter suite with all these repairs included.

---

## Authorization and trigger

- Start end-to-end App Build/QC/release only with @Thinking Eksekusi Build App!.
- Read the full .github/workflows/jexfyz-app-build-trigger.yml and current main before invoking anything.
- Workflow is issue-triggered only. Required title: JE X FYZ — EKSEKUSI BUILD APP TRIGGER. Required body token: JEXFYZ_EKSEKUSI_BUILD_TRIGGER_V1.
- Do not add push/PR release triggers or weaken workflow gates to make a build easier.
- Preserve Android Gradle versionName "Telegram @horizontalzzz".
- Produce the single ordinary obfuscated production-signed APK and its corresponding source ZIP; do not produce a Play Store app bundle.

## Required release gates

1. Confirm live main, intended source SHA, current workflow and trigger input.
2. Follow the workflow's architecture/security/license/dependency, Dart analyzer and Flutter test gates.
3. Verify APK compilation, obfuscation, V1/V2/V3 signing and the configured production certificate.
4. Verify the corresponding-source ZIP and required source markers/path/license checks.
5. Confirm Release publication and the live tag target.
6. Download the published APK and ZIP, then verify exact count, name, size, digest and identity against the build output.
7. Record all evidence, warnings, skips and unverified physical behavior in APP_BUILD_REPORT.md.

## Evidence-based repair and retry

- Inspect actual failing step/job logs. Repair an App-scope root cause instead of lowering test expectations or bypassing a gate.
- Commit justified repairs to main, then trigger a new run and confirm its intended source SHA.
- Retry only after a concrete fix or a documented transient infrastructure cause. Never launch duplicate builds blindly.
- If permissions, runner allocation, signing secrets, external services or owner/device action blocks progress, record the exact blocker and stop as BLOCKED.
- A successful App build does not authorize Firmware compilation, BIN publication/replacement, Firebase mutation, OTA, flash or device actions. Those require separate explicit permission.
- Use Prompt 3 in CHAT_TRANSFER_PROMPTS.md for chat-limit LOAD + CONTINUE of the guarded Build App/QC workflow. Its copy-ready block already begins with Eksekusi Build App! (without the @Thinking prefix); paste it as one complete message without a duplicate command line. Keep the run ledger, not a recap chat, as the continuation source.
