# CT127 Programming for Data Analysis

This codespace holds the Python environment for the module. This will be updated constantly, please check for latest updates.

## Repository contents

| Item | What it is |
| --- | --- |
| `pyproject.toml` | The list of Python packages this codespace uses |
| `uv.lock` | The exact versions that were installed from that list |
| `submissions/` | Homework you hand in. Lab work stays outside this folder |

Run the following commands in the terminal:

```bash
source .venv/bin/activate  # activates env in the terminal
uv pip list                # lists installed packages
```

## Notebooks

Open a `.ipynb` file. If it asks for a kernel, choose **Select Kernel**, then the `.venv` environment. Run a cell with Shift+Enter.

## Python packages

All packages in the environment are managed by `uv` and installed in `.venv`.

To add a package, run:

```bash
uv add <name>
```

The `uv` manager updates both `pyproject.toml` and `uv.lock` files and installs it. Then restart the notebook kernel to reflect changes.

See `uv` [documentation](https://docs.astral.sh/uv/guides/projects/).

## Start with your own repository

Create your own repository from this template before you start. Your work is saved there, and you use it to get new weeks.

1. On the template's GitHub page, click **Use this template**, then **Create a new repository**.
2. Choose the owner, enter a repository name and click **Create repository from template**.
3. Open your new repository, click **Code**, then copy the address under **HTTPS**.
4. In a terminal on your computer, clone it:

   ```bash
   git clone <address you copied>
   ```

5. Open the cloned folder in VS Code.

Commit and push your work to this repository as normal.

## Set up on your computer

Do this after you clone your repository. If you open the project in a dev container (see "Week 3 database" below), skip steps 1 and 2: the container does them for you.

### 1. Install uv

`uv` installs Python packages and creates the project's environment.

On macOS or Linux, run this in a terminal:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

On Windows, run this in PowerShell:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close the terminal and open a new one, then check that it worked:

```bash
uv --version
```

It prints a version number. See the `uv` [installation guide](https://docs.astral.sh/uv/getting-started/installation/) for other ways to install it.

### 2. Create the environment

Open a terminal at the project's top folder and run:

```bash
uv sync
```

This reads two files and creates the `.venv` folder:

| File | What it does |
| --- | --- |
| `pyproject.toml` | Lists the packages the project needs |
| `uv.lock` | Records the exact version of every package, so everyone gets the same ones |

`uv sync` installs those versions into `.venv`. It also downloads Python 3.12 if your computer does not have it. Then activate the environment in the terminal:

```bash
source .venv/bin/activate      # macOS and Linux
.venv\Scripts\activate         # Windows
```

In a notebook, choose **Select Kernel**, then the `.venv` environment.

Run `uv sync` again whenever `pyproject.toml` or `uv.lock` changes, for example after `uv add` or after you pull a new version of those files. Do not edit `uv.lock` by hand: `uv` rewrites it for you.

### 3. Week 3 database (optional)

Week 3 saves data into a PostgreSQL database. The database is a program that must be running, and the code finds it through configurations (`PGHOST`, `PGUSER` and others) that are part of the dev container. On your own computer, `python pipeline.py` with raise `KeyError: 'PGHOST'` or a connection error.

Locally, you will need to run the project in a dev container, starting both Python and the database together.

1. Install [Docker Desktop](https://www.docker.com/products/docker-desktop/). On Windows, accept the prompt to enable WSL 2 if Docker Desktop shows one.
2. Open Docker Desktop and wait until it says it is running.
3. In VS Code, open **Extensions**, search for **Dev Containers** (by Microsoft) and click **Install**.
4. Open your project folder in VS Code.
5. Open the Command Palette (Ctrl+Shift+P, or Cmd+Shift+P on a Mac) and run **Dev Containers: Reopen in Container**.
6. The first time may take several minutes while Docker downloads the images and `uv sync` runs.

Once the container is fired up, run the week 3 commands in the terminal. To leave, run **Dev Containers: Reopen Folder Locally**. Your files are the same in both places.

## Submitting homework

Save each homework notebook in the `submissions/` folder of your own repository. Then commit and push it:

```bash
git add submissions/
git commit -m "homework 1"
git push
```

Lab work stays outside `submissions/`. Fetching new content does not change this folder.

## Fetching new content

New lab files will be added to the template each week. Your repository does not receive them by itself, so download them with the steps below.

1. Open a terminal at the project's top folder.
2. Add the template as a second remote. Do this once:

   ```bash
   git remote add upstream https://github.com/APU-General/ct127.git
   ```

3. Download the new week. Change `w4` to the week you need:

   ```bash
   git fetch upstream
   git checkout upstream/main -- content/w4
   ```

The folder appears in `content/`. Your other files are not changed.

If step 2 says `remote upstream already exists`, skip it and run step 3.

To refresh a week folder you already have, run the `git checkout` line again. It replaces the files in that folder with the current versions, so copy any work you want to keep first.
