---
name: freevideo-local-video
description: Evaluate and safely plan a first local MiniMax H3 video generation trial with FreeVideo by FlashML-org. Use when checking RTX/Apple-silicon hardware requirements, official Windows/macOS/Linux installation, SHA-256 verification, offline models, licensing, troubleshooting, or whether FreeVideo fits a small student or Kings Shop video workflow. Arabic and English guide; not tested by the author on local GPU hardware.
---

# FreeVideo Local Video — Beginner Guide / دليل المبتدئين لتوليد الفيديو محليًا

An original student guide by Ali Zahran, inspired by a short social-media reel and rewritten from the official FreeVideo repository and release information. This is not an official FlashML or MiniMax document.

**Honest status:** Ali currently has no PC/laptop or suitable GPU, so he has **not installed or tested FreeVideo himself**. Treat this as a checked learning and decision guide, not first-hand performance evidence.

دليل طلابي أصلي كتبه علي زهران، مستوحى من فيديو قصير على السوشيال ميديا ومُعاد صياغته من مستودع FreeVideo الرسمي ومعلومات الإصدار. هذا ليس مستندًا رسميًا من FlashML أو MiniMax.

**الحالة بصراحة:** علي ليس لديه حاليًا كمبيوتر أو لابتوب أو كارت شاشة مناسب، لذلك **لم يثبّت FreeVideo ولم يجرّبه بنفسه**. اعتبر هذا دليلًا مدققًا للتعلم واتخاذ القرار، لا دليلًا على أداء جرّبه بنفسه.

## What FreeVideo is / ما هو FreeVideo؟

**English:** FreeVideo is an open-source local inference engine and desktop application for MiniMax H3 video generation. Its launcher prepares the environment and opens the interface in a browser. The official README calls it a **standalone application**: no other software needs to be installed first.

Important correction to many short videos: FreeVideo is **not simply a ComfyUI workflow or node pack that you import into an existing ComfyUI installation**. Do not begin by installing ComfyUI separately or downloading random workflow JSON files. Follow the official FreeVideo launcher/installer for your operating system. Internal implementation details do not change that user-facing installation route.

The app includes Create, Images, Canvas, Edit, and Autopilot views. Create supports text prompts and optional first/last frames plus image, video, and audio references. Quality levels trade speed for quality. Autopilot needs a separately connected AI assistant such as Claude Code or Codex; that assistant may have its own account, cost, and permissions.

**العربية:** ‏FreeVideo محرك استدلال محلي مفتوح المصدر وتطبيق سطح مكتب لتوليد الفيديو بنموذج MiniMax H3. يجهّز المشغّل البيئة ويفتح الواجهة في المتصفح. يصفه README الرسمي بأنه **تطبيق مستقل**، ولا تحتاج إلى تثبيت برنامج آخر قبله.

تصحيح مهم لكثير من الفيديوهات القصيرة: ‏FreeVideo **ليس مجرد سير عمل ComfyUI أو حزمة عقد تستوردها داخل تثبيت ComfyUI موجود**. لا تبدأ بتثبيت ComfyUI منفصلًا أو تنزيل ملفات workflow عشوائية. اتبع مشغّل/مثبّت FreeVideo الرسمي لنظامك. التفاصيل الداخلية لا تغيّر طريقة التثبيت للمستخدم.

يضم التطبيق واجهات Create وImages وCanvas وEdit وAutopilot. تدعم Create النصوص وإطارات بداية/نهاية اختيارية ومراجع صورة وفيديو وصوت. مستويات الجودة توازن بين السرعة والجودة. يحتاج Autopilot إلى مساعد ذكاء اصطناعي موصول منفصلًا مثل Claude Code أو Codex، وقد يكون له حساب وتكلفة وصلاحيات خاصة.

## Hardware and operating systems / العتاد وأنظمة التشغيل

### Supported or documented / المدعوم أو الموثق

