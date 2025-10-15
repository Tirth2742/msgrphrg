import inspect
import graphrag.config

# List all classes
classes = inspect.getmembers(graphrag.config, inspect.isclass)
for name, cls in classes:
    print(name)
    help(cls)

# List all functions
functions = inspect.getmembers(graphrag.config, inspect.isfunction)
for name, func in functions:
    print(name)
    help(func)
