[![Rage Prompting. A mouse hits the button and agent 129 clocks in.](assets/rage.gif)](assets/opening.mp4)

# Rage Prompting

**Scream into the mic. Get a bug report with witnesses.**

You can change your mind halfway through a rant. Your AI should keep up.

[Download the demo](https://github.com/AgriciDaniel/rage-prompting/archive/refs/heads/main.zip) · [Read the skill](rage-prompting/SKILL.md) · [Get the 40s metal opening](assets/opening.mp4) · [Read the lyrics](assets/opening.md)

> CHAT. I claimed one reward twice. DELETE THE BUTTON.<br>
> Wait. No. Keep the confetti. And I still want tomorrow's moon.

**On the mic**<br>
I tapped once for the moon and twice for a second property tax bill.

**What your coding assistant gets**

```text
Reproduce two taps on reward A. Check whether the inventory or
just the display doubled. Keep the confetti on successful claims.
Try A, A, then a fresh reward B. Show the total after each tap.
Expected totals are 1, 1, 2. Report anything you couldn't verify.
Stop at a proposed fix.
```

That last moon matters. Disabling the button forever would pass a two-click test.

## Break the moon in 30 seconds

1. Unzip the [project](https://github.com/AgriciDaniel/rage-prompting/archive/refs/heads/main.zip). Open **`demo.html`** in a browser. Keep the folder together.
2. Claim **A**, **A again**, then **B**. Switch to the fixed build and repeat. Watch the counts.
3. Under **Your turn**, try **Tiny boss** or type your own rant. Pick a delivery, inspect the prompt and use **Copy for AI**. Paste it into an assistant you trust.

![The broken build gives 1, 2, 3 moons. The fixed build gives 1, 1, 2.](assets/replay.gif)

The [demo](demo.html) runs offline. Both builds and the example brief are scripted. The page packages your text with the skill and its notes. Your assistant does the translation. Strip out private details before pasting. No API key, microphone or account needed for the demo.

## Choose your volume

| Setting | What you get |
| --- | --- |
| **Quiet** | Just the brief. HR is watching. |
| **Clean** | One punchline, then the brief. Professionally disappointed. |
| **Full tilt** | Up to three reaction lines. The keyboard has filed a complaint. |
| **Clip mode** | Add a three-shot plan to any delivery. |

If a missing detail blocks the job, the skill asks one question first. If you say **pause**, it stops. Even if the other 128 agents just got here.

## Install the skill

From the extracted project folder, with Python 3.11 or newer, pick one destination.

```bash
# Codex
python3 tools/install.py ~/.agents/skills

# Claude Code
python3 tools/install.py ~/.claude/skills
```

The installer copies [SKILL.md](rage-prompting/SKILL.md) and two references into a new `rage-prompting` folder. It refuses to overwrite an existing installation. You can also copy the entire [skill folder](rage-prompting/) by hand.

Try this in a new session.

```text
Use rage-prompting, full tilt. CHAT. The boss walks in and I feel
like I have to show him where the bathroom is. Make him huge.
WAIT. Keep him tiny. I want the room to get scared first.
```

<details>
<summary><strong>What does “the room gets scared” look like?</strong></summary>

*Chat, he's the size of a grape. Why did the chandelier just hold its breath?*

Keep the boss tiny. Show two entrances with the same framing and no music. In one, every swinging light stops the instant he steps inside. Ask a first-time viewer when they sensed danger and what caused it. Stop at the storyboard.

</details>

<details>
<summary><strong>What if I was confidently wrong?</strong></summary>

> I blamed the drummer. Lin showed me the kick is on time. Only the lights are late. Keep her mix.

*Lin, I owe you an apology. I fired a drummer over a lamp.*

Leave the mix alone. Compare the first and last lighting hits with the audio grid. Check for a fixed delay versus increasing drift. Show the same passage after one proposed lighting change.

</details>

## Break the translator

[Submit a replay](https://github.com/AgriciDaniel/rage-prompting/issues/new?template=worst-take.yml) with a fictional rant, the detail it lost and a test that would catch the mistake. Leave out logs, screenshots, credentials and real names.

The first version guessed a calendar schedule before it asked what the speaker meant. We tightened the test after seeing that miss. [Read the trial](brain/assets/template-brain/wiki/experiments/Translation%20Trial.md) for the ten batched cases and four fresh inputs. We knew the answers. There is no evidence that yelling improves model performance.

## Inside the brain

| If you want to… | Open |
| --- | --- |
| See where the ideas came from | [Video Breakdown](brain/assets/template-brain/wiki/deliverables/Video%20Breakdown.md) and [xQc Behind the Rant](brain/assets/template-brain/wiki/deliverables/xQc%20Behind%20the%20Rant.md) |
| Follow a reversal or give credit | [Director Decisions](brain/assets/template-brain/wiki/deliverables/Director%20Decisions.md) |
| Tune a joke or write a regression case | [Voice Booth](brain/assets/template-brain/wiki/deliverables/Voice%20Booth.md) and [Replay Lab](brain/assets/template-brain/wiki/deliverables/Replay%20Lab.md) |
| Explore the Obsidian vault | [Brain guide](brain/README.md) |
| Run the checks or update the skill | [Contributor guide](CONTRIBUTING.md) |

Inspired by [xQc's compilation](https://www.youtube.com/watch?v=cDvkGrQkSs4) and [Matthew Berman's commentary](https://www.youtube.com/watch?v=I_DQY3v5Hfo). Independent parody. The avatar's lines are original. No endorsement or affiliation.

[License](LICENSE) · [Media credits](assets/opening.md) · [Security](SECURITY.md)
