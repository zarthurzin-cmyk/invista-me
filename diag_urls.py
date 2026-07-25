import importlib
import sys
from django.urls import get_resolver

print('cwd:', __import__('os').getcwd())
resolver = get_resolver()
mod = resolver.urlconf_module
print('urlconf module:', mod)
print('file:', getattr(mod, '__file__', None))
print('urlpatterns length:', len(getattr(mod, 'urlpatterns', [])))
for i,p in enumerate(getattr(mod,'urlpatterns', [])):
    print(i, type(p), repr(p), getattr(p,'name', None), str(p.pattern))

# Try to import views module referenced in urls
try:
    import invista_me.views as v
    print('invista_me.views loaded:', v)
except Exception as e:
    print('error loading invista_me.views:', e)

print('\nsys.path preview:')
for p in sys.path[:5]:
    print('-', p)
