# Plybird

Plybird is a multi-agent IDE. Run coding agents side by side in separate Git worktrees, review their changes and pick up the same thread on a paired device. In Model Studio, you can fine-tune a model on your own hardware and give it to a bot. [Watch the 36-second local AI demo](https://youtu.be/bwy1Z_q0XtQ).

The beta waitlist covers **Mac, Windows, Linux, iPhone, iPad and Android**. [Check access for your platform](#platforms-and-beta-access).

**[Join the beta waitlist](https://www.activa.studio/plybird#beta)** · [Report a bug](https://github.com/brianmcguire/plybird-community/issues/new?template=bug.yml) · [Request a feature](https://github.com/brianmcguire/plybird-community/issues/new?template=feature.yml) · [Browse feedback](https://github.com/brianmcguire/plybird-community/issues)

## Plybird in Action · 1:17

[![Watch Plybird in Action on YouTube. The same coding thread appears on desktop and phone.](media/plybird-in-action.jpg)](https://youtu.be/VxyygnvvhJA)

**[Watch on YouTube](https://youtu.be/VxyygnvvhJA)** · [Watch with chapters and a transcript](https://www.activa.studio/plybird#demo)

Claude Code finds a bug and OpenAI Codex picks up the fix in the same thread. Kestrel, Plybird’s project manager bot, combines test ideas from OpenClaw and Hermes. Then see how a model fine-tuned on NVIDIA DGX Spark helps Heron, a release review bot, spot a missing rollback plan.

Jump to [browser annotations at 0:22](https://youtu.be/VxyygnvvhJA?t=22) · [Daily Brief at 0:29](https://youtu.be/VxyygnvvhJA?t=29) · [model training at 0:40](https://youtu.be/VxyygnvvhJA?t=40) · [before and after fine-tuning at 0:51](https://youtu.be/VxyygnvvhJA?t=51)

## Platforms and beta access

[Join the waitlist](https://www.activa.studio/plybird#beta) and choose your platform. Access is by invitation only. We’ll email you if you’re selected. You don’t need a GitHub account.

| Platform | How to get the beta |
| --- | --- |
| **Mac** (macOS) | The first five Mac testers receive a private download link. Requires macOS 26 or later on Apple silicon or Intel. |
| **Windows** | Waitlist only for now. Invitations will start when the installer is ready. |
| **Linux** | Invited testers receive a `.deb` package and its checksum for Ubuntu 24.04 on x86-64. |
| **iPhone** (iOS) | Open your TestFlight invitation on your iPhone. |
| **iPad** (iPadOS) | Open your TestFlight invitation on your iPad. |
| **Android** | Android 10 or later. The Plybird Direct APK requires a separate invitation. Google Play internal testing requires an approved Google account. |

Features vary by platform. [See current availability and installation details](https://www.activa.studio/plybird-downloads).

## Plybird overview

[![Watch the Plybird overview on YouTube. Build. Train. Release.](media/cover.jpg)](https://youtu.be/t1J1LMxvCZg)

**[Watch the full overview on YouTube](https://youtu.be/t1J1LMxvCZg)** · 2:30 · [Watch with the visual transcript](https://www.activa.studio/plybird#film)

Jump to [setting up AI bots at 0:29](https://www.youtube.com/watch?v=t1J1LMxvCZg&t=29s) · [parallel agents and the terminal at 0:55](https://www.youtube.com/watch?v=t1J1LMxvCZg&t=55s) · [Team Activity at 1:12](https://www.youtube.com/watch?v=t1J1LMxvCZg&t=72s) · [Model Studio at 1:39](https://www.youtube.com/watch?v=t1J1LMxvCZg&t=99s)

## Full tutorial

**[Build an app and fine-tune a local model](https://youtu.be/iuicGQICSxg)** · 6:09 · [Follow the steps and read the transcript](https://www.activa.studio/plybird#flightcheck)

Three AI bots plan an offline release checklist. Finch proposes a solution, Heron challenges it and Kestrel coordinates the review. Watch Codex build the app, then see how to assign a locally fine-tuned model to Heron and test its answers. The demo ends with a fix for a stale approval across two browser tabs.

## One fix across several threads

A hiker saves a map in Ridgeway, a sample trail app. The moment the phone loses signal, the map goes blank. Claude Code spots a network check that runs too early. Codex changes the app to open the saved map first. You can watch the tests run in the terminal alongside both conversations.

[![Codex works on the offline fix, Claude Code tests an interrupted download and Bash shows eight passing checks](media/mac-terminal.png)](media/mac-terminal.png)

[See the handoff](media/mac-threads.png) · [Open the four-thread view](media/mac-four-threads.png) · [Check overlapping edits in Merge Radar](media/mac-radar.png)

## See what still needs your attention

Kestrel, Plybird’s AI project manager, asks two specialists to review the fix. Heron spots a gap in the tests. Nobody has reopened the app in airplane mode. Finch suggests asking Iris to try it on her phone.

[![Team Activity on Mac shows Kestrel bringing together findings from Heron and Finch](media/mac-activity.png)](media/mac-activity.png)

[Set up the project bots](media/mac-bots.png) · [Follow the thread on iPhone](media/iphone-threads.png)

On a paired phone, open **Needs you** to find pending reviews. The wider iPhone Duo layout shows Heron’s assignment and the steps behind the recommendation.

<p>
  <a href="media/duo-member.png"><img src="media/duo-member.png" width="73%" alt="Heron’s assignment, review steps and handoff to Kestrel on the wide iPhone Duo layout"></a>
  <a href="media/iphone-needs.png"><img src="media/iphone-needs.png" width="23.5%" alt="Needs you on iPhone lists the saved map fix and the airplane mode test"></a>
</p>

## Fine-tune a model in Model Studio

[![Watch the local fine-tuning demo. SmolLM2 goes from zero to six exact matches on eight test prompts.](media/plybird-local-ai.jpg)](https://youtu.be/bwy1Z_q0XtQ)

**[Local AI in action · 0:36](https://youtu.be/bwy1Z_q0XtQ)** · [Watch the YouTube Short](https://www.youtube.com/shorts/nIfqcNjMb2Q) · [Watch with chapters and a transcript](https://www.activa.studio/plybird#model-studio)

The tests pass, but nobody has reviewed the code. Watch Heron, Plybird’s release review bot, flag the missing review in a sample checklist. Change just that entry to **PASS** and Heron’s recommendation changes from **HOLD** to **READY**. You decide whether to ship.

For this demo, we fine-tuned **SmolLM2-135M-Instruct**, an open-weight model, on an NVIDIA DGX Spark using 4-bit QLoRA. On a separate set of eight free-form questions, exact matches went from **0/8 to 6/8**.

You can train a LoRA adapter on an Apple silicon Mac or a Linux host with a supported NVIDIA GPU. The adapter keeps the original model weights intact. The screenshots below show a separate Mac training run and how to monitor it from a paired iPhone.

<p>
  <a href="media/mac-training.png"><img src="media/mac-training.png" width="73%" alt="Model Studio on Mac shows a sample LoRA run with a training loss chart"></a>
  <a href="media/iphone-training.png"><img src="media/iphone-training.png" width="23%" alt="Remote controls for a sample training run on a paired Mac, viewed from iPhone"></a>
</p>

*Screenshots show fictional projects on Mac and in the iOS Simulator. Training screens illustrate separate sample runs. Select any image to see it full size.*

<details>
<summary><strong>Video downloads, captions and credits</strong></summary>

For offline viewing, download a video and the matching English captions.

| Video | MP4 | Captions |
| --- | --- | --- |
| Plybird in Action · 1:17 | [Download 1080p · 29 MB](https://www.activa.studio/assets/plybird/plybird-in-action.mp4?v=f069c3a5e6) | [English VTT](https://www.activa.studio/assets/plybird/plybird-in-action.en.vtt?v=756a2b899a) |
| Local AI in action · 0:36 | [Download square video · 17 MB](https://www.activa.studio/assets/plybird/model-studio.mp4?v=37af63651d) | [English VTT](https://www.activa.studio/assets/plybird/model-studio.en.vtt?v=c7d22898d8) |
| Full tutorial · 6:09 | [Download 4K · 85 MB](https://www.activa.studio/assets/plybird/flightcheck.mp4?v=f9190a703d) | [English VTT](https://www.activa.studio/assets/plybird/flightcheck-en.vtt?v=158e456384) |
| Plybird overview · 2:30 | [Download 1080p · 50 MB](https://www.activa.studio/assets/plybird/refresh/build75/overview-v26/Plybird-Overview.mp4?v=942ccdebf3) | [English VTT](https://www.activa.studio/assets/plybird/refresh/build75/overview-v26/plybird-en.vtt?v=15bfebc5b1) |
| Team Activity · 24 sec | [Download 7 MB](https://raw.githubusercontent.com/brianmcguire/plybird-community/main/media/Plybird-Team-Activity.mp4) | [English VTT](https://raw.githubusercontent.com/brianmcguire/plybird-community/main/media/Plybird-Team-Activity.vtt) |

The Team Activity clip follows a separate example. A calendar app’s Save button gets cut off at larger text sizes. [Compare two proposed fixes on Mac](media/mac-compare.png) and [see the missing screenshot request in Decision Center on iPhone](media/iphone-decision.png).

The quick demo features “Dash.” The tutorial and overview use original music created with OpenAI Sound. The overview includes a training diagram rendered with [Archify](media/Archify-credit.txt) and an icon from [Lobe Icons](media/LICENSE-LobeIcons.txt).

</details>

## Beta feedback

If something breaks, [tell us what you did and what happened](https://github.com/brianmcguire/plybird-community/issues/new?template=bug.yml). If you want Plybird to work differently, [describe what you’re trying to do](https://github.com/brianmcguire/plybird-community/issues/new?template=feature.yml).

**GitHub issues are public.** Please leave out private code, project names, logs, email addresses and access keys. For security or account questions, [contact us privately](SECURITY.md).

This is the public home for Plybird screenshots, videos and feedback. Activa Studio keeps the app’s source code private.
