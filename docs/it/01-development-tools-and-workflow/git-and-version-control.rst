.. _dev-git-and-version-control:

Git e controllo di versione
===========================

Un sistema di controllo delle versioni registra le modifiche. Permette di
confrontare versioni, ripristinare stati precedenti e collaborare con altre
persone. Git conserva la cronologia in un **repository**. Ogni **commit** è
una fotografia dello stato del progetto accompagnata da un messaggio.

Configurare Git
---------------

Esegui ``git --version``. Se Git manca o deve essere aggiornato, usa il gestore
pacchetti del sistema oppure segui la `guida ufficiale all'installazione di Git
<https://git-scm.com/install/>`_. Controlla quindi di nuovo la versione.

Le impostazioni Git possono essere definite a diversi livelli:

.. code-block:: bash

   git config --global --list  # Impostazioni dell'utente
   git config --local --list   # Impostazioni del repository corrente
   git config --system --list  # Impostazioni di sistema

Imposta una volta per ogni computer nome e indirizzo email da usare nei commit:

.. code-block:: bash

   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"

Controllare e cambiare la directory di lavoro
---------------------------------------------

``pwd`` (*print working directory*) mostra la cartella corrente. Se non è la
cartella del progetto, cambiala con ``cd`` (*change directory*). Sostituisci
il percorso di esempio con quello del tuo progetto:

.. code-block:: bash

   pwd
   cd "$HOME/folder_1/folder_2"
   pwd

La directory corrente è rilevante in modi diversi per ogni comando:

* ``git config --global --list`` funziona da qualsiasi cartella.
* ``git config --local --list`` e ``git status`` richiedono un repository.
  Possono essere eseguiti anche da una sottocartella del repository.
* ``git init`` crea un repository nella cartella corrente.

Avvia i comandi di anteprima Sphinx locali dalla radice del progetto perché
usano percorsi relativi.

Primo commit
------------

Per un nuovo progetto locale, esegui questi comandi in una cartella vuota:

.. code-block:: bash

   git init       # Inizializza un nuovo repository Git
                  # Esegui solo se il repository non esiste già.

   printf '# Readme Title\n' > README.md
   git status              # Mostra cosa rileva Git
   git add README.md       # Prepara il file per il prossimo commit
   # Alternative: git add .   # Prepara tutte le modifiche
   # Alternative: git add -A  # Include anche i file eliminati
   # Alternative: git add -u  # Prepara le modifiche ai file esistenti

   git diff --staged       # Rivedi cosa conterrà il commit
   git commit -m "Document the firmware project"
   git log --oneline       # Mostra la cronologia dei commit

La **working directory** contiene i file modificati. La **staging area** contiene
le modifiche preparate per il prossimo commit. Se modifichi di nuovo un file già
preparato, esegui nuovamente ``git add`` per includere le nuove modifiche.

Branch e remote
---------------

Un **branch** permette di apportare una modifica senza cambiare il branch
principale. Un **remote** è un'altra copia del repository, spesso disponibile
online.

Flusso giornaliero end-to-end
-----------------------------

Per un progetto esistente, esegui una volta ``git clone <repository-url>`` con
l'URL del progetto, quindi apri la cartella clonata e continua a usarla:

.. code-block:: bash

   # 1. Scaricare il repository
   git clone <repository-url>
   cd <repository>

   # 2. Creare e selezionare un nuovo branch
   git pull --ff-only
   git switch -c NewBranch

   # 3. Apportare modifiche
   # Modificare i file ...

   # 4. Rivedere le modifiche
   git status
   git diff

   # 5. Preparare le modifiche
   git add .

   # 6. Salvarle localmente
   git commit -m "Describe changes"

   # 7. Caricare il branch su GitHub o GitLab
   git push -u origin NewBranch

   # 8. Tornare al branch principale
   git switch main

   # 9. Aggiornare il branch principale
   git pull origin main

   # 10. Integrare il branch di lavoro
   git merge NewBranch

   # 11. Caricare il branch principale aggiornato
   git push origin main

   # 12. Tornare al branch di lavoro
   git switch NewBranch

   # 13. Integrare main nel branch di lavoro
   git merge main

   # 14. Continuare a lavorare e caricare
   git add .
   git commit -m "Describe next changes"
   git push
