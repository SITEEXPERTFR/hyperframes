# Cleavr — « Levée de 8 M€ » · Spot seed 1:1 · HyperFrames

**Vidéo #3 / 3** — carte portfolio « Vidéo Levée de Fonds / Milestone — 1:1 LinkedIn & X » (studio JOHN — Motion Design UI & Vidéos Produit 60 fps, `john-motion.vercel.app/demo/cleavr`).
Même famille visuelle que les vidéos #1 (Kairo) et #2 (Pixel Pop!) ; consommateur 3/3 du pipeline HyperFrames multi-scènes.

**Livrables**

| Fichier | Spec |
|---|---|
| `cleavr-8m-1x1.mp4` (racine du repo) | **1080×1080 · 60/1 fps · 480 frames · 8.000 s · AAC stéréo 48 kHz · 2.29 MB** |
| `cleavr-8m-1x1-720p.mp4` (racine du repo) | 720×720 dérivée (léger, pour partage/aperçu) |
| `cleavr-video/` | source projet HyperFrames (4 sous-compositions + helpers) |

Vérification : `ffprobe` (60/1, 480 frames, AAC 48 kHz stéréo, 8.000 s) + snapshots HyperFrames à 0.8/1.8/2.8/3.6/4.4/5.2/6.2/6.5/7.1/7.4/7.76 s + extraction ffmpeg de frames du MP4 final.

## Le spot

