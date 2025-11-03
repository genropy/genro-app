# Genro App

Base application framework for Genro - minimal and extensible.

## Overview

`genro-app` provides a lightweight base class for building Genro applications. It is intentionally minimal and does not impose dependencies on databases, APIs, or other infrastructure.

## Features

- **Minimal Dependencies**: Only depends on `genro-core`
- **Extensible**: Can be extended with databases, APIs, storage, etc.
- **Context Manager Support**: Use with `with` statement for automatic cleanup
- **Lifecycle Hooks**: Override `on_start()` and `on_close()` for custom logic

## Installation

```bash
pip install genro-app
```

## Usage

### Basic Application

```python
from genro_app import GenroApplication

class MyApp(GenroApplication):
    def __init__(self):
        super().__init__()
        print("My app initialized")

    def on_start(self):
        """Called when app starts."""
        print("App starting...")

    def on_close(self):
        """Called when app closes."""
        print("App closing...")

# Use as context manager
with MyApp() as app:
    # Your app logic here
    pass
```

### With Database Support

For applications that need database functionality, install `genro-db`:

```python
from genro_db import GenroMicroApplication  # Extends GenroApplication

class MyDbApp(GenroMicroApplication):
    def __init__(self):
        super().__init__()

        # Add database
        self.add_db('maindb', implementation='sqlite', path=':memory:')

        # Register tables
        maindb = self.db('maindb')
        maindb.add_table(MyTable)
        maindb.migrate()
```

## Architecture

`genro-app` is part of the Genro framework ecosystem:

- **genro-core**: Core utilities and enablers
- **genro-app**: Base application class (this package)
- **genro-db**: Database support (extends GenroApplication)
- **genro-api**: API/web framework support

## Development

```bash
# Install in development mode
pip install -e .[dev]

# Run tests
pytest

# Format code
black genro_app/
ruff check genro_app/
```

## License

MIT License - see LICENSE file for details.
