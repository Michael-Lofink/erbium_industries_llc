---
aliases:
  - Empath Archetype
type: archetype
status: playtest
audience: player
updated: 2026-12-18
tags:
  - starfinder-2e
  - archetype
  - homebrew
  - occult
  - settled-systems
---
# Empath

You can feel the relief of a crew packed into an escape pod when the docking clamps engage. As you step through the hatch, you can pick out the one passenger whose fear has grown worse since the rescue ship arrived.

Some empaths learn to separate other people’s feelings from their own while working in crowded clinics or sorting out disputes between shipmates. With practice, you can take on a companion’s panic long enough for them to act or make an attacker feel the injury they just inflicted.

## Using this archetype

**Emotion sense.** Your emotion sense (also called emotionsense) detects creatures capable of feeling emotions within range and line of effect, even when they’re calm. It excludes mindless creatures and creatures immune to mental or emotion effects. A closed bulkhead blocks the sense. Darkness, silence, and ordinary smoke leave it usable.

Use the normal rules for an imprecise sense. You usually know a creature’s space, though Stealth can require you to Seek. A creature you perceive only this way is at best hidden to you (DC 11 flat check to target it). The sense alone reveals neither identity nor a specific feeling.

**Reading emotions.** When an ability reveals an emotion, the player describes their character’s feeling and the GM describes an NPC’s. Report the feeling as the creature experiences it, even if it’s mistaken about the circumstances. An honest witness and a smuggler might both panic when the inspector opens the same case.

**Range and defenses.** Empath abilities require line of effect. A listed range is independent of your emotion sense unless the ability says otherwise. Use the higher of your class DC or spell DC for Empath saving throws. The counteract rank of an ongoing Empath effect is half your level rounded up.

## Feat progression

| Level | Feats |
| --- | --- |
| 2 | Empath Dedication |
| 4 | Find Common Ground, Take Their Fear |
| 6 | Limited Telepathy, Sow Doubt |
| 8 | Broadened Sense, Steady a Companion |
| 10 | Emotional Echo, Painful Feedback |
| 12 | Familiar Presence, Shared Relief |
| 14 | Pinpoint Distress, Share the Wound |
| 16 | Spreading Doubt |
| 18 | Restore Composure |
| 20 | Collective Courage |

## Level 2

```sf2e-stats
# Empath Dedication
## Feat 2
==Uncommon== ==Archetype== ==Dedication== ==Occult==

**Prerequisites** Wisdom +2 or Charisma +2

A part of the solution to UNITY. You gain emotion sense as an imprecise sense with a range of 15 feet. If you already have emotion sense, use the longer range and gain a +1 circumstance bonus to Perception checks to Read Emotion.

You become trained in Diplomacy. If you’re already trained in Diplomacy, become trained in another skill of your choice. You gain Read Emotion.

**Special** You can’t have both Empath Dedication and Telepath Dedication, even if you receive one as a bonus feat. You can’t select another dedication feat until you’ve gained two other feats from the Empath archetype.
```

---

```sf2e-stats
# Read Emotion `pf2:1`
==Concentrate== ==Detection== ==Mental== ==Occult== ==Secret==

**Range** your emotion sense
**Targets** one creature you observe and detect with emotion sense

Sense Motive against the target. In addition to the usual result, on a success you learn its strongest current emotion. On a critical success you also learn which person, object, or event the target associates most closely with that feeling, if any. You recognize a person or object you can perceive. Otherwise you receive a brief description from the target’s perspective, such as “the medic who signed the release.”

On a failure or critical failure, the GM describes a feeling consistent with the impression you receive from Sense Motive. As with Sense Motive, you can usually try again only after a significant change in the situation.

With a willing target, you can skip the check and instead choose one of you to share a current feeling with the other. This exchange requires no shared language.
```

---

## Level 4

```sf2e-stats
# Find Common Ground
## Feat 4
==Archetype== ==Occult==

**Prerequisites** Empath Dedication

When you Read Emotion using Sense Motive, the GM suggests a subject that might put the target at ease. On a success, you learn a genuine concern if it has one. On a failure, the suggestion fits your impression.

Choose yourself or one ally you brief. If you succeeded, the chosen creature gains a +2 circumstance bonus to its next Diplomacy check to Make an Impression on the target or Request something of it, provided it addresses the concern and attempts the check within 10 minutes.
```

---

