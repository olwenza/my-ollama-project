# 🚀 Project Title

Ollama Project

# 📝 Overview

Use Ollama to setup and running a LLM models locally

# 🚀 Run Ollama on Desktop (Using MacOS)

1. Install Ollama LLM

```
brew install Ollama
```

2. Run the ollama service

```
brew services start ollama
```

3. Open browser and go to http://localhost:11434/ to confirm ollama is up

4. You can pull any LLM to run on ollam from https://ollama.com/search

5. Let's get the model(granite4:1b) to run.

```
ollama pull granite4:1b
ollama pull granite4:latest
```

6. Run the model

```
ollama run granite4:1b
```

7. An ollan shell will open and you should be able to ask it question

8. Quit the app

```
/exit
```

# 🚀 Run Ollama in Python

1. Create project folder

```
mkdir ollama-project
```

2. Open VSCode and create virtual environment (.venv can be name whatever you want) - It helps create project specific dependencies

```
cd allama-project
python3 -m venv .venv
```

3. Activate the virtual environment

```
source .venv/bin/activate
```

4. Create project's dependencies manager file 'pyproject.toml'

```
touch pyproject.toml
```

5. Add your dependencies to the file

```
dependencies = [
  "ollama",
  "requests",
  "beautifulsoup4",
  "python-dotenv",
]
```

6. Activate the env

```
source .venv/bin/activate
```

7. Install the packages. For dev environment use (python -m pip install -e .)

```
python -m pip install .
```

8. Add your code

9. Maker sure LLM service is running before running code (For Ollam)

```
brew services start ollama
```

10. Run your code

```
python [CODE_FILE.py]
```

11. Stop the LLM service when done

```
brew services stop ollama
```

12. Deactivate the virtual environment by typing

```
deactivate
```

# ⏬ Download

Use the follow git command to clone the project

```
git clone https://github.com/olwenza/my-ollama-project
```

# ✏️ Authors

Contributors names and contact info

Ivan Augustino
[@ivanaugustino](https://www.linkedin.com/in/ivanaugustino/)

# 📄 License

This project is licensed under the MIT License.
