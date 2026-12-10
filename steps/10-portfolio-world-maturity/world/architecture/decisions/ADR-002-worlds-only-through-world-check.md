# ADR-002: Worlds are read only through world-check

Status: accepted (2026-11-02)

The portfolio does not parse `requirements.md` or `gates.json` itself. A
second parser would drift from the checker, and the report would say a
project is green while `world-check` says red. Only the edge calls
`world-check`; the domain and the application get plain rows.

```check
{ "id": "ADR-002", "forbid": "world-check|readFileSync|requirements\\.md", "in": "src/portfolio", "because": "only the edge reads worlds, through world-check" }
```
