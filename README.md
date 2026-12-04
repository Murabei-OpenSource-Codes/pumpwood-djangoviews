# PumpWood Django Views

Assist creation of Django REST views using the Pumpwood pattern so
[pumpwood-communication](https://github.com/Murabei-OpenSource-Codes/pumpwood-communication)
can call standardized end-points from microservices and GUIs.

<p align="center" width="60%">
  <img src="static_doc/sitelogo-horizontal.png" /> <br>

  <a href="https://en.wikipedia.org/wiki/Cecropia">
    Pumpwood is a native Brazilian tree
  </a> which has a symbiotic relation with ants (Murabei)
</p>

## Objective and motivation

Shared Python library that implements Pumpwood REST view sets, routers,
and serializers for Django applications.

### Why this exists

Pumpwood services repeat the same CRUD, action, metadata, pivot, and
bulk-save conventions. This package centralizes those patterns so each
Django app only declares models, serializers, and view subclasses.

### How it is used

Add the package as a dependency, subclass ``PumpWoodRestService`` (or
``PumpWoodDataBaseRestService`` for data views), register view sets on
``PumpWoodRouter``, and include the generated URLs in the host project.
Clients consume the routes through ``PumpWoodMicroService`` in
``pumpwood-communication``.

### Scope

View sets, custom DRF fields, query helpers, and URL routers. Authentication,
deployment, and workers live in other Pumpwood packages.

## Documentation

For API reference, see the [generated doc
page](https://murabei-opensource-codes.github.io/pumpwood-djangoviews/pumpwood-djangoviews/src/pumpwood_djangoviews.html).

## Install

Requires Python 3.12+ and Django 5+ with Django REST framework.

From a built wheel (internal Murabei feed or local artifact):

```bash
pip install pumpwood-djangoviews
```

To build locally with Poetry (matches ``build.sh``):

```bash
poetry build
pip install dist/pumpwood_djangoviews-*.whl
```

## Quick start

Register one or more view sets and append router URLs:

```python
from pumpwood_djangoviews.routers import PumpWoodRouter
from myapp import views as my_views

router = PumpWoodRouter()
router.register(viewset=my_views.RestMyModel)

urlpatterns = []
urlpatterns += router.urls
```

Each view set sets ``service_model``, ``serializer``, and optional
``storage_object`` on ``PumpWoodRestService``. See the router docstring
in ``pumpwood_djangoviews.routers`` for a full ``urls.py`` example.

## Configuration

| Variable | Default | Purpose |
|----------|---------|---------|
| ``PUMPWOOD_DJANGOVIEWS__INFO_CACHE_EXPIRATION`` | ``600`` | Seconds to cache ``fill_options`` / metadata responses (disk cache). |
| ``ENDPOINT_SUFFIX`` | empty | Prepended to slugified route base names when registering routers. |

After upgrading, clear the fill_options disk cache or wait for
``INFO_CACHE_EXPIRATION`` (see ``pumpwood_djangoviews.config``).

## fill_options defaults

Views based on ``PumpWoodRestService`` expose ``fill_options`` and
``cls_fields_options``. Each field description includes a ``default``
key serialized through ``pumpwood-communication`` sentinel markers:

- ``**missing**`` — no default; the client must supply a value.
- ``**autoincrement**`` — database-generated primary key.
- ``**now**`` — server datetime; ``DateTimeField`` with ``auto_now``,
  ``auto_now_add``, or ``default=timezone.now``.
- ``**today**`` — server date; ``DateField`` with ``auto_now``,
  ``auto_now_add``, or ``default=date.today``.

Model ``auto_now`` and ``auto_now_add`` flags take precedence over DRF
serializer defaults. Callable defaults such as ``timezone.now`` are
normalized to ``**now**`` instead of being evaluated at request time.

## License

BSD-3-Clause License. See [LICENSE](LICENSE).