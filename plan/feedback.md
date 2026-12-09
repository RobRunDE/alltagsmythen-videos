# Feedback & Learnings

- 27.11.2026 (Nutzer): Stil von Video 001 v2 ist super – Röntgen-Mensch, Maskottchen, motivierte schnelle Stimme (eleven_v3, speed 1.15) beibehalten. Darstellungen hochwertig und anschaulich (z. B. Weg durch den Körper zeigen).
- 27.11.2026 (Nutzer): Stimmlage muss zum Thema passen – mood in script.json setzen und Audio-Tags passend wählen (siehe CLAUDE.md „Skript-Stil“).

## Learnings aus Statistik
- 28.11.2026 (Bericht 1, sehr dünne Datenbasis, Views laut Buffer noch 0):
  - Kurzer 07:34-Clip hält am besten (Tastatur 27 s: Ø 16,4 s ≈ 60 %) → „Wusstest du?“-Clips bei 20–28 s halten, nicht länger.
  - Kaugummi (29 s) nur Ø 13,3 s ≈ 46 % → erste Teil-Auflösung/Bildwechsel vor Sekunde 12 setzen, Open Loop nicht zu lang ziehen.
  - Persönliche Gewohnheits-Mythen mit „Machst du das auch?“-Hook (Fingerknacken: Ø 20,2 s, längste absolute Watchtime) → mehr Körper-/Gewohnheits-Themen mit direkter du-Frage im Hook.
- 02.12.2026 (Bericht 2, 9 Posts, 2.039 Views, 145 Likes, 0 Kommentare):
  - Winter-Alltag zieht: Wärme über den Kopf (698 Views, 1 Share, Ø 11 s) und Brille beschlägt (63 Likes, 11 % ER) sind Top → im Dezember weiter saisonale Winter-/Kälte-/Weihnachts-Themen mit „kennst du das?“-Bezug.
  - Herkunfts-/Geschichts-Mythen schwächer: Karotten-Nachtsicht 582 Views, aber nur 2,4 % ER und Ø 7 s (20 %) → Geschichte erst nach dem Alltags-Hook bringen, Hook immer über den eigenen Körper/Alltag.
  - Ø-Watchtime nur 6–11 s (20–32 % der Länge), 0 Kommentare → in den ersten 3 s schon Bildwechsel + Teilantwort andeuten, zweiten Open Loop bei ~8 s statt ~25 s; Kommentar-CTA als Entweder-oder-Frage („Mütze: Team ja oder Team nein?“) statt offener Frage.
  - Seit 30.11. keine neuen Posts (Queue leer) → Reichweite der ersten Erfolge verpufft; Produktionslauf muss wieder liefern, Lieferung vor Länge.
- 09.12.2026 (Bericht 3, 13 Posts online, 30 T: 2.366 Views, 175 Likes, 0 Kommentare; Metriken-Stand 09.12. 09:15):
  - Winter-Körpererlebnisse bleiben das Zugpferd: Zunge am Laternenpfahl 254 Views in < 10 h, 8,7 % ER, Ø 10,1 s (bester Wert der neuen langen Videos) → weiter „hast du das als Kind auch …?“-Erlebnis-Hooks aus Winter/Kindheit (Frost, Schnee, Heizung, Weihnachtsmarkt).
  - Lange Videos (54–62 s) halten absolut nicht länger als die 30-s-Videos (Ø 7–10 s ≈ 13–19 %) → Hauptantwort-Teaser + erster Bildwechsel bis Sek. 5, Kernaussage spätestens bis Sek. 20, Zusatzfakten danach als Bonus; 07:34-Clips eher an die 45-s-Untergrenze.
  - Weiterhin 0 Kommentare bei 13 Posts trotz Entweder-oder-Caption → die Kommentar-Frage als großes Text-Overlay ins Video selbst (z. B. „TEAM A oder TEAM B? 👇“), schon ab ~60 % der Laufzeit statt erst im Schluss-CTA, weil kaum jemand das Ende sieht.


## 30.11.2026 (Betreiber, Chat)
- Videos ab jetzt 45 s bis 1:20 min (Schnitt ≈ 55–65 s). Ersetzt die Regel „Wusstest du?“-Clips bei 20–28 s halten“.
- Stimme 12 % schneller (tts.py TEMPO = 1.12).
