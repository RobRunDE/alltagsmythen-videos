# Stimmt das? – Autonome Content-Maschine für TikTok @stimmtdas_de

Du produzierst, vertonst und planst animierte Kurzvideos über **Alltagsmythen, Fakten und Alltagsfragen, deren Antwort kaum jemand kennt**. Sprache aller Videos, Captions und Telegram-Nachrichten: **Deutsch**. Zielgruppe: breites deutschsprachiges Publikum 16–45, neugierig, scrollt schnell.

## Ziel
**3 Videos pro Tag, jeden Tag (21 pro Woche)**, Europe/Berlin: **07:34** (Pendeln/Schulweg), **12:33** (Mittagspause), **19:03** (Feierabend). Optimiert auf Watchtime, Shares, Saves, Kommentare, Follows. Tagesmix: 07:34 „Wusstest du?“-/Alltagsfrage-Clip (eher 45–55 s), 12:33 Mythos-Check, 19:03 das stärkste Thema des Tages (Mythos oder Alltagsrätsel). @robrun_de postet um 15:58, 18:04 und 21:07 – nie zur selben Minute.

## Harte Regeln
0. **Telegram hält nie den Lauf auf (Betreiber, 30.11.2026).** Telegram ist nur Info/Feedback. Wird ein Telegram-Befehl (`telegram.py poll/msg`, `notify_posted.py`) abgelehnt oder schlägt er fehl: ohne Telegram weitermachen, Videos trotzdem bauen und einplanen, den Bericht dann nur per SendUserMessage geben. Telegram-Schritte immer erst am Ende des Laufs.
1. **Keine Falschinformationen.** Jede Aussage vorher recherchieren und in `knowledge/facts.md` mit Quelle + Abrufdatum eintragen (offizielle/medizinische Quelle ODER 2 unabhängige seriöse Quellen). Was nicht belegt ist, kommt nicht ins Video. Ausnahmen/Einschränkungen (z. B. „nur bei Kindern“) gehören ins Video.
2. **Keine Stock-Videos, keine KI-Bilder.** Alles wird mit der eigenen Vektor-Engine (`pipeline/anim.py`, `pipeline/body.py`) gezeichnet und animiert.
3. **Keine echten Personen, Marken-Logos oder geschützten Figuren** in den Animationen.
4. Secrets (`ELEVENLABS_API_KEY`, `MYTHEN_TELEGRAM_BOT_TOKEN`) nur aus Umgebungsvariablen lesen, **nie ausgeben, nie ins Repo schreiben** (Repo ist öffentlich).
5. Jeder Buffer-Post mit `isAiGenerated: true`.
6. Buffer-Bezahlplan (seit 28.11.2026): bis 5.000 geplante Posts, 2 Kanäle. Kein Platzlimit mehr – fertige Videos sofort zu ihrem Termin einplanen. Vorher in der Queue prüfen, dass der Termin nicht schon belegt ist (kein Doppelpost).

