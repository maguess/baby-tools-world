# Baby-Tools-World

This repository contains the source code of the 'Baby-Tools-World' which is a simple full stack shop application
written in Python using Django 6. The shop is designed to sell baby tools and accessories. It is a simple shop
application that allows users to browse and purchase baby tools and accessories, and provides a basic user
authentication system. The project was developed for educational purposes.

> [!NOTE]
> This project assumes you already know the Python programming language

## Table of contents

- [Prerequisites](#prerequisites)
- [Quickstart](#quickstart)
- [Project structure](#project-structure)
  - [Apps Overview](#apps-overview)
- [Usage](#usage)
  - [Introduction](#introduction)
  - [Configuration](#configuration)
  - [Running the linting tools](#running-the-linting-tools)
    - [When to run this](#when-to-run-this)
  - [Testing](#testing)
    - [Running tests](#running-tests)
  - [Running with a WSGI Server](#running-with-a-wsgi-server)
  - [Seeding the application with data](#seeding-the-application-with-data)
  - [Containerization](#containerization)
    - [Build an image](#build-an-image)
    - [Run a container](#run-a-container)

## Prerequisites

In order to seamlessly interact with the repository and the software it contains you need to following tools
preinstalled:

- [Git](https://git-scm.com/) 2.56.1 or higher
- ssh and preinstalled virtuell machine in order to host the application on it
- [Python](https://github.com/python/cpython) Interpreter 3.13 or higher
- [pip](https://github.com/pypa/pip) (a package manager) 26.3 or higher
- OCI-Compliant Container Engine (e.g. podman, [docker-desktop](https://docs.docker.com/desktop/), etc.)
- Editor/IDE of your choice (VSC, PyCharm, [IntelliJ](https://github.com/JetBrains/intellij-community) etc...)

## Quickstart

back to [top](#table-of-contents)

In order to quickly get started with the project follow these steps:

1 Clone the repository:

```bash
# SSH-method-> based on pre-shared keypair between your local-machine and the gitHub-repository 
git clone git@github.com:maguess/baby-tools-world.git

# HTTPS-method-> based on your user-account(username and password)
git clone https://github.com/maguess/baby-tools-world.git

# navigate into the created directory
cd baby-tools-world
```

> [!CAUTION]
> Don't share any credentials or sensitive data to public repository.
> You should add sensitive files to your **.gitignore** in order to be ignored.

2 Create a virtual environment and activate it:

```bash
# when using MacOS/Linux:
python -m venv my-env
./my-venv/bin/activate

# when using Windows:
python -m venv my-env
.\my-venv\Scripts\activate
```

3 Install the project dependencies

```bash
pip install -r requirements.txt
```

4 Configure required application environment variables by coping the `example.env` to a new `.env`

```bash
cp example.env .env
```

5 Go to the `src` directory via `cd src`and prepare the database (create and apply migrations)

```bash
#navigate into src
cd src
python manage.py makemigrations
python manage.py migrate
```

6 Start the application

```bash
python manage.py runserver
```

7 Verify the application and open the url `http://localhost:8000` in your browser.  

8 Create a superuser by running

```bash
python manage.py createsuperuser
# set username, then email address, then password and confirm
# visit the `http://localhost:8000/admin/login/?next=/admin/` to login with your created super user
```

## Project structure

back to [top](#table-of-contents)

Essential files and directories

```bash
baby-tool-world
├───.github
├───.gitlab
├───.idea
├───my-env
    ├───Scripts
        ├───activate
├───.src
      ├───btw_app
      ├───products  
      ├───static.imgs  
      ├───templates 
      ├───users
              ├───templates
              ├───migrations
              ├───views.py
              ├───models.py
              ├───test.py
              .............      
      ├───.env 
      ├───db.sqlite3
      ├───manage.py
 ................
├───Dockerfile <-- the container file to run
├───README.md  
├───requirements.txt 

- `.gitlab`: GitLab specific project files (should not be included in git-repo)
- `.github`: GitHub specific project files (should not be  included in git-repo)
- `.idea`  : The IDE specific settings (should not be  included in git-repo)
-  `my-env`: The isolated virtual environment 
-  `src`: application source code, containing the django project (products, templates, users and tests), apps and 
    other files
-  `requirements.txt`: the project dependencies  
```

### Apps Overview

back to [top](#table-of-contents)

The project is modularized into several apps and folders:

- `products-app`: Manages product listings and categories (Front-and Backend)
- `users-app`: Handles user authentication and registration (Front-and Backend)
- `templates-folder`: Manages the dashboard and footer
- `btw_app-app`: handles routing, some logs, database settings for python etc...

Each app has its own `models.py`, `views.py`, `urls.py`, and `admin.py` files to encapsulate its functionality.

## Usage

In this section you can read about the project a bit more in detail.

### Introduction

back to [top](#table-of-contents)

The shop features a GUI implemented using Jinja2. The database is managed via Django and persists data in an SQLite3
file. The shop offers a range of products for babies, organized into categories, products, comments, and tags.
Additionally, it includes a user management system.

### Configuration

back to [top](#table-of-contents)

To configure the project, follow these steps:

1 Copy the example environment file to the src directory:

```bash
cp example.env src/.env
```

> [!CAUTION]
> Please copy the `.env` file besides the manage.py file. Both should reside in the src dir.
> The `.env` file and other files in case they contain sensitive data should never be commited into your repository.

2 Open the `.env` and adapt the following environment variables:

- Add your vm ip-address to the ALLOWED_HOSTS=127.0.0.1,localhost,0.0.0.0, <`XXX, XXX, XXX, XXX`>
- Set  your name to AUTHOR=<`your name`>
- Set, in case you work on test-system the DEBUG=<`true`>, else to <`false`> in production

Optional and only if you wish to install superuser in the container:

- Add a set a superuser DJANGO_SUPERUSER_USERNAME=<`your superuser`>
- Add a set a superuser password DJANGO_SUPERUSER_PASSWORD=<`your superuser password`>

### Running the linting tools

back to [top](#table-of-contents)

> [!tip]
> In order to run the routines below the required packages must be installed
> (done after running `pip install -r requirements.txt`).
> If you are using a virtual environment this also needs to be activated.

To run code-quality checks that check the code-style and formatting you can run the following commands in your terminal:

```bash
# to format the python code
black .
# to apply correct sorting for imports
isort .
```

#### When to run this

You should check the code-style before pushing the commits to the remote repository.
In case you forgot it and somehow violated a rule, the CI workflow will fail -> run linting, add changes, commit
, push -> see if pipeline passes

> [!TIP]
> If a CI workflow fails, you should check the logs to find out where the workflow failed and what was the reason
for this failure.

### Testing

back to [top](#table-of-contents)

This project contains tests for the corresponding apps in the respective packages.
Tests in Django can either be located in a `tests.py` file within a django-app, or you could also have a module
named `tests` (essentially a folder with an `__init__.py` file).

> [!TIP]
> The django testrunner will by default discover tests by finding all Python files that contain the word
>`test` in their name, e.g. `test.py`, `test_model.py`, or similar.

#### Running tests

To run the tests with the `django testrunner` you can use the following command:

- `python manage.py test`, you need to run this in the folder where `manage.py` lives -> `src`

For more information about testing, refer to the testing documentation in this repository,
see [testing documentation](./docs/testing.md)

### Running with a WSGI Server

back to [top](#table-of-contents)

**WSGI** (Web Server Gateway Interface) is a specification that defines a standard interface between web servers
and Python web applications or frameworks.
It acts as a bridge, allowing web servers to communicate with Python applications in a consistent manner.

In Django deployments, WSGI is used to serve the application in a production environment.
It enables the web server (e.g., Gunicorn, uWSGI, or Apache with mod_wsgi) to forward
requests to the Django application and return responses to the client. This ensures that
the application can handle HTTP requests efficiently and reliably in a scalable setup.

> `gunicorn` and `waitress` are similar tools and can be used for the same purpose,
> but sometimes running `gunicorn` on windows results in problems that can be circumvented by using `waitress` instead.
>
> See the following [quote](https://docs.gunicorn.org/en/stable/index.html) from the official gunicorn website:
> Gunicorn ‘Green Unicorn’ is a Python WSGI HTTP Server for UNIX.

For more information about WSGI and its configuration, see the [wsgi documentation](./docs/wsgi.md).

### Seeding the application with data

back to [top](#table-of-contents)

This section will guide you through the process of providing an initial seed to the application.

To initially seed the application you can run the management command `seed_db` to fill the database with some
categories and testing products.

In order to run that command go into the directory, where your `manage.py` file is stored and run the following command:

```bash
python manage.py seed_db
```

### Containerization

back to [top](#table-of-contents)

This section should give a brief overview about the containerization of the django app.

> [!NOTE]
> This guide assumes you are using the docker engine, docker desktop, or anything similar.
> For other tools that are compliant with the OCI spec the commands will be slightly different, but more or less
> the same.

#### Build an image

You can build the container image by running the following command in your terminal:

```bash
# use -t to provide a tag together with the image name
# -> baby-tools-world is the image name, 'local' is the tag, --no-cache is essential to reload and rebuild to guarantee
# -> tge changes made in the .env file
  
docker build --no-cache -t baby-tools-world:local .
```

#### Run a container

Only if you wish to start the container based on the image with a superuser creation then add following commands to the
`entrypoint.sh`:

```bash
python manage.py seed_db
echo 'creating superuser'
python manage.py createsuperuser --noinput
echo "created"
```

**Else use anyway** the following command in your terminal to build the image:

```bash
docker run --rm -it -p 8000:8000 baby-tools-world:local
```

In order to overwrite predefined environment configuration in the app, you can specify an `.env` file by adding the
option to the command like below:

```bash
docker run --rm -it --name baby-tools-world -p 8000:8000 baby-tools-world:local
```
