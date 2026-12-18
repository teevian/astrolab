from book import *
import importlib
for part in (sys.argv[3:] or ['structure','observed','more','validation','radial_pages']):
    importlib.import_module(part)
end()
print([i['page'] for i in index])

