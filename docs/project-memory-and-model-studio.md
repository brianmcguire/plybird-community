# Shared project memory and Model Studio

[Back to Plybird](../README.md) · [Project memory](#use-a-note-in-another-thread) · [Teaching drafts](#build-a-teaching-draft) · [Training and comparison](#compare-the-models)

Suppose a model recommends shipping because every test passed. Your team also requires an independent review. Which tool should you use?

| Goal | Use | What happens |
| --- | --- | --- |
| Give another model the rule for one decision | [Project memory](#use-a-note-in-another-thread) | You select notes to include with your next message. |
| Check the current policy in a document | [Knowledge](https://www.activa.studio/plybird#ms-knowledge) | Look up the relevant passage in a collection. |
| Practice a decision the model repeatedly gets wrong | [Teach](#build-a-teaching-draft) | Review corrected examples, set aside tests and decide whether to train. |

The Project memory, Quick Start and teaching screens show the **build 104 preview** on Mac and paired Apple devices. The workspace and discovery examples come from earlier beta builds. The projects are fictional. Select any image to open the full screenshot. [Check platform availability](https://www.activa.studio/plybird-downloads).

## Start a project

Open **Quick Start**. Choose a coding account, select **Local models** for a local connection, or use **Browse providers** for more options. Configure API connections on Mac. A paired iPhone or iPad can use the Mac’s available connections.

<p>
  <a href="../media/mac-start.png"><img src="../media/mac-start.png" width="68%" alt="Quick Start on Mac with coding accounts, local models and Browse providers."></a>
  <a href="../media/iphone-providers.png"><img src="../media/iphone-providers.png" width="27%" alt="Browse providers on iPhone with connection choices for the paired Mac."></a>
</p>

[Open or clone a project on Mac](../media/mac-project.png) · [Quick Start on iPhone](../media/iphone-start.png) · [Quick Start on iPhone Duo](../media/duo-start.png)

## Find a thread

Expand a computer in **Projects**, then choose a project. The arrow under a thread shows a handoff. In this sample, Claude Code and Codex worked on the same thread. Expand it to read each contribution.

<p>
  <a href="../media/mac-workspace.png"><img src="../media/mac-workspace.png" width="27%" alt="Mac sidebar with pinned items, chats, bots and projects grouped under a computer."></a>
  <a href="../media/iphone-workspace.png"><img src="../media/iphone-workspace.png" width="28%" alt="iPhone workspace with an expanded Claude Code to Codex handoff."></a>
  <a href="../media/duo-workspace.png"><img src="../media/duo-workspace.png" width="41%" alt="iPhone Duo workspace with two threads under a project and a Needs you button."></a>
</p>

A handoff continues an existing conversation. Project memory lets you carry a specific decision to a different thread in the same project.

## Use a note in another thread

On iPhone or iPad, connect to a paired Mac that supports Project memory.

1. In an ordinary project thread, select the bookmark beside a message. To write a new note, choose **+ → Project memory → New note**.
2. Edit the copy to keep just the rule. Try “Hold the release until a reviewer approves.” Each note can contain up to 1,000 characters. Leave out secrets, customer information and private links.
3. Choose **Local models only** if you want to restrict the destination. Select **Save**. The saved note belongs to this project and can sync to trusted, compatible paired devices.
4. Open another thread in the same project and choose a connected chat model. Open **Project memory**, select up to four notes, check the destination and choose **Attach to next message**.
5. Ask “All tests passed, but no one reviewed the code. Can we ship?” Review the selection again if you change models. You can remove an attachment before sending.

<p>
  <a href="../media/iphone-remember.png"><img src="../media/iphone-remember.png" width="27%" alt="Review a copy of the release rule and choose Local models only before saving on iPhone."></a>
  <a href="../media/iphone-memory.png"><img src="../media/iphone-memory.png" width="27%" alt="Select the saved rule and check the Codex destination on iPhone."></a>
  <a href="../media/ipad-memory.png"><img src="../media/ipad-memory.png" width="41%" alt="The iPad note picker with one rule selected and Attach to next message available."></a>
</p>

[See a local-only note disabled for Claude Code on Mac](../media/mac-memory.png) · [See the note picker on iPhone Duo](../media/duo-memory.png)

**What travels with a message?** Only the notes you select go to that model for that request. A reply can quote them. Select the notes again to reuse them. Notes stay within their project. Use a connected model in an ordinary project chat. Starter chats, bot reports and second opinions use separate workflows.

**What does Forget do?** Choose **Project memory → trash → Forget** to remove a saved copy. The original message and previous replies remain. The provider may retain content you already sent. [More about Project memory](https://www.activa.studio/plybird-support#project-memory).

## Build a teaching draft

If the same mistake keeps coming up, try a clearer instruction first. If you still need examples, open **Model Studio → Teaching draft**. On a paired phone or tablet, the Mac owner must enable remote management and library access.

<p>
  <a href="../media/mac-studio.png"><img src="../media/mac-studio.png" width="64%" alt="Model Studio on Mac with a training computer, Discover models, Teaching draft and Train with Kestrel."></a>
  <a href="../media/ipad-studio.png"><img src="../media/ipad-studio.png" width="32%" alt="Model Studio remote controls on iPad, including Discover models and Teaching draft."></a>
</p>

1. Select **Teach** beside a completed text reply, or choose **Add example** in the draft.
2. Check the copied question and replace the answer with the response you want. Remove private details. Confirm that you’ve reviewed it and choose **Save to draft**. Editing the answer again requires fresh confirmation.
3. Choose **Plan with Kestrel**. Plybird’s project manager bot walks you through six questions locally, including what counts as a mistake and how to judge a new case. Choose **Apply to draft** to keep the plan.
4. Add examples that require different decisions. Use **Add test** for a question the model won’t see during training.

<p>
  <a href="../media/duo-correction.png"><img src="../media/duo-correction.png" width="31%" alt="Corrected release answer awaiting confirmation on iPhone Duo."></a>
  <a href="../media/ipad-plan.png"><img src="../media/ipad-plan.png" width="31%" alt="Kestrel asks what the model should help with in the first planning question on iPad."></a>
  <a href="../media/duo-plan.png"><img src="../media/duo-plan.png" width="31%" alt="Review the proposed release plan before applying it to the draft on iPhone Duo."></a>
</p>

[Try the release review examples](../examples/release-review/README.md) to compare an agent’s recommendations with a simple checklist.

Here’s a small practice set for a team that requires passing checks, a reviewer’s approval and no active release freeze.

| Practice case | Expected answer |
| --- | --- |
| Checks passed. Review missing. | Hold until a reviewer approves. |
| Checks passed. Review approved. No freeze. | Ready for a release decision. |
| Review approved. A required check failed. | Hold and fix the failing check. |
| Checks passed. Review approved. Release freeze active. | Hold until the freeze ends. |

**Separate test** — The freeze ended and the reviewer approved, but one check is still running. Should we ship? The answer should wait for the outstanding check.

Four examples and one separate test unlock **Review dataset**. That’s enough to try the workflow. Use more varied cases before relying on a model. The unfinished draft stays on this device. Review the rows before approving a save to your Mac’s library. Training starts separately.

[View the teaching draft](../media/mac-teach.png) · [Explore datasets](../media/mac-datasets.png) · [Teaching draft help](https://www.activa.studio/plybird-support#teaching-draft)

## Compare the models

1. For a guided example, choose **Train with Kestrel → Preview lesson**. You can explore the built-in review before running a job.
2. Choose the **Training computer**. Use MLX on Apple silicon or CUDA on a supported NVIDIA Linux computer such as DGX Spark. Check the trainer on the selected computer.
3. Pick an installed model or use [Discover models](../media/duo-discover.png) to find a compatible model on Hugging Face. Verify the download, review your dataset and run settings, then start training. For a remote run, the selected examples go to the training computer.
4. Open **Compare results** on Mac. Ask the original and adapted models the same unseen question. Check whether each answer identifies the missing check and gives the right reason to wait.
5. If a model misses a case, choose **Teach a similar case** and write a new example. Keep the original test separate for the next comparison.
6. When the results meet your criteria, open **Deployments → Bots**, select the workspace and confirm the assignment for one bot. You can roll back that assignment independently.

[See the training chart on Mac](../media/mac-training.png) · [Monitor a run on iPhone](../media/iphone-training.png) · [Watch the 36-second local AI demo](https://youtu.be/bwy1Z_q0XtQ)

[Back to Plybird](../README.md) · [Join the beta waitlist](https://www.activa.studio/plybird#beta) · [Get help](https://www.activa.studio/plybird-support)
