import importlib, os
try:
    import setuptools  
except ModuleNotFoundError:
    pass
if "distutils" not in sys.modules:
    try:
        distutils = importlib.import_module("setuptools._distutils")
        import sys; sys.modules["distutils"] = distutils
    except ModuleNotFoundError:
        pass
