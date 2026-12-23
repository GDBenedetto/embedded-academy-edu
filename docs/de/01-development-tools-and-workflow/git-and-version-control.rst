Git und Versionsverwaltung
==========================

Eine Versionsverwaltung zeichnet Änderungen auf. So kannst du Versionen
vergleichen, frühere Arbeitsstände wiederherstellen und mit anderen
zusammenarbeiten. Git speichert den Verlauf in einem **Repository**. Jeder
**Commit** ist eine Momentaufnahme mit einer Nachricht zur Änderung.

Git einrichten
--------------

Führe ``git --version`` aus. Wenn Git fehlt oder ein Update braucht, nutze
die Paketverwaltung deines Systems oder folge der `offiziellen
Git-Installationsanleitung <https://git-scm.com/install/>`_. Prüfe danach
erneut die Version.

So prüfst du die Git-Einstellungen auf den verschiedenen Ebenen:

.. code-block:: bash

   git config --global --list  # Einstellungen für dein Benutzerkonto
   git config --local --list   # Einstellungen des aktuellen Repositorys
   git config --system --list  # Systemweite Einstellungen

Setze auf jedem Rechner einmal deinen Namen und deine E-Mail-Adresse für
Commits. Ersetze die Beispieldaten durch deine eigenen:

.. code-block:: bash

   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"

Arbeitsverzeichnis prüfen und wechseln
--------------------------------------

``pwd`` (*print working directory*) zeigt dir den aktuellen Ordner an.
Wenn du im falschen Ordner bist, wechsle mit ``cd`` (*change directory*).
Ersetze den Beispielpfad durch den Pfad zu deinem Projekt:

.. code-block:: bash

   pwd
   cd "$HOME/folder_1/folder_2"
   pwd

Ob der aktuelle Ordner eine Rolle spielt, hängt vom Befehl ab:

* ``git config --global --list`` funktioniert in jedem Ordner.
* ``git config --local --list`` und ``git status`` brauchen ein Repository.
  Du kannst beide auch aus einem Unterordner des Repositorys ausführen.
* ``git init`` erstellt ein Repository im aktuellen Ordner.

Starte den lokalen Sphinx-Vorschaubefehl aus dem Stammordner des Projekts,
weil er relative Pfade verwendet.

Erster Commit
-------------

Führe für ein neues lokales Projekt diese Befehle in einem leeren Ordner aus:

.. code-block:: bash

   git init       # Neues Git-Repository initialisieren
                  # Nur ausführen, falls noch kein Repository existiert.

   # README-Datei erstellen oder überschreiben, falls sie bereits vorhanden ist.
   # Den Inhalt der README-Datei festlegen.
   printf '# Readme Title\n' > README.md
   git status              # Anzeigen, was Git erkennt
   git add README.md       # Datei für den nächsten Commit vormerken
   # Alternativ: git add .   # Alle Änderungen für den nächsten Commit vormerken
   # Alternativ: git add -A  # Alle Änderungen einschließlich gelöschter Dateien vormerken
   # Alternativ: git add -u  # Änderungen an vorhandenen Dateien vormerken

   git diff --staged       # Prüfen, was der Commit enthalten wird
   git commit -m "Document the firmware project"
   git log --oneline       # Commit-Verlauf anzeigen

Im **Arbeitsverzeichnis** bearbeitest du die Dateien. Die **Staging Area**
enthält die für den nächsten Commit vorgemerkten Änderungen. Wenn du eine
Datei danach weiter bearbeitest, führe erneut ``git add`` aus, um die neuen
Änderungen zu übernehmen.

[*] Die Staging Area enthält Änderungen, die du mit ``git add`` für den
nächsten Commit vorgemerkt, aber noch nicht endgültig gespeichert (committed)
hast.

Branches und Remotes
--------------------

Auf einem **Branch** kannst du eine Änderung vornehmen, ohne den Hauptbranch
zu verändern.
Ein **Remote** ist eine andere Kopie des Repositorys, die oft online liegt.

Täglicher Arbeitsablauf (End-2-End-Workflow)
--------------------------------------------

Führe bei einem vorhandenen Projekt einmal ``git clone <repository-url>``
mit der Projekt-URL aus und öffne den geklonten Ordner. Verwende danach
denselben Ordner weiter.

.. code-block:: bash

   # 1. Repository herunterladen
   git clone <repository-url>
   cd <repository>

   # 2. Neuen Branch erstellen und wechseln
   git pull --ff-only # Änderungen vom Remote-Repository in den aktuellen Branch übernehmen
   git switch -c NewBranch

   # 3. Änderungen durchführen
   # Dateien bearbeiten ...

   # 4. Änderungen überprüfen
   git status      # Ungestagte (nicht vorgemerkte) Änderungen prüfen
   git diff        # Ungestagte Änderungen im Detail prüfen

   # 5. Änderungen für den Commit vorbereiten
   git add .      # Alle Änderungen für den nächsten Commit vormerken

   # 6. Änderungen lokal speichern
   git commit -m "Describe changes"  # Änderungen lokal speichern

   # 7. Branch auf GitHub/GitLab hochladen
   git push -u origin NewBranch  # Neuen Branch auf das Remote-Repository hochladen und als Upstream verknüpfen

   # 8. Zum Hauptbranch wechseln
   git switch main  # Auf den Hauptbranch wechseln

   # 9. Hauptbranch aktualisieren
   git pull origin main  # Hauptbranch vom Remote-Repository aktualisieren

   # 10. NewBranch in den Hauptbranch integrieren
   git merge NewBranch  # Änderungen vom Arbeitsbranch in den Hauptbranch integrieren

   # 11. Aktualisierten Hauptbranch hochladen
   git push origin main  # Aktualisierten Hauptbranch auf das Remote-Repository hochladen

   # 12. Zurück zum Arbeitsbranch wechseln
   git switch NewBranch  # Zurück zum Arbeitsbranch wechseln

   # 13. Änderungen aus dem Hauptbranch in den Arbeitsbranch übernehmen
   git merge main  # Änderungen vom Hauptbranch in den Arbeitsbranch übernehmen

   # 14. Weiterarbeiten und Änderungen hochladen
   git add .      # Änderungen für den nächsten Commit vormerken
   git commit -m "Describe next changes"  # Änderungen lokal speichern
   git push      # Änderungen auf das Remote-Repository hochladen
