import sys
print(sys.executable)
print(sys.prefix)
print(sys.base_prefix)
print('\n'.join(sys.path))
try:
    import pydantic
    print('PYDANTIC_OK', pydantic.__version__)
except Exception as exc:
    print('PYDANTIC_ERR', repr(exc))