- **NVIDIA:** compute capability **8.0 or higher**, such as RTX 30 series or newer; professional cards are included in the official description.
- **Minimum documented NVIDIA memory:** as little as **8 GB VRAM** and **16 GB system RAM**. This is a minimum claim, not a promise that every resolution, duration, reference, LoRA, or quality level will be fast or fit.
- **Windows:** Windows 10/11 with an NVIDIA GPU, using `FreeVideo.exe` from the official release.
- **Linux:** x86_64 with an NVIDIA GPU and driver **580 or newer**. Desktop AppImage targets distributions from 2022 or newer, such as Ubuntu 22.04, Debian 12, Fedora 36, or RHEL 9 and later.
- **macOS preview:** Apple silicon, macOS 14 or later, and Xcode Command Line Tools. Mac support is experimental/preview and still being optimized. The official Mac guide reports testing on an M5 with 24 GB unified memory; do not treat that as proof for every Apple-silicon model or memory size.
- **Disk:** model and environment packages are large downloads. The checked README does not give one universal disk-space number, so read the current installer plan and leave generous free space before starting.

### Unsupported or not established / غير مدعوم أو غير مثبت

- NVIDIA cards below compute capability 8.0, including typical RTX 20-series and GTX cards, are outside the documented requirement.
- AMD and Intel GPUs are not listed as supported in the checked official README.
- Intel Macs are not the documented Mac route; the Mac download is Apple-silicon arm64 preview.
- Less than 8 GB VRAM or 16 GB RAM on NVIDIA is below the documented minimum.
- A phone/tablet, ordinary integrated graphics, or a cloud notebook is not a documented substitute.
- “8 GB VRAM” does not mean instant generation. Resolution, duration, quality, references, LoRAs, RAM, storage speed, thermals, and driver version matter.

### العربية باختصار

- يحتاج NVIDIA بقدرة حسابية **8.0 أو أعلى**، مثل RTX 30 أو أحدث.
- الحد الموثق يبدأ من **8GB VRAM** و**16GB RAM**، لكنه ليس وعدًا بأن كل دقة ومدة وجودة ستعمل بسرعة.
- Windows 10/11 أو Linux x86_64 بتعريف NVIDIA رقم 580 أو أحدث.
- Mac بمعالج Apple silicon وmacOS 14 أو أحدث ما زال **معاينة تجريبية**.
- كروت RTX 20 وGTX وAMD وIntel وIntel Mac والهواتف ليست ضمن الطريق الموثق الذي تم فحصه.
- اترك مساحة قرص كبيرة؛ لا يوجد رقم واحد ثابت في README الذي تم فحصه لكل الحزم والنماذج الاختيارية.

## Safe download and SHA-256 / التنزيل الآمن والتحقق SHA-256

**English:**

1. Download only from the official repository releases: https://github.com/FlashML-org/FreeVideo/releases
2. Choose the asset for your system: `FreeVideo.exe`, `FreeVideo-Mac-arm64.dmg`, or `FreeVideo-Linux-x86_64.AppImage`.
3. On the same release page, copy the published SHA-256 for that exact file and version.
4. Compute the local hash before running it:
   - Windows PowerShell: `Get-FileHash .\FreeVideo.exe -Algorithm SHA256`
   - Windows CMD: `certutil -hashfile FreeVideo.exe SHA256`
   - macOS: `shasum -a 256 ~/Downloads/FreeVideo-Mac-arm64.dmg`
   - Linux: `sha256sum FreeVideo-Linux-x86_64.AppImage`
5. Compare character by character. If it differs, **do not run it**. Delete that copy and download again from the official release; investigate if the mismatch repeats.
6. Never use a hash copied from a reel, comment, mirror, or old release for a newer file.

At the time this guide was checked, the latest release shown was **v0.7.5 (2026-12-21)**. Always use the current release page rather than freezing those hashes into a permanent guide.

The Windows executable is described as code-signed. If security software blocks or quarantines it, first verify the official SHA-256. Only after a match should you restore files or add the FreeVideo folder to exclusions, following the official README.

The Mac preview is not yet notarized by Apple, so Gatekeeper may block the first launch. Verify the DMG hash first, then use **System Settings → Privacy & Security → Open Anyway** only for FreeVideo. Do not disable Gatekeeper globally. If macOS says the file is damaged or contains malware, do not open it and report it through the project's support route.

**العربية:**

1. نزّل فقط من إصدارات المستودع الرسمي: https://github.com/FlashML-org/FreeVideo/releases
2. اختر ملف نظامك بالضبط.
3. انسخ SHA-256 المنشور في صفحة الإصدار نفسها وللملف نفسه.
4. احسب البصمة محليًا بالأوامر الموجودة في القسم الإنجليزي قبل التشغيل.
5. قارن حرفًا بحرف. إذا اختلفت، **لا تشغّل الملف**؛ احذف النسخة ونزّل من الإصدار الرسمي مجددًا.
6. لا تستخدم بصمة من فيديو أو تعليق أو موقع مرآة أو إصدار قديم لملف أحدث.

