# R3: The audit trail is append-only

Nothing removes or changes an entry of the audit trail.

```check
{ "id": "R3", "forbid": "entries\\.(Remove|RemoveAt|RemoveAll|Clear|Insert)\\(|entries\\[[^\\]]+\\]\\s*=", "in": "src/", "because": "the audit trail is append-only" }
```
