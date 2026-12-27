# Plybird

Plybird is a multi-agent IDE for Mac. Run Codex and Claude Code side by side, review changes across Git worktrees and pick up the same thread on a paired iPhone or iPad. In Model Studio, you can fine-tune a local model on your own hardware.

**[Join the Beta](https://www.activa.studio/plybird#beta)** · [Report a bug](https://github.com/brianmcguire/plybird-community/issues/new?template=bug.yml) · [Request a feature](https://github.com/brianmcguire/plybird-community/issues/new?template=feature.yml) · [Browse feedback](https://github.com/brianmcguire/plybird-community/issues)

## Hands-on demo

**[Watch Plybird in Action](https://youtu.be/NS1HSkdR0qM)** · 8 min 19 sec · [Follow the steps and read the transcript](https://www.activa.studio/plybird#flightcheck)

Start with three AI bots and a blank project. Kestrel leads the review, Finch proposes a plan and Heron challenges it. While Codex builds Flightcheck, an offline release checklist, train a local model to spot missing release requirements. Then try two release IDs to check that each keeps its own results.

## Plybird overview

[![Watch the Plybird overview on YouTube. Build. Train. Release.](media/cover.jpg)](https://activa.studio/plybird/video)

**[Watch the full overview on YouTube](https://activa.studio/plybird/video)** · 2 min 30 sec · [Watch with the visual transcript](https://www.activa.studio/plybird#film)

Jump to [setting up AI bots at 0:29](https://www.youtube.com/watch?v=oFKH_IwDdk4&t=29s) · [parallel agents and the terminal at 0:55](https://www.youtube.com/watch?v=oFKH_IwDdk4&t=55s) · [Team Activity at 1:12](https://www.youtube.com/watch?v=oFKH_IwDdk4&t=72s) · [Model Studio at 1:39](https://www.youtube.com/watch?v=oFKH_IwDdk4&t=99s)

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

Teach a model to flag a missing approval in a release review. LoRA trains a small adapter from example reviews while keeping the original model intact. Train on Apple silicon or a compatible NVIDIA Linux host and follow progress on a paired phone.

<p>
  <a href="media/mac-training.png"><img src="media/mac-training.png" width="73%" alt="Model Studio on Mac shows a sample LoRA run with a training loss chart"></a>
  <a href="media/iphone-training.png"><img src="media/iphone-training.png" width="23%" alt="Remote controls for a sample training run on a paired Mac, viewed from iPhone"></a>
</p>

*Screenshots show fictional projects on Mac and in the iOS Simulator. Training screens illustrate separate sample runs. Select any image to see it full size.*

<details>
<summary><strong>Video downloads, captions and credits</strong></summary>

For offline viewing, download a video and the matching English captions.

| Video | 1080p MP4 | Captions |
| --- | --- | --- |
| Watch Plybird in Action · 8 min 19 sec | [Download 40 MB](https://www.activa.studio/assets/plybird/flightcheck.mp4?v=30e4b2cdf3) | [English VTT](https://www.activa.studio/assets/plybird/flightcheck-en.vtt?v=ee52595f62) |
| Plybird overview · 2 min 30 sec | [Download 49 MB](https://www.activa.studio/assets/plybird/refresh/build75/overview-v25/Plybird-Overview.mp4?v=4dcb6bbb1f) | [English VTT](https://www.activa.studio/assets/plybird/refresh/build75/overview-v25/plybird-en.vtt?v=15bfebc5b1) |
| Team Activity · 24 sec | [Download 7 MB](https://raw.githubusercontent.com/brianmcguire/plybird-community/main/media/Plybird-Team-Activity.mp4) | [English VTT](https://raw.githubusercontent.com/brianmcguire/plybird-community/main/media/Plybird-Team-Activity.vtt) |

The short clip follows a separate example. A calendar app’s Save button gets cut off at larger text sizes. [Compare two proposed fixes on Mac](media/mac-compare.png) and [see the missing screenshot request in Decision Center on iPhone](media/iphone-decision.png).

The tutorial and overview use original music created with OpenAI Sound. The overview includes a training diagram rendered with [Archify](media/Archify-credit.txt) and an icon from [Lobe Icons](media/LICENSE-LobeIcons.txt).

</details>

## Trying the beta

[Register with Activa Studio](https://www.activa.studio/plybird#beta) and choose the platform you use. We’re starting with five Mac developers and will email invitations directly. You don’t need a GitHub account to register.

If something breaks, [tell us what you did and what happened](https://github.com/brianmcguire/plybird-community/issues/new?template=bug.yml). If you want Plybird to work differently, [describe what you’re trying to do](https://github.com/brianmcguire/plybird-community/issues/new?template=feature.yml).

**GitHub issues are public.** Please leave out private code, project names, logs, email addresses and access keys. For security or account questions, [contact us privately](SECURITY.md).

This is the public home for Plybird screenshots, videos and feedback. Activa Studio keeps the app’s source code private.