```sf2e-stats
# Take Their Fear `pf2:R`
## Feat 4
==Archetype== ==Emotion== ==Mental== ==Occult==

**Prerequisites** Empath Dedication
**Trigger** A willing ally you can see within 30 feet gains the frightened condition or its frightened value increases.
**Requirements** You’re free of the frightened condition and can become frightened.

You feel the same rush of panic as your ally. Reduce the ally’s frightened value by 1 and become frightened 1 yourself. The ally’s frightened value must be able to decrease. The ally becomes temporarily immune to your Take Their Fear for 10 minutes.

The transfer affects only the frightened value. Fleeing follows its own duration.
```

---

## Level 6

```sf2e-stats
# Limited Telepathy
## Feat 6
==Archetype== ==Occult==

**Prerequisites** Empath Dedication

You learn to put words to the feelings you share. You gain limited telepathy with a range of 30 feet, allowing you to communicate mentally with a creature you’ve located that shares a language with you. You can exchange deliberate messages at the pace of ordinary speech. Activities that require audible speech still require sound.

If you already have limited telepathy or telepathy, increase the range of one of those abilities by 30 feet instead. Keep its existing language rules.
```

---

```sf2e-stats
# Sow Doubt `pf2:1`
## Feat 6
==Archetype== ==Concentrate== ==Emotion== ==Mental== ==Occult==

**Prerequisites** Empath Dedication
**Range** 30 feet
**Targets** one enemy you can see
**Defense** Will

You make the target hesitate to hurt a particular person. Choose yourself or a willing ally you can see within range. The target attempts a Will save, then becomes temporarily immune to your Sow Doubt for 10 minutes regardless of the result.

**Critical Success** The target is unaffected.
**Success** The target takes a –1 status penalty to its next attack roll against the chosen creature before the start of your next turn.
**Failure** The penalty is –2 and applies to all attack rolls against the chosen creature until the start of your next turn.
**Critical Failure** As failure, and the target is off-guard to the chosen creature for the same duration.
```

---

## Level 8

```sf2e-stats
# Broadened Sense
## Feat 8
==Archetype== ==Detection== ==Occult==

**Prerequisites** Empath Dedication

Increase the range of your imprecise emotion sense by 15 feet. When you Seek with emotion sense, you can tell which creatures you detect are frightened and which are subject to an ongoing emotion effect. The specific effect and its source remain unknown.
```

---

```sf2e-stats
# Steady a Companion `pf2:1`
## Feat 8
==Archetype== ==Concentrate== ==Emotion== ==Mental== ==Occult==

**Prerequisites** Empath Dedication
**Range** 30 feet
**Targets** one ally you can see

You recall a moment when you felt safe and let your ally experience the relief you felt then. Reduce the target’s frightened value by 1, or choose one ongoing harmful emotion effect on the target that allowed a Will save and has a duration of 1 minute or less.

For the second option, the target immediately attempts a Will save against the original DC. On a success, the effect ends for that ally. After either option, the target is temporarily immune to Steady a Companion for 10 minutes.
```

---

## Level 10

```sf2e-stats
# Emotional Echo
## Feat 10
==Archetype== ==Concentrate== ==Detection== ==Exploration== ==Occult==

**Prerequisites** Empath Dedication
**Frequency** once per hour
**Time** 1 minute

You spend a minute touching an object or a fixed surface, such as a bunk or the inside of an airlock door. You sense the strongest emotion felt in the past 24 hours by a creature in contact with it. Only creatures your emotion sense could detect can leave an echo.

You learn the feeling, roughly how long ago it occurred, and whether it intensified or eased before contact ended. The GM chooses among equally strong impressions. If the object carries no impression, you learn that instead. Each object or continuous surface can yield only one reading to you per day.
```

---

```sf2e-stats
# Painful Feedback `pf2:R`
## Feat 10
==Archetype== ==Emotion== ==Mental== ==Occult==

**Prerequisites** Empath Dedication
**Frequency** once per 10 minutes
**Trigger** An enemy you can see within 30 feet damages a willing ally you can see within 30 feet with a Strike.

You make the attacker feel the pain it just caused. It takes 5d6 mental damage with a basic Will save. This damage increases by 1d6 at 12th level and every 2 levels thereafter.

The damage the attacker takes can’t exceed the Hit Points the ally lost to the Strike.
```

---

## Level 12

