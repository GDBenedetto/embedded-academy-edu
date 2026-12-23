.. _dev-git-and-version-control:

Git and Version Control
=======================

Version control records changes. It lets you compare versions, restore earlier
states, and collaborate with others. Git stores the history in a **repository**.
Each **commit** is a snapshot with a message describing the change.

Set up Git
----------

Run ``git --version``. If Git is missing or requires an update, use your
system package manager or follow the `official Git installation guide
<https://git-scm.com/install/>`_. Then check the version again.

Check Git settings at each configuration level:

.. code-block:: bash

   git config --global --list  # Settings for your user account
   git config --local --list   # Settings for the current repository
   git config --system --list  # System-wide settings

Set your name and email address once on each machine. Replace the example
values with your own:

.. code-block:: bash

   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"

Check and change the working directory
--------------------------------------

``pwd`` (*print working directory*) displays the current folder. If it is not
the project folder, change it with ``cd`` (*change directory*). Replace the
example path with the path to your project:

.. code-block:: bash

   pwd
   cd "$HOME/folder_1/folder_2"
   pwd

Whether the current folder matters depends on the command:

* ``git config --global --list`` works from any folder.
* ``git config --local --list`` and ``git status`` require a repository.
  They can also be run from a subdirectory of the repository.
* ``git init`` creates a repository in the current folder.

Run local Sphinx preview commands from the project root because they use
relative paths.

First commit
------------

For a new local project, run these commands in an empty folder:

.. code-block:: bash

   git init       # Initialize a new Git repository
                  # Run only if there is no repository yet.

   # Create or replace a README file if it already exists.
   printf '# Readme Title\n' > README.md
   git status              # Show what Git detects
   git add README.md       # Stage the file for the next commit
   # Alternatively: git add .   # Stage all changes
   # Alternatively: git add -A  # Also stage deleted files
   # Alternatively: git add -u  # Stage changes to existing files

   git diff --staged       # Review what the commit will contain
   git commit -m "Document the firmware project"
   git log --oneline       # Display the commit history

The **working directory** contains your edited files. The **staging area**
contains changes prepared for the next commit. If you edit a staged file again,
run ``git add`` again to stage the new changes.

Branches and remotes
--------------------

A **branch** lets you make a change without modifying the main branch.
A **remote** is another copy of the repository, often hosted online.

Daily end-to-end workflow
-------------------------

For an existing project, run ``git clone <repository-url>`` once with the
project URL, then open the cloned folder and continue using it.

.. code-block:: bash

   # 1. Download the repository
   git clone <repository-url>
   cd <repository>

   # 2. Create and switch to a new branch
   git pull --ff-only
   git switch -c NewBranch

   # 3. Make changes
   # Edit files ...

   # 4. Review changes
   git status
   git diff

   # 5. Stage changes
   git add .

   # 6. Store them locally
   git commit -m "Describe changes"

   # 7. Upload the branch to GitHub or GitLab
   git push -u origin NewBranch
   # Optional
   git branch  # Lists all local branches. An asterisk (*) marks your active branch.

   # 8. Switch to the main branch
   git switch main

   # 9. Update the main branch
   git pull origin main

   # 10. Integrate the work branch
   git merge NewBranch

   # 11. Upload the updated main branch
   git push origin main

   # 12. Return to the work branch
   git switch NewBranch

   # 13. Incorporate main into the work branch
   git merge main

   # 14. Continue working and upload changes
   git add .
   git commit -m "Describe next changes"
   git push
