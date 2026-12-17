from book import *
import importlib
for part in (sys.argv[3:] or ['structure','observed','acoustics','separations','rotating','testing','sensitivity']):
    importlib.import_module(part)
end()
print([i['page'] for i in index])