1. **Impact** — badge « NOUVELLE ÉTAPE · SEED EUROPE », compteur tabular-nums « 8,0 M€ » interpolé `0,0 → 8,0` (lock-punch @1.20 s sur l'impact SFX ; l'odometer mécanique roulement-DOM a été abandonné : chiffres rognés + trait parasite à 0.8 s), accroche « L'Europe paiera dans les temps. »
2. **Agent IA en action** — carte produit : rows factures #2026-841 / 849 / 852 basculent *Retard → Encaissé / Programmé* en 3 moments synchronisés aux chimes (3.36 / 4.11 / 4.81 s), trésorerie cumulée +70 540 € interpolée en `tabular-nums` (objet GSAP + `onUpdate`, formateur fr espace insécable — **0 chiffre coupé**), barre de progression 60.7 % → 86.9 % → 100 %. Carte verrouillée sur le résultat jusqu’à 5.42 s (sortie courte 5.42 → 5.60 s).
3. **Preuve chiffrée (bento)** — **80 %** temps de relance économisé · **−40 % DSO** en moyenne constatée · **24 h** pour passer en live (relié à l'ERP). Pied : « Round mené par Varsity · 6 octobre 2026 ».
4. **Lockup** — hero reconstruction en radial-mask `#00071a` (opacity .30), horizon lumineux, **lockup géométrique SVG inline** : pictogramme en arc « C » (7 formes arrondies blanches, viewBox 110×110) à gauche de « Cleavr » (Plus Jakarta Sans 700, tracking −0.03em, blanc pur, **sans point final**) + CTA `cleavr.fr` ; méta « LEVÉE DE 8 M€ · SEED · 6 OCTOBRE 2026 ». Le même lockup (pictogramme 40 px / texte 38 px) signe la carte produit en scène 2.

## Reconstruction assumée — jamais un asset officiel

Les visuels officiels Cleavr (logo vectoriel, hero, photos) sont **inaccessibles depuis le sandbox** (egress réseau). Tout ce qui est à l'écran est une **reconstruction typographique/CSS déclarée** : wordmark « cleavr. » + point bleu, lettermarks, carte produit, halos/horizon, grain. Rien ne doit être présenté comme l'identité officielle Cleavr.

**Les pills Pennylane / Qonto / stripe sont une illustration** (pile fintech typique), **pas une liste d'intégrations vérifiée** et sans valeur de recommandation.

## Chiffres : brief vs presse

Source de vérité du spot = **brief interne** (`BRIEF_AUTONOME_HYPERFRAMES_CLEAVR.md`) : KPIs on-screen **80 % / −40 % DSO / 24 h**.
La presse annonce −37 % DSO / +40 % accélération cash / −80 % temps de relance — le −37 % n'est pas utilisé on-screen ; le −40 % est **le chiffre du brief** (retenu tel quel, pas une correction).

Faits utilisés on-screen (press, communiqué Cleavr, 6 oct. 2026) : **round mené par Varsity**, **6 octobre 2026**, levée **8 M€ Seed**.
Faits presse non affichés : 100+ entreprises, 1,5 Md€+ encaissés, 6 pays (+18 en vue), 20 recrutements, pre-seed 1 M€ (mars 2026).
**Aucun nom de client n'est inventé** (un footer draft « Swile · Pennylane · Greenly · Skello » a été retiré).

## SFX — écarts assumés vs brief

Audio 100 % synthétisé (`tools/synthesize-audio.py`, stdlib), peak −1.5 dBFS.

| Cue | Brief | Réalisé |
|---|---|---|
| riser | 0.25 → 1.20 s | ✅ conforme |
| sub-bass impact | 1.20 s (0 Hz lock) | ✅ conforme |
| whoosh transition | 2.35 s | ✅ conforme |
| chimes | 3.30 / 4.05 / 4.75 | **3.36 / 4.11 / 4.81** — atterrissage synchro sur les flips UI (0.96 / 1.71 / 2.41 s scène → absolu 3.36 / 4.11 / 4.81) |
| micro-impacts | 5.60 s | **5.68 s** (scène 3 entrée, stagger 0.08) |
| pad final | 6.80 → 8.00 s, fade 200 ms | ✅ conforme |

## QA

- `hyperframes check` → **ok:true · 0 erreur** (lint/runtime/layout 0, contrast **0** après remontée fg `#4d5b75 → #6b7a95`, craft **9 warnings**).
- **craft `line_unread` ×9** (scènes 3 et 4) — irréductibles dans le mandat 8.0 s / chorégraphie imposée (plancher de hold 2 s > durée des scènes finales) ; **acknowledged**, documentés ici plutôt que masqués.
- `audio_check_unavailable` (info) — vérif audio faite à la main via ffprobe + écoute montage.
- Les halos de bascule ont été portés sur `.pill-ok` (box-shadow animée au moment du flip + scale punch 1.06 → 1.0) ; `.s2-flash` supprimée (aucun cercle vert flottant sur les badges orange).
- **Piège tooling majeur trouvé & corrigé** : les `.clip` **internes** des sous-compositions HyperFrames sont en **temps scène (0-based)**, pas film-absolu. `s2/s3/s4` utilisaient des fenêtres film-absolutes → scènes 3–4 noires (et s2 ne passait que par chance, local 2.9 ∈ [2.4, 5.6]). Corrigé en `data-start="0"`. `hyperframes check` = ok:true pendant que le film rendait noir — **QA visuelle (snapshots + frames du MP4) prime, toujours.**
- Render : fallback screenshot (« BeginFrame did not run ») — non fatal, frames vérifiées.

## Contraintes honorées

60 fps exact · 480 frames · 8.000 s · 1:1 · zone sûre 72 px · titres ≥ 48 px · plancher typo 28 px · GSAP exclusif (power4/expo/power2, power3/back) · pas de `@keyframes`/rAF · timelines pausées par scène (`window.__timelines["sN"]`) · root `#root{position:absolute;inset:0}` · fromTo uniquement · pas de glyphs hors Inter/Mono subset (→ remplacé par flèche SVG, ✓ par check SVG) · fond `#00071a`, accent `#2e67fc`, succès `#34d399` · logo blanc sur fond sombre · `git add -f` requis (`compositions/` est gitignoré ligne 169).

*Reconstruction non affiliée à Cleavr. Ne pas présenter comme un asset officiel.*