عند فحص هذا الدليل كان أحدث إصدار ظاهر هو **v0.7.5 بتاريخ 2026-12-21**، لكن راجع صفحة الإصدارات الحالية دائمًا.

نسخة Mac ليست موثقة من Apple بعد، لذلك قد يمنعها Gatekeeper أول مرة. تحقق من البصمة أولًا، ثم اسمح لـFreeVideo فقط من إعدادات الخصوصية والأمان. لا تعطّل Gatekeeper بالكامل. إذا قال macOS إن الملف تالف أو يحتوي برمجيات خبيثة، لا تفتحه.

## Installation routes / طرق التثبيت

### Windows

1. Verify `FreeVideo.exe` SHA-256.
2. Run it, choose the install location, choose **Automatic install**, and click **Install** / **Install & launch** as shown by the current version.
3. Let the launcher prepare the environment; FreeVideo opens in the browser.
4. On first video generation, accept the model download when offered and watch progress. Alternatively use the launcher **Models** page.
5. For reuse, choose **Use existing models** instead of downloading models again.

### macOS Apple-silicon preview

1. Verify the DMG SHA-256.
2. Open the DMG and drag **FreeVideo.app** into **Applications**.
3. Approve only FreeVideo on first open if Gatekeeper blocks it.
4. Choose an install location, or reuse existing models, and let the environment prepare.
5. Expect preview limitations and potentially long generation times, especially on older Apple-silicon chips or limited unified memory.

### Linux desktop

1. Verify the AppImage SHA-256.
2. Make it executable: `chmod +x FreeVideo-Linux-x86_64.AppImage`
3. Open it, choose the installation folder or reuse models, and continue in the browser.
4. If FUSE is missing, the official Linux guide suggests `--appimage-extract-and-run` or installing `fuse3`.

### Linux terminal/server

The official terminal route is:

```bash
git clone https://github.com/FlashML-org/FreeVideo.git
cd FreeVideo
./setup.sh
```

Setup checks GPU, memory, and disk, shows a plan, and installs runtime/models after confirmation. Afterwards, `freevideo` opens it again.

Security warning: do not expose the local web interface to the internet casually. Prefer the documented SSH-tunnel route for a server. A LAN access link/token is a credential: anyone with it may be able to use the service. The documented LAN connection is not encrypted unless TLS options are configured. Never publish the token, QR code, screenshots containing it, or port-forward it without understanding the risk.

### العربية باختصار

- **Windows:** تحقق من البصمة، شغّل المثبّت الرسمي، اختر مكان التثبيت والتثبيت التلقائي، ثم نزّل النموذج عند أول توليد أو من صفحة Models.
- **Mac:** تحقق من بصمة DMG، انقل التطبيق إلى Applications، واسمح له فقط عند أول فتح، وتوقّع قيود المعاينة.
- **Linux:** اجعل AppImage قابلًا للتنفيذ وافتحه، أو استخدم طريق الطرفية الرسمي.
- **الخادم:** فضّل نفق SSH. رابط/رمز الوصول عبر الشبكة المحلية سرّ؛ لا تنشره ولا تعرّض الخدمة للإنترنت دون فهم المخاطر وTLS.

## Models and offline use / النماذج والاستخدام دون اتصال

**English:** “Local” does not mean the first installation needs no internet. The launcher/environment and model weights normally have to be downloaded first. After the required components and models are installed, generation can run locally/offline, subject to the features and optional models you use.

The official Windows offline route uses model packages plus an environment package. A fully offline installation needs four model packages:

1. Video model
2. Text encoder
3. Video and audio decoder
4. Sampling caches

The environment package alone can install/open FreeVideo, after which the video model can be downloaded or imported from **Models**. The audio-reference cache is optional and only needed when a reference includes audio. Drag ZIP packages into the offline installer without extracting them, as the current official instructions state.

Optional image, music, subtitle, dubbing, upscaling, frame-interpolation, LoRA, and assistant features may download additional models and carry separate licenses. Download only what you need, from official/project-linked sources, and record versions and hashes when available.

Community LoRAs are third-party files. Treat them like untrusted downloads: check source, license, intended base model, file type, and hash if provided. Prefer safetensors-style model files over formats known to execute arbitrary code, and never run scripts bundled with a LoRA just because a post says to.