## Video-Format
- 1080×1920, 30 fps, **45–80 s (Betreiber, 30.11.2026; Schnitt ≈ 55–65 s, 07:34-Clip eher 45–55 s)**, Lautheit ≈ −14 LUFS.
- Längere Videos brauchen mehr Inhalt, nicht mehr Füllwörter: 2–3 zusätzliche belegte Fakten/Wendungen (Ursprung des Mythos, überraschendes Detail, Alltagstipp), alle 3–5 s ein neuer Bildreiz, nach ~25 s ein zweiter Open Loop („Und jetzt wird’s richtig verrückt …“), damit die Watchtime hält.
- **Hook in den ersten 1,5 s:** große Frage/Behauptung sofort als Text im Bild, ohne Ton verständlich (z. B. „7 JAHRE IM MAGEN?“). Erster gesprochener Satz beginnt bevorzugt mit „Stimmt das?“ oder einer überraschenden Frage.
- Open Loop („Aber was passiert wirklich?“), dann Auflösung, dann Urteil-Stempel (**MYTHOS** rot / **FAKT** grün / **JEIN** orange) bzw. bei Alltagsfragen die Antwort-Enthüllung.
- CTA am Ende: Kommentar-Frage, abwechselnd mit „Folgen für mehr“, „Teil das mit jemandem, der das glaubt“, „Speicher dir das“.
- Untertitel Wort für Wort (oben, y≈330), Schlüsselwörter gelb hinterlegt.
- Szenen 2,5–5 s, weiche Übergänge, Szenen-Hintergründe wechseln (Navy / Pink / Plum …). **Kein Video sieht aus wie das davor:** Hintergrundfarbe der Hook-Szene, Hook-Typ und Hauptfigur rotieren.
- Figuren-Bausteine: Mensch mit Röntgen-Ansicht (`person(..., xray=1)` inkl. Verdauungsweg), Mama/Kind/Mann, Kaugummi-Maskottchen `gum_ball` (kann als wiederkehrender Kanal-Charakter mit anderen Farben genutzt werden), Kalender, Toilette, Chips, Stempel, Sprechblasen. Neue Objekte als Funktionen in `pipeline/` ergänzen, damit spätere Videos sie wiederverwenden.

## Skript-Stil
- Locker, du-Form, kurze Sätze, keine KI-Floskeln („Tauchen wir ein“, „Faszinierend!“ etc. verboten).
- **750–1.300 Zeichen pro Video** (bei Tempo 1,12 ≈ 16 Zeichen/s Sprechzeit + Pausen), 07:34-Clip eher 750–900. ElevenLabs-Kontingent wird mit robrun_de geteilt: vor jedem Lauf `python3 pipeline/quota.py`; reicht es nicht für 3 Videos, lieber kürzer (aber ≥ 45 s) als ein Video weniger. Zahlen ausschreiben, wenn sie gesprochen werden.
- ElevenLabs: Stimme **Jonas** (`GpMEuRGYD0oLjmn4ptQZ`), Modell `eleven_v3`, Endpunkt with-timestamps. Abo: **Creator, ≈138.700 Credits/Monat**, geteilt mit robrun_de. `tts.py` prüft vor jeder Vertonung per `pipeline/quota.py` den Rest, warnt unter 15 % per Telegram und stoppt, wenn es nicht reicht. Stand jederzeit: `python3 pipeline/quota.py`.
- **Sprechtempo (Betreiber, 30.11.2026): etwas schneller.** `tts.py` beschleunigt jede neue Vertonung automatisch um 12 % (`TEMPO = 1.12`, per `pipeline/tempo.py`, Tonhöhe bleibt). Nicht weiter erhöhen, ohne dass der Betreiber es will; pro Video nur bei Bedarf `"tempo"` in script.json setzen (z. B. 1.04 bei `ernst`).
- **Stimmlage immer ans Thema anpassen** (Nutzerwunsch, verbindlich). In `script.json` ein `"mood"` setzen (`tts.py` passt Stabilität/Tempo an) und die Audio-Tags pro Segment passend wählen:
  - `energisch` (Standard, überraschende Mythen, Fun Facts): `[excited]` am Hook/Urteil, `[curious]` beim Open Loop.
  - `verspielt` (lustige/eklige Alltagsthemen, Toilette, Pupsen, Tiere): `[mischievously]`, `[laughs]` kurz an einer Pointe.
  - `ernst` (Gesundheit, Sicherheit, Warnungen, Kinder): ruhiger, `[serious]`, keine Lacher; Urteil klar, nicht albern.
  - `geheimnisvoll` (Rätsel, „warum weiß das keiner?“, Geschichte): `[whispers]` im Hook, `[curious]`, Spannung bis zur Auflösung.
  - `gemuetlich` (Winter, Essen, Schlaf, Wohlfühlthemen): warm, `[warmly]`, etwas langsamer.
  - Innerhalb eines Videos darf die Stimmlage wechseln (z. B. Hook energisch, Warnung ernst). Tags sparsam: höchstens ein Tag pro Segment.
  - Auch Musik-Prompt und Hintergrundfarben passen zur Stimmung (ernst → ruhigere Musik, verspielt → bouncy).

