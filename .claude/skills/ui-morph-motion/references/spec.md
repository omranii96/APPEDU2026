# Spec « une forme, jamais de coupe »

Deux versions de la même structure XML : l'originale (fournie par l'utilisateur, d'après le modèle
ouvert par @twoclipping, ~907 k vues) et une variante « film produit ». Garder la structure
inputs → direction → structure → build → gotchas → start : c'est elle qui fait la qualité.

## 1. Originale : boucle d'états d'UI (7 mesures à 120 BPM)

```xml
<inputs>
Ask me for: 8 to 12 UI states I want the shape to become (e.g. button, loader, player, slider, toggle,
tabs, chart, command palette, toast), pure black and white or one accent color, and a royalty-free song
around 120 BPM (e.g. Mixkit, free for commercial use).
</inputs>

<direction>
Dribbble-level UI motion. One shape, never cut: every state is the same element morphing its size,
radius and color while its content swaps with a short blur. A cursor drives every change with real
clicks and drags. Light warm-gray canvas, black and white components, one clean UI font (Geist).
Springs everywhere, a tiny overshoot at most. The camera zooms so each state fills the frame.
The last frame is the first frame, so it loops.
Banned: bouncy easing, particle bursts, glows, gradients on UI chrome, mismatched icon strokes,
dead time, anything that looks like a template.
</direction>

<structure>
120 BPM, 7 bars, something happens on every beat.
Button → loader → check → dynamic island → music player with a play/pause morph → scrub the progress
bar → it becomes a volume slider that stretches when dragged past max → a toggle flips on the beat →
the knob becomes a liquid tab indicator → the tabs open into a chart that draws itself, with a tooltip
on hover → it collapses into ⌘K → type to filter → enter → toast → back to the button.
</structure>

<build>
1. One HTML file, square 1440x1440. Every style is computed from time inside seek(t): no CSS
   transitions, no timers, no state carried between frames.
2. Springs are closed-form step responses. A value that changes target many times is the sum of one
   spring per change, so it stays a pure function of time.
3. The tab indicator's two edges ride different springs, so the leading edge stretches ahead of the
   trailing one. Same trick for the toggle knob.
4. Drags are direct manipulation: while the cursor is held, the value is computed from its position.
   On release it springs back from wherever it was.
5. Analyze the song with numpy for the beat grid and start on a downbeat. Place every UI sound by its
   measured peak.
6. Render with Playwright: 4 subframes per frame, blended with ffmpeg tmix for motion blur at 60fps.
7. Render one frame per beat before the full render. Fix anything off the grid, cramped or hard to read.
</build>

<gotchas>
Never put will-change on anything the camera scales or the text renders blurry. Text that swaps inside
a morphing container needs its own enter and exit timing or it overlaps. Make the last frame identical
to the first, cursor position and speed included, or the loop stutters.
</gotchas>

<start>
Ask me for the inputs, then show me the state list on the beat grid before you write any code.
</start>
```

## 2. Variante « film produit » (8 mesures, vraies données)

```xml
<inputs>
Ask me for: my product + URL, 8 to 12 UI states that tell its story, the real data shown in each
state, brand colors + fonts + one accent, a royalty-free track near 120 BPM, formats.
</inputs>
<direction>
Product-film UI motion. One container never cuts: every state is the same element changing size,
radius and fill while its content swaps behind a short blur. A cursor drives every change.
Warm neutral canvas, one accent. Springs with at most a tiny overshoot.
Banned: bouncy easing, glows, gradients on UI chrome, particle bursts, dead time.
</direction>
<structure>
120 BPM, 8 bars, something happens on every beat.
logo → CTA button → email field (typed) → loader → success check → dashboard card → chart draws
itself → tooltip on hover → ⌘K palette → toast → logo.
</structure>
<build>
1. One HTML file, one canvas, window.seek(t). No CSS transitions, no timers, no carried state.
2. Closed-form springs. A value with many targets = sum of one spring per change.
3. Text inside a morphing container enters after the morph starts, leaves before the next one.
4. Tab indicators: leading and trailing edges on different springs so they stretch.
5. Beat grid from the track (numpy/librosa). Start on a downbeat. UI sounds on measured peaks.
6. Render in headless Chrome at 60 fps, 4 subframes per frame, blended for motion blur.
</build>
<gotchas>
Never use will-change on anything the camera scales (blurry text).
The last frame must equal the first, cursor position and velocity included.
</gotchas>
<start>Ask for the inputs, then show me the state list on the beat grid before writing code.</start>
```

## Grille à 120 BPM (repère)

1 temps = 0,5 s · 1 mesure = 4 temps = 2 s · 7 mesures = 28 temps = 14 s · 8 mesures = 16 s.
Exemples réels : MakerMap (@verbove, 20 s, une forme qui traverse tout le produit), film d'éditeur
vidéo dessiné (@NFT_Chen).
