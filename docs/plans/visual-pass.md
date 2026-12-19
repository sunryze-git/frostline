# Visual pass
## Goal
Keep the sunset prominent and the left-aligned controls readable across KDE.
Frame #0c101a, card #0e141e, popup #121622, text #e8ecf2, ice #7fb4d8, terminal #0a0c12. IBM Plex Sans for UI and Maple Mono NF for code.
Keep [icon  label       chevron] above [marker  selected row]. A narrow selection marker distinguishes selection from hover without increasing tint everywhere.
## Done criteria and chunks
- [x] build_colors.py. Check a new Konsole over a controlled pattern for glass and blur.
- [x] build_kvantum.py. Render the gallery, inspect arrows and selected row, preserve 28px controls.
- [x] build_gtk.py. Use one popup surface per toolkit version. Parse GTK CSS and remeasure widgets.
- [x] Verify unchanged panel indicators, Spectacle rule and active shell. Review and record limits.
## Progress
Approved. Recovery archive in backup-visual-pass/before.tgz. Local theme outside Git.
Konsole measured (10,12,18,204) over a ten-pixel stripe test, composited channel standard deviation below 0.5. Qt controls, list and tree rows stayed 28px. The gallery confirmed a two-pixel ice marker and matching spin arrows. GTK 3 and 4 parsed with no errors and standard controls measured 28px. GTK popup painting was checked by selector and installed file, not by screenshot. Sonnet review found no blockers. Task SVGs match the generator, Plasma is active and Spectacle remains in the blur list.
## Friction
The first gallery showed a fallback triangle for a disabled spin arrow. Added the missing disabled asset and verified both chevrons.
## Later
Manual checks in applications that override toolkit rendering.