**العربية:** «محلي» لا يعني أن أول تثبيت لا يحتاج إنترنت. غالبًا يجب تنزيل البيئة وأوزان النموذج أولًا. بعد تثبيت المكونات والنماذج المطلوبة يمكن أن يعمل التوليد محليًا/دون اتصال بحسب الميزات والنماذج الاختيارية.

التثبيت الكامل دون اتصال يحتاج أربع حزم نماذج: نموذج الفيديو، ومشفّر النص، وفك ترميز الفيديو والصوت، وذواكر أخذ العينات، إضافة إلى حزمة البيئة. حزمة البيئة وحدها قد تثبّت وتفتح التطبيق، ثم يمكن تنزيل النموذج أو استيراده لاحقًا.

النماذج الاختيارية وLoRA المجتمعية ملفات طرف ثالث وقد تحمل رخصًا مختلفة. نزّل فقط ما تحتاجه من مصادر رسمية أو مرتبطة بالمشروع، وافحص المصدر والرخصة والنوع والبصمة إن وُجدت. لا تشغّل سكربتات مرفقة مع LoRA لمجرد أن منشورًا طلب ذلك.

## A safe first workflow / أول سير عمل آمن

**English:**

1. Confirm hardware, OS, driver, RAM/VRAM or unified memory, and free disk space.
2. Download the current official release and verify SHA-256.
3. Install in a folder you can find and remove later. Do not use a folder containing irreplaceable files.
4. Download only the required video model first. Skip optional models, LoRAs, Autopilot, and LAN/server exposure for the first test.
5. Start with a short, low-resolution, Light/Fast test using an original prompt and no private/customer media.
6. Record FreeVideo version, GPU, VRAM/RAM, resolution, duration, quality level, generation time, peak memory if shown, and any error.
7. Inspect the output for visual artifacts, incorrect text/logos, audio problems, and rights issues before publishing.
8. Increase only one variable at a time: duration, resolution, quality, references, or LoRA.
9. Keep the prompt, settings, seed if available, source assets, and license notes with the output so the result is reproducible and auditable.
10. Update only after reading release notes and backing up settings/projects. Re-verify hashes for new installers.

Example harmless test prompt:

> A small paper boat moves slowly across a calm blue desk, soft window light, gentle camera push-in, no text, no logos, no people.

**العربية:**

1. تأكد من العتاد والنظام والتعريف والذاكرة ومساحة القرص.
2. نزّل الإصدار الرسمي الحالي وتحقق من SHA-256.
3. ثبّت في مجلد واضح يمكن حذفه لاحقًا، لا وسط ملفات لا يمكن تعويضها.
4. نزّل نموذج الفيديو المطلوب فقط أولًا، وتخطَّ النماذج الاختيارية وLoRA وAutopilot والتعريض للشبكة.
5. ابدأ بفيديو قصير منخفض الدقة ومستوى Light/Fast وبمطالبة أصلية دون وسائط خاصة أو بيانات عملاء.
6. سجّل الإصدار وكارت الشاشة والذاكرة والدقة والمدة والجودة ووقت التوليد والأخطاء.
7. افحص الناتج بصريًا وصوتيًا ومن ناحية الحقوق قبل النشر.
8. غيّر متغيرًا واحدًا كل مرة.
9. احفظ المطالبة والإعدادات والأصول المصدر وملاحظات الرخصة مع الناتج.
10. حدّث بعد قراءة ملاحظات الإصدار والنسخ الاحتياطي وإعادة التحقق من البصمة.

## Licensing: code is not the whole story / الترخيص: الكود ليس القصة كاملة

**English:**

- FreeVideo **code** is released under **Apache License 2.0**.
- MiniMax H3 / VDN-H3 **model weights** are under the **MiniMax H3 Community License**, which the README says includes territorial and acceptable-use restrictions.
- Optional image and other models can carry their own licenses, listed in `THIRD_PARTY_NOTICES.md`.
- Open-source code does **not** automatically grant unrestricted commercial rights to every model, output, LoRA, reference asset, logo, voice, face, or piece of music.
- Before commercial use, read the current model license yourself, confirm Egypt/territory eligibility, acceptable use, attribution/notice duties, output rights, and any revenue or organizational limits. If the answer is unclear, do not use it commercially until you obtain reliable clarification.
- Do not redistribute model weights or bundled components without checking their notices and licenses.

