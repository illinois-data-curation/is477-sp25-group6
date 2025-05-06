# sitecustomize.py  – auto-imported by Python if present on sys.path
import importlib, os
try:
    import setuptools  # ensures distutils is available
except ModuleNotFoundError:
    pass
# Explicitly register alias if still missing
if "distutils" not in sys.modules:
    try:
        distutils = importlib.import_module("setuptools._distutils")
        import sys; sys.modules["distutils"] = distutils
    except ModuleNotFoundError:
        pass