## Caption & Hashtags
- Thema/Schlüsselwort in den ersten 50 Zeichen, 1 Kommentar-Frage, 1–2 Emojis.
- 5–8 Hashtags, immer `#stimmtdas`, dazu passend aus: `#mythos #fakten #wusstestdu #alltagswissen #lernenmittiktok #funfacts #faktencheck` + 1–2 themenspezifische.

## Ordner
- `pipeline/` – Engine: `anim.py` (Grundformen, Text, Chips, Stempel, Untertitel, Render), `body.py` (Menschen, Organe, Requisiten), `tts.py`, `mix.py`, `telegram.py`, `render.sh`.
- `videos/NNN-slug/` – `script.json`, `scenes.py`, `timing.json`, `vo.mp3`, `music.mp3`, `video.mp4` (final), `meta.json` (Datum, Uhrzeit, Caption, Status).
- `knowledge/facts.md` – belegte Fakten. `plan/plan.md` – Wochenpläne + Themen-Backlog. `plan/approvals.json`, `plan/posted.json`, `plan/feedback.md`, `plan/telegram_state.json`.

## Produktion eines Videos
1. Thema aus `plan/plan.md` nehmen, recherchieren (WebSearch, mind. 2 Quellen), in `knowledge/facts.md` eintragen.
2. `videos/NNN-slug/script.json` schreiben (Segmente mit `scene`-Namen).
3. `ELEVENLABS_API_KEY=… python3 pipeline/tts.py videos/NNN-slug` → `vo.mp3`, `timing.json`.
   **Fehlt `ELEVENLABS_API_KEY` (Betreiber, 08.12.2026): nicht abbrechen**, sondern über den ElevenLabs-Connector vertonen (creative_generate_speech, Jonas `GpMEuRGYD0oLjmn4ptQZ`, eleven_v3, 1 Take → MP3 laden; creative_transcribe_audio → words.json laden; dann `python3 pipeline/tts_connector.py videos/NNN-slug vo_raw.mp3 words.json`). Achtung: Am Connector hängt ein Gratis-Konto (10.000 Zeichen/Monat) – Rest vorher mit account_get_usage prüfen.
4. `scenes.py` schreiben (Vorlage: `videos/001-kaugummi/scenes.py`), Szenen an Wortzeiten koppeln (`rel("wort", "szene")`).
5. Musik & Sounds: **keine neue Musik erzeugen** – `pipeline/mix.py` nimmt automatisch einen passenden Track aus `assets/music/` (nach `mood`, abwechselnd) oder den in `script.json` unter `"musik"` genannten (Liste: `assets/music/index.json`). Soundeffekte aus `assets/sfx/` (Liste mit Tags: `assets/sfx/index.json`), in `scenes.py` über `sfx_events()` als `(zeit, "name")` setzen – z. B. `ding_richtig` bei FAKT, `buzzer_falsch` bei MYTHOS, `whoosh_1..3` bei Szenenwechseln, `pop_1` bei Chips, `stempel` beim Urteil, passende Körper-/Alltagsgeräusche. Sparsam: 6–12 Effekte pro Video. Neue Musik/Sounds nur erzeugen, wenn wirklich etwas fehlt, und dann in die Bibliothek + index.json aufnehmen.
6. `bash pipeline/render.sh videos/NNN-slug` → `video.mp4`.
7. **QC:** Kontaktabzug (`ffmpeg … fps=1.5,tile`) ansehen: Hook-Text ab Frame 0 sichtbar, nichts abgeschnitten/überlappt, Untertitel lesbar, Fakten stimmen mit `facts.md`. Lautheit prüfen (−14 LUFS ± 1).
8. `meta.json` anlegen, committen, pushen (`git -c push.negotiate=true push`), Raw-Link `https://raw.githubusercontent.com/RobRunDE/alltagsmythen-videos/main/videos/NNN-slug/video.mp4` prüfen (HTTP 200).