**العربية:**

- كود FreeVideo برخصة **Apache 2.0**.
- أوزان MiniMax H3 / VDN-H3 برخصة **MiniMax H3 Community License**، ويذكر README أنها تتضمن قيودًا إقليمية وقيود استخدام مقبول.
- النماذج الاختيارية قد تحمل رخصًا مستقلة مذكورة في `THIRD_PARTY_NOTICES.md`.
- كون الكود مفتوح المصدر لا يعني تلقائيًا حقوقًا تجارية غير محدودة في كل نموذج أو ناتج أو LoRA أو صورة مرجعية أو شعار أو صوت أو وجه أو موسيقى.
- قبل الاستخدام التجاري اقرأ رخصة النموذج الحالية بنفسك وتأكد من أهلية مصر/الإقليم والاستخدام المقبول والنسب وحقوق الناتج وأي حدود إيرادات أو مؤسسات. إذا لم تكن الإجابة واضحة، لا تستخدمه تجاريًا حتى تحصل على توضيح موثوق.

## Kings Shop use / الاستخدام في Kings Shop

**English:** FreeVideo could be useful for Kings Shop only if suitable hardware becomes available for free or already owned, and only after model-license and output-rights checks. Ali does not currently have that hardware, so this is a future option, not a current production route.

If hardware becomes available:

- Use original or properly licensed product assets; do not invent logos, prices, warranties, or product claims.
- Generate short hooks/previews first, then inspect every frame and caption.
- Keep Arabic EGP and English USD versions separate and accurate if used for shop ads.
- Do not upload customer data, credentials, supplier information, or private media into prompts, references, Autopilot, or community services.
- Compare time, electricity, failure rate, and quality against the current free workflow. “Free software” can still cost hours and electricity.
- Do not buy hardware or pay for cloud GPU time solely because a reel made local generation look effortless.

**العربية:** قد يفيد FreeVideo متجر Kings Shop فقط إذا توفر عتاد مناسب مجانًا أو كان مملوكًا بالفعل، وبعد فحص رخصة النموذج وحقوق الناتج. علي لا يملك هذا العتاد حاليًا، لذلك هو خيار مستقبلي لا طريق إنتاج حالي.

إذا توفر العتاد: استخدم أصولًا أصلية أو مرخصة، ولا تخترع شعارات أو أسعارًا أو ضمانات أو ادعاءات منتج. افحص كل إطار ونص، وافصل النسخة العربية بالجنيه عن الإنجليزية بالدولار عند الإعلان، ولا ترفع بيانات عملاء أو أسرارًا أو معلومات موردين. قارن الوقت والكهرباء ونسبة الفشل والجودة بسير العمل المجاني الحالي؛ البرنامج المجاني قد يكلّف ساعات وكهرباء.

## Troubleshooting / حل المشكلات

- **Installer blocked:** verify SHA-256 and official source first. On Windows, restore/exclude only after a hash match. On Mac, approve only FreeVideo after a hash match; never disable all security.
- **GPU not detected / unsupported:** confirm NVIDIA model, compute capability 8.0+, driver version, and that the display cable/app is using the discrete GPU where relevant. Linux documented driver is 580+.
- **Out of memory:** close GPU-heavy apps, restart FreeVideo, reduce duration/resolution/quality/references, remove LoRAs, and test Light/Fast. Minimum hardware may still fail on ambitious settings.
- **Very slow:** check thermal throttling, laptop power mode, background tasks, storage space/speed, quality level, and whether RAM/disk streaming is occurring. Mac preview can be much slower, especially before M5.
- **Model download stalls:** check disk space and network, use the launcher Models page, reuse existing models, or use the official offline packages. Do not download model files from random mirrors.
- **AppImage does not start:** check distribution age and FUSE; official options include `--appimage-extract-and-run` or installing `fuse3`.
- **Port/address in use on Linux:** check status/logs and choose another documented port rather than killing unknown processes.
- **Server/LAN link leaked:** stop the server, rotate/regenerate the token using the current official command, and do not reuse the leaked link.
- **Bad text/logo/product details:** regenerate with simpler composition, add accurate text/logo later in an editor, and never publish a misleading product claim.
- **Before asking for help:** collect FreeVideo version, OS, GPU, VRAM/RAM or unified memory, driver, exact error, settings, and log excerpt with secrets/tokens/private paths removed. Use GitHub Issues or the project's listed support channels.

