# FedCompass Adapter

Do not reimplement FedCompass here unless it becomes necessary.

The official FedCompass implementation should be cloned or referenced separately, for example under:

```text
third_party/fedcompass/external/
```

This repository only provides adapter scaffolding to parse official FedCompass outputs into HAM-FL's common result schema. No FedCompass results are bundled, fabricated, or inferred.