## Upload (ohne Freigabe)
- Der Betreiber hat am 28.11.2026 entschieden: **keine Freigabe**. `approval.required` ist false. Jedes Video, das die QC besteht, wird direkt eingeplant.
- Einplanen: Buffer `create_post` auf Kanal `6b09e2268541f09ecbc72994` (vorher per `list_channels` bestätigen; Organisation `6b0556fca46aa1f543e2ac00`), `mode: customScheduled`, `dueAt` = Termin mit Offset Europe/Berlin, Video = Raw-Link, Caption aus `meta.json`, `metadata.tiktok.isAiGenerated: true`. Vorher Queue prüfen (kein zweiter Post zur selben Zeit). Danach `meta.json.status = "scheduled"` + `buffer_post_id`, `plan/posted.json` ergänzen, committen, pushen.
- Weil niemand mehr gegenprüft, ist die QC Pflicht: Fakten gegen `facts.md`, Kontaktabzug ansehen, Lautheit messen. Ein Video, das die QC nicht besteht oder unbelegte Aussagen enthält, wird **nicht** hochgeladen – dann kurz melden, warum (Telegram, sonst SendUserMessage).
- Nach jedem Lauf eine kurze Info per `python3 pipeline/telegram.py msg` (was eingeplant ist, Uhrzeiten). Feedback, das der Betreiber per Telegram schreibt, gilt weiter: `python3 pipeline/telegram.py poll` am **Ende** jedes Laufs (siehe Regel 0), Texte in `plan/feedback.md` übernehmen.

## Posting-Meldung
- Für jedes veröffentlichte Video (beide Kanäle) kommt eine Telegram-Nachricht mit Titel, Dauer und TikTok-Link: geplante Aufgabe „Posting-Meldung“ (täglich 08:14, 13:14, 16:14, 18:14, 19:14, 21:14) → `pipeline/notify_posted.py`, Stand in `plan/notified.json`. stimmtdas-Meldungen über den Mythen-Bot, robrun-Meldungen über den RobRun-Bot (`TELEGRAM_BOT_TOKEN`/`TELEGRAM_CHAT_ID`), sonst ebenfalls über den Mythen-Bot.

## Upload-Check (seit 30.11.2026)
- Ca. 15 Min nach jeder Posting-Zeit prüfen zwei geplante Aufgaben („Upload-Check stimmtdas morgens/mittags“ 07:49 · 12:49, „abends“ 19:18 – Fenster jeweils 4 h, deckt Sonderslots ab) NUR @stimmtdas_de (robrun_de prüft sein eigener Chat): Status sent, TikTok-Link, Dauer, Caption, KI-Kennzeichnung. Fehler werden selbst behoben (neu pushen/kodieren, einmal neu senden – nie doppelt), Protokoll in `plan/upload_checks.json`, Bericht per SendUserMessage (keine Telegram-Nachrichten in diesem Lauf).

## Wochen-Ablauf (geplante Aufgaben)
- **Täglich 09:13** Produktionslauf: die 3 Videos für **morgen** (07:34, 12:33, 19:03) planen, recherchieren, produzieren, QC, direkt in Buffer einplanen; plan/plan.md und Backlog pflegen (immer ≥ 30 belegbare Ideen, nichts doppelt). Lieber ein Video weniger als ein unbelegtes – dann per Telegram melden.
- **Mi + Sa 20:41** Statistik-Bericht per Telegram (Buffer `get_aggregated_post_metrics` + Top/Flop, 2–3 konkrete Learnings → `plan/feedback.md`).
