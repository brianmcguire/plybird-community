# Plybird

**An Agent Development Environment (ADE) for coding with multiple agents and local models.**

Start a fix with Claude Code, hand the same thread to OpenAI Codex and review the changes from your phone. Give parallel tasks their own Git worktrees. In Model Studio, fine-tune an open-weight model on your hardware and assign it to a project bot.

**[Watch Plybird in Action · 1:17](https://www.activa.studio/plybird#demo)** · **[Watch local fine-tuning · 0:36](https://www.activa.studio/plybird#model-studio)** · **[Join the beta waitlist](https://www.activa.studio/plybird#beta)**

[Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) · [Discussions](https://github.com/brianmcguire/plybird-community/discussions) · [Report a bug](https://github.com/brianmcguire/plybird-community/issues/new?template=bug.yml) · [Request a feature](https://github.com/brianmcguire/plybird-community/issues/new?template=feature.yml)

> **Private beta** · The app source and installers are private. [Check access for Mac, Windows, Linux, iPhone, iPad and Android](#platforms-and-beta-access). Joining the waitlist requests an invitation.

## Try a release review without the app

Your tests passed. The rollback plan is ready. Nobody has approved the code yet. Would your agent catch that?

[Try the two-prompt challenge](examples/release-review/README.md#try-it-in-any-chat) in any chat. Change one line and see if the recommendation flips. The [offline checker](examples/release-review/README.md#compare-two-runs) lets you compare answers before and after tuning. All examples use fictional projects.

## Plybird in Action · 1:17

[![Watch Plybird in Action on YouTube. The same coding thread appears on desktop and phone.](media/plybird-in-action.jpg)](https://youtu.be/VxyygnvvhJA)

**[Watch on YouTube](https://youtu.be/VxyygnvvhJA)** · [Watch with chapters and a transcript](https://www.activa.studio/plybird#demo)

Claude Code finds a bug and OpenAI Codex picks up the fix in the same thread. Kestrel, Plybird’s project manager bot, combines test ideas from OpenClaw and Hermes. Then see how a model fine-tuned on NVIDIA DGX Spark helps Heron, a release review bot, spot a missing rollback plan.

Jump to [browser annotations at 0:22](https://youtu.be/VxyygnvvhJA?t=22) · [Daily Brief at 0:29](https://youtu.be/VxyygnvvhJA?t=29) · [model training at 0:40](https://youtu.be/VxyygnvvhJA?t=40) · [before and after fine-tuning at 0:51](https://youtu.be/VxyygnvvhJA?t=51)

## Shared project memory

[Build 104 preview](CHANGELOG.md) · [Screenshot guide](docs/project-memory-and-model-studio.md)

The tests passed. Can we ship? If your team requires a reviewer’s approval, save that rule once in **Project memory**. When you switch from Codex to a local model like Qwen, you can bring the rule into another thread in the same project.

<p>
  <a href="media/mac-memory.png"><img src="media/mac-memory.png" width="66%" alt="Project memory on Mac. A release rule is selected for Claude Code. A local-only note is unavailable."></a>
  <a href="media/iphone-remember.png"><img src="media/iphone-remember.png" width="30%" alt="Remember in project on iPhone. Edit a copy of the release rule and choose whether to restrict it to local models."></a>
</p>

Choose up to four notes, check which model will receive them and select **Attach to next message**. Only that request gets the notes. **Local models only** keeps a note out of cloud requests. Saving a note doesn’t train a model.

In a build 104 test, we passed a fictional project detail from Codex to Qwen on a DGX Spark, then tried the reverse. In both directions the receiving model recalled the detail only on the message with the note attached.

[Try it in two threads](docs/project-memory-and-model-studio.md#use-a-note-in-another-thread) · [iPhone Duo](media/duo-memory.png) · [iPad](media/ipad-memory.png) · [Project memory help](https://www.activa.studio/plybird-support#project-memory)

## Platforms and beta access

[Join the waitlist](https://www.activa.studio/plybird#beta) and choose your primary platform. You can also select any mobile devices you’d like to test. Access is by invitation only. We’ll email you if you’re selected. You don’t need a GitHub account.

| Platform | How to get the beta |
| --- | --- |
| **Mac** (macOS) | Use the private download link in your invitation. Requires macOS 26 or later on Apple silicon or Intel. |
| **Windows** | **Internal preview.** Choose Windows on the waitlist to request an invitation when external testing begins. |
| **Linux** | Invited testers receive a `.deb` package, checksum and install guide for Ubuntu Desktop 24.04 LTS on x86-64. |
| **iPhone** (iOS) | Open your invitation on your iPhone and install Plybird through TestFlight. |
| **iPad** (iPadOS) | Open your invitation on your iPad and install Plybird through TestFlight. |
| **Android** | On Android 10 or later, use the Google account approved for Google Play internal testing or request a separate invitation for the Plybird Direct APK. |

The Project memory and teaching previews show build 104 on Mac and paired Apple devices. Features vary by platform and build. [See current availability and installation details](https://www.activa.studio/plybird-downloads).

## Plybird overview

[![Watch the Plybird overview on YouTube. Build. Train. Release.](media/cover.jpg)](https://youtu.be/t1J1LMxvCZg)

**[Watch the full overview on YouTube](https://youtu.be/t1J1LMxvCZg)** · 2:30 · [Watch with the visual transcript](https://www.activa.studio/plybird#film)

Jump to [setting up AI bots at 0:29](https://www.youtube.com/watch?v=t1J1LMxvCZg&t=29s) · [parallel agents and the terminal at 0:55](https://www.youtube.com/watch?v=t1J1LMxvCZg&t=55s) · [Team Activity at 1:12](https://www.youtube.com/watch?v=t1J1LMxvCZg&t=72s) · [Model Studio at 1:39](https://www.youtube.com/watch?v=t1J1LMxvCZg&t=99s)

## Full tutorial

**[Build an app and fine-tune a local model](https://youtu.be/iuicGQICSxg)** · 6:09 · [Follow the steps and read the transcript](https://www.activa.studio/plybird#flightcheck)

Three AI bots plan an offline release checklist. Finch proposes a solution, Heron challenges it and Kestrel coordinates the review. Watch Codex build the app, then see how to assign a locally fine-tuned model to Heron and test its answers. The demo ends with a fix for a stale approval across two browser tabs.

## One fix across several threads

In a sample trail app, saved maps go blank offline. Claude Code finds a network check that runs too early. Codex changes the app to load the saved map first. OpenClaw and Hermes suggest tests, and Kestrel, Plybird’s project manager bot, pulls the ideas together.

[![Claude Code hands the thread to Codex. OpenClaw, Hermes and Kestrel propose offline tests.](media/mac-threads.png)](media/mac-threads.png)

[Follow the handoff on iPhone](media/iphone-threads.png) · [See the workspace beside the thread on iPhone Duo](media/duo-threads.png) · [Browse projects and threads](docs/project-memory-and-model-studio.md#find-a-thread)

[Run tests in the terminal](media/mac-terminal.png) · [Open four threads](media/mac-four-threads.png) · [Check overlapping edits in Merge Radar](media/mac-radar.png)

## See what still needs your attention

Kestrel’s **Daily Brief** shows open work, blockers and pull requests that need attention. In the FlightCheck App example, checks failed and PR #42 has a merge conflict. Choose **PR #42** to inspect the pull request or **Open task** to review the release checklist. Opening the task leaves the decision with you.

[![Kestrel’s morning brief with a failed check, a merge conflict and links to the task, pull request and board](media/mac-daily-brief.png)](media/mac-daily-brief.png)

[Set up project bots](media/mac-bots.png) · [See Team Activity](media/mac-activity.png) · [Inspect a bot’s assignment](media/duo-member.png) · [Open Needs you on iPhone](media/iphone-needs.png)

## Fine-tune a model in Model Studio

[![Watch the local fine-tuning demo. SmolLM2 goes from zero to six exact matches on eight test prompts.](media/plybird-local-ai.jpg)](https://youtu.be/bwy1Z_q0XtQ)

**[Local AI in action · 0:36](https://youtu.be/bwy1Z_q0XtQ)** · [Watch the YouTube Short](https://www.youtube.com/shorts/nIfqcNjMb2Q) · [Watch with chapters and a transcript](https://www.activa.studio/plybird#model-studio)

The tests pass, but nobody has reviewed the code. Watch Heron, Plybird’s release review bot, flag the missing review in a sample checklist. Change just that entry to **PASS** and Heron’s recommendation changes from **HOLD** to **READY**. You decide whether to ship.

For this demo, we fine-tuned **SmolLM2-135M-Instruct**, an open-weight model, on an NVIDIA DGX Spark using 4-bit QLoRA. On a separate set of eight free-form questions, exact matches went from **0/8 to 6/8**.

### Teach from a correction

[Practice with four sample questions and separate tests](examples/release-review/README.md#practice-in-model-studio) or [follow the screenshot guide](docs/project-memory-and-model-studio.md#build-a-teaching-draft).

If a model keeps saying “Ship it” when a review is missing, choose **Teach** beside the reply. Correct a copy of the answer, review it and save it to a **Teaching draft**. The original conversation stays intact.

<p>
  <a href="media/mac-teach.png"><img src="media/mac-teach.png" width="63%" alt="Model Studio teaching draft on Mac with one corrected release answer, an Add test button and Plan with Kestrel."></a>
  <a href="media/duo-plan.png"><img src="media/duo-plan.png" width="33%" alt="On iPhone Duo, Kestrel suggests practicing exceptions and keeping separate tests for the release decision."></a>
</p>

**Plan with Kestrel** walks you through six questions on your device. Add at least four examples and one separate test to unlock **Review dataset**. You decide when to save the dataset and start training.

[Explore Model Studio](media/mac-studio.png) · [Find a model on Hugging Face](media/duo-discover.png) · [Go from a correction to a tested model](docs/project-memory-and-model-studio.md#build-a-teaching-draft)

### Compare results before assigning a bot

Train a LoRA adapter on an Apple silicon Mac or a Linux computer with a supported NVIDIA GPU. The adapter keeps the original model weights intact. Compare both models on questions you held back, then use **Deployments → Bots** to assign the version you prefer.

These screenshots show a separate Mac training run and the controls on a paired iPhone.

<p>
  <a href="media/mac-training.png"><img src="media/mac-training.png" width="73%" alt="Model Studio on Mac shows a sample LoRA run with a training loss chart"></a>
  <a href="media/iphone-training.png"><img src="media/iphone-training.png" width="23%" alt="Remote controls for a sample training run on a paired Mac, viewed from iPhone"></a>
</p>

*Screenshots use fictional projects from several beta builds. Select a screenshot to see it full size. [Browse the screenshot guide](docs/project-memory-and-model-studio.md).*

<details>
<summary><strong>Video downloads, captions and credits</strong></summary>

For offline viewing, download a video and the matching English captions.

| Video | MP4 | Captions |
| --- | --- | --- |
| Plybird in Action · 1:17 | [Download 1080p · 29 MB](https://www.activa.studio/assets/plybird/plybird-in-action.mp4?v=4a46e15955) | [English VTT](https://www.activa.studio/assets/plybird/plybird-in-action.en.vtt?v=756a2b899a) |
| Local AI in action · 0:36 | [Download square video · 17 MB](https://www.activa.studio/assets/plybird/model-studio.mp4?v=37af63651d) | [English VTT](https://www.activa.studio/assets/plybird/model-studio.en.vtt?v=c7d22898d8) |
| Full tutorial · 6:09 | [Download 4K · 85 MB](https://www.activa.studio/assets/plybird/flightcheck.mp4?v=f9190a703d) | [English VTT](https://www.activa.studio/assets/plybird/flightcheck-en.vtt?v=158e456384) |
| Plybird overview · 2:30 | [Download 1080p · 48 MB](https://www.activa.studio/assets/plybird/refresh/build75/overview-v26/Plybird-Overview.mp4?v=8977dfee4c) | [English VTT](https://www.activa.studio/assets/plybird/refresh/build75/overview-v26/plybird-en.vtt?v=ab6eabe11f) |
| Team Activity · 24 sec | [Download 7 MB](https://raw.githubusercontent.com/brianmcguire/plybird-community/main/media/Plybird-Team-Activity.mp4) | [English VTT](https://raw.githubusercontent.com/brianmcguire/plybird-community/main/media/Plybird-Team-Activity.vtt) |

The Team Activity clip follows a separate example. A calendar app’s Save button gets cut off at larger text sizes. [Compare two proposed fixes on Mac](media/mac-compare.png) and [see the missing screenshot request in Decision Center on iPhone](media/iphone-decision.png).

The quick demo features “Dash.” The tutorial and overview use original music created with OpenAI Sound. The overview includes a training diagram rendered with [Archify](media/Archify-credit.txt) and an icon from [Lobe Icons](media/LICENSE-LobeIcons.txt). The handoff screenshots include the [OpenClaw logo](media/OpenClaw-LICENSE.txt).

</details>

## Beta feedback

[Ask a question](https://github.com/brianmcguire/plybird-community/discussions/categories/q-a) · [Share a workflow](https://github.com/brianmcguire/plybird-community/discussions/categories/show-and-tell) · [Discuss an idea](https://github.com/brianmcguire/plybird-community/discussions/categories/ideas) · [Browse feedback](https://github.com/brianmcguire/plybird-community/issues)

If something breaks, [tell us what you did and what happened](https://github.com/brianmcguire/plybird-community/issues/new?template=bug.yml). If you want Plybird to work differently, [describe what you’re trying to do](https://github.com/brianmcguire/plybird-community/issues/new?template=feature.yml).

**Issues and discussions are public.** Please leave out private code, project names, logs, email addresses and access keys. For security or account questions, [contact us privately](SECURITY.md).

[Contribute an example or a documentation fix](CONTRIBUTING.md). The [MIT license for the standalone examples](examples/LICENSE) applies only inside `examples/`. Activa Studio keeps the Plybird app source, builds and beta downloads private.
