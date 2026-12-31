from .register_all import register_all


_DESIGN_NOTES = """
# plugin — The Meeting Point With the Extractor

## Purpose
The one function through which the extractor learns about stylesheets.

Plain imports, no `__all__`.

## Internal Components Registry

| Component      | Type     | Description                                                      |
| :------------- | :------- | :--------------------------------------------------------------- |
| `register_all` | Function | Registers the languages and profiles; the target of the entry point. |
"""
