# Benchmarks

Rogue Night-owned gold-standard cases. No client documents or data.

| Case | Role | Status |
|---|---|---|
| `insurance_claims_finance/` | Benchmark domain (synthetic, type of problem only) | to build Nov–Dec 2026 |
| `app_product_dev/` | Transfer domain A, gold standard hidden during tuning | to build Nov–Dec 2026 |
| `small_retail/` | Transfer domain B, gold standard hidden during tuning | to build Nov–Dec 2026 |

Each case folder follows **[FORMAT.md](FORMAT.md)**. Start from `_template/`; a worked example is in `tests/fixtures/mini_library/`. Check a case with:

```powershell
python -m mamo.gold check benchmarks\<case>
```

For H6, each case later gets `gold/change_scenarios.yaml` (Phase 8, Apr–May 2027), written before the engine runs on it; its format will be added to FORMAT.md then.

Transfer-domain `gold/` folders are read only by the scoring scripts, never by prompts or tuning code.

Gold standards are built and validated by Linh Nghi (BA). Write each case's acceptance rules before the engine runs on it, and re-review the gold standard at least a week after building it.