### العربية باختصار

- إذا حُظر المثبّت: تحقق من المصدر والبصمة أولًا، ولا تعطّل الأمان بالكامل.
- إذا لم يُكتشف كارت الشاشة: راجع الموديل والقدرة الحسابية والتعريف.
- إذا نفدت الذاكرة أو كان التوليد بطيئًا: قلّل المدة والدقة والجودة والمراجع وLoRA، وأغلق التطبيقات الثقيلة، وافحص الحرارة والطاقة والقرص.
- إذا توقف تنزيل النموذج: راجع المساحة والشبكة وصفحة Models أو الحزم الرسمية دون اتصال.
- إذا تسرّب رابط الخادم: أوقف الخدمة وغيّر الرمز ولا تعيد استخدام الرابط.
- قبل طلب المساعدة اجمع الإصدار والنظام والعتاد والتعريف والخطأ والإعدادات، واحذف الأسرار والرموز والمسارات الخاصة من السجلات.

## Decision checklist / قائمة القرار

- [ ] Do I already own documented hardware? / هل أملك عتادًا موثق الدعم بالفعل؟
- [ ] Is the download from the official release and SHA-256 verified? / هل التنزيل رسمي وتم التحقق من بصمته؟
- [ ] Do I have enough RAM/VRAM or unified memory and disk space? / هل الذاكرة ومساحة القرص كافيتان؟
- [ ] Have I read the model and optional-component licenses for my territory and use? / هل قرأت رخص النموذج والمكونات الاختيارية لإقليمي واستخدامي؟
- [ ] Can I start without LoRAs, Autopilot, private media, or network exposure? / هل أستطيع البدء دون LoRA أو Autopilot أو وسائط خاصة أو تعريض للشبكة؟
- [ ] Is the expected time/electricity better than my current free workflow? / هل الوقت والكهرباء المتوقعان أفضل من سير عملي المجاني الحالي؟
- [ ] Will I record settings and inspect output before publishing? / هل سأسجل الإعدادات وأفحص الناتج قبل النشر؟

If the hardware answer is no, stop there. Learning the workflow is useful; buying hardware from a reel is not required.

إذا كانت إجابة العتاد «لا»، توقف هنا. تعلّم سير العمل مفيد، وشراء عتاد بسبب فيديو قصير ليس مطلوبًا.

## Attribution and sources / النسب والمصادر

- FreeVideo is created by **FlashML-org**. Official repository: https://github.com/FlashML-org/FreeVideo
- Official releases: https://github.com/FlashML-org/FreeVideo/releases
- Latest release checked for this guide: **v0.7.5**, 2026-12-21: https://github.com/FlashML-org/FreeVideo/releases/tag/v0.7.5
- Official Mac guide: https://github.com/FlashML-org/FreeVideo/blob/main/docs/Mac.md
- Official Linux guide: https://github.com/FlashML-org/FreeVideo/blob/main/docs/Linux.md
- License and notices: https://github.com/FlashML-org/FreeVideo/blob/main/LICENSE and https://github.com/FlashML-org/FreeVideo/blob/main/THIRD_PARTY_NOTICES.md
- Inspiration for writing this beginner summary: a Facebook reel shared with the author: https://www.facebook.com/share/r/193U2j7As3/ — this guide is an original Arabic/English explanation, not a transcript or copy of the reel.
- Facts checked against the official repository and release information on 2026-12-21. Requirements, installers, models, hashes, and licenses can change; verify them again before downloading or commercial use.

## About the author / عن المؤلف

Written by Ali Zahran, a third-year Special Chemistry student at Capital University (Egypt), batch coordinator, beginner programmer, and English learner building small honest tools with AI assistance. He has not tested FreeVideo on local GPU hardware. This is a student learning guide, not professional video, licensing, or security advice.

كتبها علي زهران، طالب في السنة الثالثة بقسم الكيمياء الخاصة في جامعة العاصمة (مصر)، ومندوب دفعة، ومبرمج مبتدئ، ومتعلم للغة الإنجليزية يبني أدوات صغيرة وصادقة بمساعدة الذكاء الاصطناعي. لم يجرّب FreeVideo على عتاد GPU محلي. هذا دليل تعليمي طلابي، وليس نصيحة مهنية في الفيديو أو الترخيص أو الأمان.
