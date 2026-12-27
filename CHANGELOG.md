# Changelog

## [Unreleased]

## [1.0.0] - 2026-12-27
### Added
- Package `aims/` (`dvd.py`, `cart.py`, `search.py`) and demo `main.py`
- `Cart.print_cart()` and `search_by_title()`
- Pull Request template (`.github/pull_request_template.md`) and `docs/use-case.md`
- Unit test suite (`tests/test_cart.py`)

### Fixed
- Reject the 21st DVD when cart reaches `MAX_NUMBERS_ORDERED` (Fixes #6)

## [1.2.0] - 2026-12-27
### Added
- `search_by_category()` and unit tests (`tests/test_search.py`)
- GitHub Actions CI workflow (`.github/workflows/ci.yml`)
