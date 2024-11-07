# Contributing to OkamiLM

## Getting Started

```bash
git clone https://github.com/theokamiLM/OkamiLM.git
cd OkamiLM
pip install -e ".[dev]"
pytest tests/ -v
```

## Development Workflow

1. Fork and create a feature branch: `feature/your-feature`
2. Write tests first — all new scoring logic requires coverage
3. Run full suite before committing: `pytest tests/ -v`
4. Follow Conventional Commits: `feat:`, `fix:`, `test:`, `docs:`, `chore:`
5. Open a pull request against `main`

## Code Standards

- Python 3.10+ type hints throughout
- No external runtime deps beyond `requirements.txt`
- Analyzer classes expose `score(profile: TokenProfile) -> float`
- Scores always in `[0.0, 100.0]`

## Adding a New Survival Analyzer

1. Create `okami/analyzers/your_analyzer.py`
2. Implement `score(self, t: TokenProfile) -> float`
3. Add tests in `tests/test_analyzers.py`
4. Wire into `OkamiEngine` weights in `okami/engine.py`

## Reporting Issues

Open an issue with the token address, input profile data, and the unexpected verdict received.