```sf2e-stats
# Familiar Presence
## Feat 12
==Archetype== ==Detection== ==Mental== ==Occult==

**Prerequisites** Empath Dedication

During your daily preparations, spend 1 minute together with up to five willing creatures. Each shares a feeling with you, and you learn to recognize how that creature experiences it. Until your next daily preparations, you recognize each participant whenever you detect it with your emotion sense, even if its appearance has changed.

A participant you detect this way counts as visible to you for the triggers and targets of Empath abilities that help that participant. Ignore the flat check for targeting a hidden or concealed creature with those abilities. All other range and targeting requirements still apply.
```

---

```sf2e-stats
# Shared Relief `pf2:R`
## Feat 12
==Archetype== ==Emotion== ==Mental== ==Occult==

**Prerequisites** Empath Dedication
**Frequency** once per 10 minutes
**Trigger** You or a willing ally you can see within 30 feet regains Hit Points from a healing effect during an encounter.

As the pain subsides, you share the sudden relief with a second creature. Choose yourself or a willing ally you can see within 30 feet, other than the creature that triggered the reaction. The chosen creature gains temporary Hit Points equal to the Hit Points restored to the triggering creature, up to your level. They last for 1 minute.
```

---

## Level 14

```sf2e-stats
# Pinpoint Distress `pf2:1`
## Feat 14
==Archetype== ==Concentrate== ==Detection== ==Mental== ==Occult==

**Prerequisites** Empath Dedication, Broadened Sense

Seek using emotion sense. For this check and until the start of your next turn, your emotion sense is precise within 30 feet for frightened creatures and creatures under a harmful emotion effect. Use the normal rules for detection with a precise sense.

If a creature ceases to qualify, you immediately return to sensing it with your usual senses.
```

---

```sf2e-stats
# Share the Wound `pf2:R`
## Feat 14
==Archetype== ==Emotion== ==Mental== ==Occult==

**Prerequisites** Empath Dedication, Take Their Fear
**Frequency** once per 10 minutes
**Trigger** A willing ally you can see within 30 feet would lose Hit Points from damage.

You take on part of the injury. After applying the ally’s defenses and temporary Hit Points, transfer up to half the remaining damage (rounded down), to a maximum of twice your level, from the ally to yourself. You lose that many Hit Points directly. This loss bypasses temporary Hit Points and can’t be reduced, prevented, or transferred again.

Your ally takes the remaining damage and any other effects of the hit. You can fall unconscious from this transfer.
```

---

## Level 16

```sf2e-stats
# Spreading Doubt `pf2:2`
## Feat 16
==Archetype== ==Concentrate== ==Emotion== ==Mental== ==Occult==

**Prerequisites** Empath Dedication, Sow Doubt
**Frequency** once per 10 minutes

Choose up to four enemies you can see within 30 feet. Use Sow Doubt against each of them, protecting the same creature from all of them. Each enemy rolls its own save. Spreading Doubt and Sow Doubt share the same temporary immunity.
```

---

## Level 18

```sf2e-stats
# Restore Composure `pf2:R`
## Feat 18
==Archetype== ==Emotion== ==Mental== ==Occult==

**Prerequisites** Empath Dedication, Steady a Companion
**Frequency** once per day
**Trigger** A harmful emotion effect finishes resolving against you or at least one ally you can see within 60 feet.

Choose up to four creatures affected by the triggering effect from among yourself and allies you can see within 60 feet. Reduce each chosen creature’s frightened value by 2. A chosen creature that attempted a Will save against the effect and remains affected can immediately repeat that save against the original DC. On a success, the effect ends for that creature.

An improved result applies only to ongoing effects. Damage already taken and actions already spent stand.
```

---

## Level 20

```sf2e-stats
# Collective Courage `pf2:2`
## Feat 20
==Archetype== ==Aura== ==Concentrate== ==Emotion== ==Mental== ==Occult==

**Prerequisites** Empath Dedication, Shared Relief
**Frequency** once per day
**Area** 30-foot emanation
**Duration** 1 minute

For the duration, you and willing allies in the aura feel one another’s relief whenever someone withstands danger. Each gains a +2 status bonus to saves against emotion effects and reduces their frightened value by an additional 1 at the end of their turn.

Once per round, when you or a willing ally in the aura succeeds at a saving throw against an enemy’s harmful effect, you can choose another willing creature in the aura, including yourself if an ally succeeded. The chosen creature gains 20 temporary Hit Points for 1 round and can use its reaction to Step or Stride up to half its Speed. You make this choice as a free action triggered by the successful save.

The aura ends if you fall unconscious.
```
