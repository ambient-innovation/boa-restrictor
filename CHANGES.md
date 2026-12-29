# Changelog

**1.21.0** (2026-12-29)
  * DBR006 also reports tuples and lists of pairs passed directly to `choices=` on model fields (#86)

**1.20.0** (2026-12-22)
  * `Occurrence` now only accepts keyword arguments (`kw_only=True`), as the documentation already showed; custom
    rules constructing it positionally need to pass the fields by name (#95)

**1.19.2** (2026-12-02)
  * Declared the licence as an SPDX expression with `license-files` instead of the licence classifier; the build
    requires `hatchling>=1.27`
  * Each tox environment installs its Django version together with the package's dependencies and runs `uv pip check`
    before the tests
  * The CI lists its test jobs explicitly and gives each job its own uv cache key

**1.19.1** (2026-11-18)
  * Switched the maintenance tooling from ambient-package-update to package-foundry; its configuration now lives in
    `.package-foundry/`
  * Updated the development dependencies to Sphinx 9 (`sphinx~=9.0`) and typer 0.29; package-foundry is only installed
    on Python 3.13 and newer
  * Updated the ruff pre-commit hook to v0.17.5 and `astral-sh/setup-uv` to v10.3.3
  * The documentation badge in the README is served by shields.io, and the Sphinx copyright names Beyonder GmbH
  * Fixed the test command in `CONTRIBUTING.md`, which no longer passes Django settings (`pytest tests`)

**1.19.0** (2026-11-12)
  * Added support for Python 3.15 (with Django 6.1)

**1.18.1** (2026-10-21)
  * Updated the linting and CI setup to the current ambient-package-update template (ruff 0.17.1, `actions/checkout` v7, `actions/setup-python` v7)
  * Fixed the Sphinx configuration for sphinx-rtd-theme 3, removing the documentation build warnings
  * Fixed broken links in the pre-commit section of `CONTRIBUTING.md`
  * Reformatted the Python code examples in the documentation
  * Stopped committing `uv.lock`, since the package is a library and the lockfile never reaches its users

**1.18.0** (2026-09-03)
  * **Breaking change:** `DBR006` and `DBR007` now recognise models they previously missed, so a codebase that linted clean can report new violations after upgrading. Both rules under-reported before; the new findings are real (#83)
  * **Breaking change:** `DBR006` now reports a violation on the line the assignment starts on rather than on the first tuple element, so a `# noqa: DBR006` on the element line has to move up (#83)
  * Added `DBR009`, prohibiting `FloatField` on Django models in favour of `DecimalField` (#81)
  * Fixed `DBR006` and `DBR007` missing models that inherit from a base class defined in another file, and `DBR007` flagging a `CharField` that was never imported from `django.db.models` (#83)
  * Fixed `DBR006` missing a model that inherits an abstract base declared in the same file and declares no field of its own (#83)
  * Fixed `DBR006` reporting occurrences out of line order, and reporting a chained assignment (`X_CHOICES = Y_CHOICES = ...`) twice (#83)
  * `DBR006` and `DBR007` now skip migrations, since they are generated and out of the developer's hands (#83)

**1.17.0** (2026-08-27)
  * **Breaking change:** Dropped support for Django 4.2, whose extended support ended in April 2026
  * Added support for Django 6.1
  * Updated the linting and CI setup to the current ambient-package-update template

**1.16.2** (2026-07-16)
  * Fixed `PBR010` and `PBR008` incorrectly flagging `@pytest.fixture` functions named `test_*` as tests (#78)

**1.16.1** (2026-07-03)
  * Updated company and maintainer information to "Beyonder Deutschland"

**1.16.0** (2026-07-03)
  * **Breaking change:** Dropped support for Python 3.10 (nearing end-of-life in October 2026)
  * Added support for Python 3.14
  * Added native uv support to the rendered Read the Docs configuration
  * Replaced the unmaintained "m2r2" documentation dependency with "sphinx-mdinclude"
  * Added a Code of Conduct, issue templates and a pull request template to rendered packages
  * Made the single-version CI and Read the Docs jobs track the newest supported Python version
  * Bumped rendered single-version jobs to Python 3.14
  * Added a cache suffix to the uv setup step to avoid CI cache namespace conflicts
  * Excluded unsupported Python/Django combinations (Python 3.14 with Django 4.2 and 5.2) from the rendered CI matrix
  * Fixed the rendered ruff target-version to track the minimum supported Python (matching requires-python) instead of the newest
  * Removed the stale .md source suffix from the rendered Sphinx config, since sphinx-mdinclude provides only the mdinclude directive (not a Markdown source parser)

**1.15.1** (2026-06-29)
* `PBR010` now recognises `self.fail()` / `pytest.fail()` as assertions; documented the helper-delegation
  limitation
* `PBR009` no longer flags imports guarded by `if TYPE_CHECKING:`; they are never executed at runtime and impose
  no runtime dependency

**1.15.0** (2026-06-29)
* Added rule `DBR008` requiring an explicit `related_name` on `ForeignKey`/`OneToOneField`/`ManyToManyField`
  (models that set `Meta.default_related_name` are exempt)
* Added rule `PBR009` prohibiting local/inline imports in test files
* Added rule `PBR010` requiring at least one assertion per test
* Extracted the shared `django.db` import detection and layer/test file matching into reusable helpers in
  `boa_restrictor.common`
* Fixed `PBR008` to also detect loops in `async def` test functions

**1.14.1** (2026-05-05)
* Documented that custom rule prefixes need to be added to ruff's `[tool.ruff.lint].external` setting

**1.14.0** (2026-05-05)
* Added support for project-specific (custom) rules via the `custom_rules` setting in `pyproject.toml`
* Generalised `# noqa: <CODE>` detection to recognise custom rule IDs (no longer limited to `PBR`/`DBR` prefixes)
* Fixed a bug where `# noqa` codes were matched as substrings (`# noqa: PBR0011` could mute `PBR001`); codes are now
  matched exactly
* Fixed a bug where code-shaped tokens *outside* the `# noqa:` payload (e.g. `# fixes PBR001 ticket  # noqa: PBR002`)
  silently widened the suppression set; only codes after `# noqa:` and before any subsequent `#` are now honoured
* Accept uppercase (`# NOQA:`) and whitespace-tolerant (`#noqa:PBR001`) noqa directives, matching flake8/ruff
* Fixed a bug in the `exclude` list where a single invalid rule ID silently disabled all other exclusions for that rule;
  invalid IDs now warn but valid ones are still honoured
* Malformed source files (e.g. unterminated triple-quoted strings) now produce the user-friendly
  `BoaRestrictorParsingError` instead of a raw `tokenize.TokenError`
* Custom rules are validated eagerly at load time: `RULE_ID` must match `^[A-Z]+\d+$` (e.g. `MYP001`), and both
  `RULE_ID` and `RULE_LABEL` must be strings — misconfigured rules fail the run with a clear message before any file is
  linted

**1.13.3** (2026-03-30)
* Maintenance via ambient-package-update

**1.13.2** (2026-03-30)
  * Maintenance updates via ambient-package-update

**1.13.1** (2026-03-27)
  * Performance improvements for rules `DBR002`, `DBR005`, `DBR006`, and `DBR007`

**1.13.0** (2026-02-27)
  * Added new rule `DBR007` to require `max_length` for Django model `CharField`

**1.12.8** (2026-02-17)
  * Fixed a bug where `PBR002` would trigger for functions having an inner function

**1.12.7** (2025-12-11)
  * Added improved warning on SyntaxErrors to indicate possible Python version mismatch
  * Updated docs about mismatching Python versions

**1.12.6** (2025-12-11)
  * Maintenance updates via ambient-package-update

**1.12.5** (2025-12-02)
  * Fixed a bug not detecting DBR003 issues

**1.12.4** (2025-11-05)
  * Updating linters and formatters

**1.12.3** (2025-10-15)
  * Maintenance updates via ambient-package-update

**1.12.2** (2025-10-10)
  * Maintenance updates via ambient-package-update

**1.12.1** (2025-09-29)
  * Optimized toml variable loading

**1.12.0** (2025-09-29)
  * Reverted changes after finding **critical bug** leading to always skipping first file passed from pre-commit

**1.11.2** (2025-09-29)
  * Possible bugfix with pre-commit integration

**1.11.1** (2025-09-29)
  * Made linter more robust against unexpected issues

**1.11.0** (2025-09-29)
  * Added new `AvoidTupleBasedModelChoices` rule

**1.10.6** (2025-09-02)
  * Added `noqa` option to docs

**1.10.5** (2025-08-18)
  * Fixed an odd issue with rules not being detected

**1.10.4** (2025-08-15)
  * Fixed a bug which caused `DBR005` rule to crash on relative imports

**1.10.3** (2025-08-14)
  * Added disclaimer about linter usage to the docs

**1.10.2** (2025-07-09)
  * Extended PBR008 to also detect set and dict comprehensions

**1.10.1** (2025-07-08)
  * Extended PBR008 to also detect list comprehensions

**1.10.0** (2025-07-01)
  * Added Django-only rule to prohibit usage of "django.db" in the API layer (DBR005)

**1.9.0** (2025-06-28)
  * Added new rule to prohibit usage of loops in unittests (PBR008)

**1.8.1** (2025-06-11)
  * Improved docs and added test for file-based rule exclusions

**1.8.0** (2025-06-11)
  * Added rule to prohibit usage of "datetime.now()" in favour of "django.utils.timezone.now()"
  * Restructured documentation
  * Updated package claim to include Django

**1.7.3** (2025-05-29)
  * Maintenance updates via ambient-package-update

* *1.7.2* (2025-05-12)
    * Fixed a bug in the docs at "DBR002"

* *1.7.1* (2025-05-12)
    * Updated docs about ruff support and Django-based rules

* *1.7.0* (2025-05-09)
    * Avoid usage of type-hints in variable names as suffixes (PBR007)

* *1.6.0* (2025-05-09)
    * Added rule DBR003 to prohibit usage of "assertTrue" and "assertFalse" in Django unittests

* *1.5.3* (2025-05-09)
    * Fixed bug that DBR rules couldn't be ignored via "noqa" statements

* *1.5.2* (2025-05-09)
    * Removed matches of DBR002 if import is just for type-hinting purposes

* *1.5.1* (2025-04-16)
    * Fixed a bug which would show wrong occurrence paths in pre-commit output

* *1.5.0* (2025-04-16)
    * Added Django-only rule to prohibit usage of "django.db" in the view layer

* *1.4.0* (2025-04-11)
    * Added first Django-only rule to prohibit use of `TestCase.assertRaises()`

* *1.3.5* (2025-04-04)
    * Caught exception when pyproject.toml contains syntax errors

* *1.3.4* (2025-04-04)
    * Maintenance via ambient-package-update

* *1.3.3* (2025-01-15)
    * Fixed a crash when invalid source code was passed to the linter

* *1.3.2* (2025-01-15)
    * Moved parts of documentation from Readme to RTD

* *1.3.1* (2025-01-13)
    * Added check in unittests to avoid forgetting to register new rules

* *1.3.0* (2025-01-13)
    * Added rule `PBR005` for ensuring service classes have exactly one public method called "process"
    * Added rule `PBR006` for ensuring abstract classes inherit from `abc.ABC`

* *1.2.1* (2024-12-13)
    * Allowed other imports from `datetime` module except `datetime` and `date`

* *1.2.0* (2024-12-10)
    * Added per-file exclusion list in configuration
    * Added warnings if non-existing rules are excluded in the configuration
    * Removed occurrence counter output in CLI since `pre-commit` calls the linter recursively

* *1.1.2* (2024-12-09)
    * Removed success message since `pre-commit` runs any linter *x* times

* *1.1.1* (2024-12-09)
    * Fixed a bug that caused `PBR004` not to be executed

* *1.1.0* (2024-12-09)
    * Added rule `PBR003` for prohibiting import nested datetime from datetime module
    * Added rule `PBR004` for enforcing `kw_only` parameter for dataclasses
    * Moved AST creation from rule declaration to cli level for performance reasons

* *1.0.3* (2024-12-02)
    * Re-added Django dependency
    * Added ruff linting rules

* *1.0.2* (2024-12-02)
    * Fixed sphinx docs

* *1.0.1* (2024-12-02)
    * Added forgotten changelog
    * Added docs for git tags for pre-commit

* *1.0.0* (2024-12-02)
    * Added rule `PBR001` for enforcing kwargs in functions and methods
    * Added rule `PBR002` for enforcing return type-hints when a function contains a return statement
    * Project setup and configuration
