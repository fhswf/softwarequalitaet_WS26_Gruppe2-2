#implementiert von: JYBS, TNSS, NOVE, RTRE

1. Wie viele Issues wurden insgesamt gefunden? Notieren Sie die Anzahl nach Typ (Bugs, Vulnerabilities, Code Smells).

Es gab insgesamt 22 Issues.

5 Vulnerabilities
8 Bugs
9 Code Smells

2. Welches Issue hat die höchste Severity (Blocker)? Was ist das Problem?

Sicherheitsrelevante Issues haben die höchste Severity, wie z.B. "Add password protection to this database."

Bei diesem Blocker fehlt für die DB ein Passwort, ein Angreifer kann somit Zugriff auf die Daten erhalten.


3. Suchen Sie ein Issue mit Severity "Critical". Lesen Sie "Why is this an issue?" - erklären Sie kurz, warum dies ein Problem ist.

"Enable server certificate validation on this SSL/TLS connection." - ein Angreifer kann einen unechten Server erstellen und so Legitimität vortäuschen, z.B. kann einem User vorgetäuscht werden mit dem Server seiner Bank zu kommunizieren.

Sonarqube-Projekt-URL: https://sonarqube.fh-swf.cloud/dashboard?id=SWQ26_G2_T1_SonarQube
Github-Repo-URL: https://github.com/fhswf/SWQ26_G2_T1_SonarQube

Hinweis: In der build.yml-Action tritt ein Fehler beim Quality-Gate auf.
Die Ursache hierfür konnte nicht identifiziert werden, die Issues im Code wurden aber alle behoben.