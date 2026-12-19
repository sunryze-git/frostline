# Frostline desktop refinement
Goal: carry T3 spacing and glass through the installed desktop while preserving compact window chrome.
## Done criteria
1. Qt gallery shows 28px standard controls and measured translucent view backgrounds where supported. Check captured alpha, focus, and menu geometry.
2. GTK styles parse and use measured spacing. Verify with GTK test widgets.
3. Plasma assets match spacing tokens and the shell remains active. Compare greeter copies and check login manually (user).
4. Check active blur and cursor, preserve recovery files, and document visual limits.
## Chunks
- [x] Qt geometry and surfaces in build_kvantum.py, verify gallery.
- [x] GTK in build_gtk.py, verify parser and sizing.
- [x] Plasma, login and desktop settings, compare files and active state.
- [x] Review and document results.
## Progress
Approved after audit. Backup in backup-refinement-20261218/current.tgz.
Qt and GTK measured 28px controls. Qt list alpha was 216/255 and focus occupied two solid accent pixels. GTK switches measured 30 by 18px. Plasma active, 120 cursor entries in each format, and all five greeter asset groups match. Greeter verification read 114 keys and checked the wallpaper as the greeter user. Live login remains manual. Sonnet reviewed local sources. Follow-up verified drop-in paths, configured actual wallpaper readback and handled existing aliases.
## Friction
Personal theme directory has no Git metadata. Use dated backup and local verification.
The offscreen Qt test loaded a fallback font. Used real session widgets. Initial GTK rows and switches exceeded targets, corrected after measuring. The default cursor search path required a ~/.icons alias. The shell lacked SUDO_ASKPASS, so used installed ksshaskpass. KConfig needed -- before negative values and repeat cursor installation needed matching aliases skipped. Initial upstream file path returned 404, corrected via source tree. A GTK probe ran in the wrong directory and passed after rerunning in scratch.
## Later
Manual validation after login.
