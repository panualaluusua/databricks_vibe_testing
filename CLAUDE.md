# Project Context

Databricks AI Dev Kit - datapipeline-kehitys TDD-menetelmällä, Databricks MCP -integraatiolla.

## Kansiorakenne

```
databricks_ai_dev_kit/
├── CLAUDE.md, README.md, pyproject.toml      # Projektin ydinconfig
├── setup.sh, cleanup.sh                       # Skriptit
├── .gitignore, .env.local, .mcp.json          # Konfiguraatio
│
├── sql/                          # SQL-transformaatiot
│   ├── silver_logic.sql
│   ├── gold_logic.sql
│   └── revenue_logic.sql
│
├── tests/                        # Kaikki testit ja TDD-harness
│   ├── test_pipeline_harness.py
│   ├── test_revenue.py
│   ├── test_sql_exec.py
│   ├── test_cloud_exec.py
│   └── demo_tdd_loop.py
│
├── pipelines/                    # Databricks Asset Bundles
│   └── nyctaxi/                  # NYC Taxi -pipeline
│       ├── databricks.yml
│       ├── pipeline.py
│       ├── deploy_bundle.ps1
│       └── validate_bundle.ps1
│
├── docs/                         # Dokumentaatio
│   ├── backlog.md
│   ├── architecture.md
│   ├── tdd_report.md
│   ├── community_edition_limits.md
│   ├── linkedin_post.md
│   └── adr/
│       └── 001-sql-warehouse-tdd.md
│
└── .claude/, .cursor/, .vscode/, .github/    # IDE-config
```

## Tiedostojen sijoittelu - PAKOLLINEN

**Ei koskaan uusia .py- tai .sql-tiedostoja juurihakemistoon.**

| Tiedostotyyppi | Kansio | Esimerkki |
|---|---|---|
| SQL-transformaatiot | `sql/` | `sql/new_logic.sql` |
| Testit ja TDD-harness | `tests/` | `tests/test_new_feature.py` |
| Pipeline / DAB-bundle | `pipelines/<nimi>/` | `pipelines/nyctaxi/databricks.yml` |
| Dokumentaatio | `docs/` | `docs/new_doc.md` |
| ADR-päätökset | `docs/adr/` | `docs/adr/002-new-decision.md` |
| Projektin ydinconfig | juurihakemisto | `pyproject.toml` (vain olemassaolevat) |

## Dokumentaatio (PAKOLLINEN)

### Backlog (`docs/backlog.md`) - KRIITTINEN
- **Kaikki kehitys tapahtuu backlogin kautta.** Jos tehtävää ei ole backlogissa, sitä ei tehdä.
- Ennen kehitystyön aloittamista: tarkista backlog ja varmista, että tehtävä on siellä.
- Tehtävän valmistuttua: päivitä backlog välittömästi (siirrä "Valmis"-osioon tai poista).
- Backlogin tulee olla aina ajantasainen. Tarkista ja päivitä se jokaisen session alussa ja lopussa.

### Arkkitehtuuridokumentaatio (`docs/architecture.md`)
- Ylläpidä ajantasaista kuvausta järjestelmän rakenteesta
- Päivitä kun komponentteja lisätään tai muutetaan

### Architecture Decision Records (`docs/adr/`)
- Kirjaa merkittävät tekniset päätökset ADR-muodossa
- Muoto: `docs/adr/NNN-otsikko.md` (esim. `001-sql-warehouse-tdd.md`)
- Sisältö: konteksti, päätös, seuraukset, status

### Documentation Culture
**Document DURING implementation, not after.**

**Required docs for any pipeline:**
- `docs/pipelines/<PIPELINE_NAME>.md` (architecture + lineage)
- `docs/schema/<TABLE_NAME>.md` (data dictionary)
- Mermaid diagram for data flow

### Kehitystyön kulku
1. Tarkista `docs/backlog.md` - valitse tehtävä
2. Toteuta TDD-syklin mukaisesti
3. Päivitä backlog ja tarvittaessa arkkitehtuuridokumentaatio
4. Kirjaa ADR jos tehtiin merkittävä tekninen päätös

# Databricks Development Guidelines

## Commands
- `python tests/test_pipeline_harness.py`: Run TDD pipeline tests
- `python tests/test_revenue.py`: Run revenue logic test
- `pytest tests/`: Run all tests
- `databricks bundle validate`: Validate DAB config before deploy
- `databricks bundle deploy -t dev`: Deploy to dev environment
- `databricks bundle run job_name -t dev`: Trigger job in dev

## Data Engineering Principles
- Always use Unity Catalog (3-level namespace: catalog.schema.table)
- Prefer DLT pipelines over raw notebooks for production ETL
- Use streaming tables for incremental data, not batch jobs
- Implement data quality expectations in DLT pipelines
- Tag all data assets with owner, domain, sensitivity
- **Never** use `/dbfs/` or `/mnt/` paths in production

## Code Style
- Use Python dataclasses for pipeline configs
- Prefer declarative DLT syntax over procedural code
- Early returns in transformation functions
- Document SLA and retention requirements in pipeline definitions

## DAB Structure
- Keep bundles modular: separate pipelines, jobs, notebooks
- Use environment-specific variables (dev/staging/prod)
- Version control all DAB configs
- Pipeline-bundles under `pipelines/<nimi>/`

## Testing Strategy (TDD - PAKOLLINEN)

Tässä projektissa noudatetaan **aina** Test-Driven Development (TDD) -menetelmää.

### Red-Green -sykli
1. **Red**: Kirjoita ensin testi, joka epäonnistuu. Aja testi ja varmista, että se failaa odotetulla tavalla.
2. **Green**: Toteuta minimaalinen koodi, joka saa testin menemään läpi.
3. **Refactor**: Siisti koodi säilyttäen testien vihreys.

### Käytännöt
- Älä kirjoita tuotantokoodia ilman testiä ensin
- Lokaali test harness + SQL Warehouse pilvisuoritukseen (ks. `tests/test_pipeline_harness.py`)
- SQL-logiikka `sql/`-kansiossa, testit `tests/`-kansiossa
- SQL-testit ajavat logiikan CTE-rakenteilla
- Unit tests for transformation logic (Spark DataFrame assertions)
- Integration tests on sample data (use synthetic-data-generation skill)
- Validate schema contracts before deployment
- Test data quality expectations locally

## Workflow
- Plan DLT pipeline structure before implementation
- Write schema definitions first (Unity Catalog DDL)
- Implement transformations with quality expectations
- Verify with sample data before full run
- Deploy via DAB to dev, validate, promote to prod

## Security & Governance
- Never hardcode credentials (use Databricks secrets)
- Always set appropriate table ACLs
- Tag PII columns with sensitivity labels
- Document data lineage in pipeline comments

## Available Tools

You have access to Databricks MCP tools prefixed with `mcp__databricks__`. Use `/mcp` to see the list of available tools.

## Skills

Load skills for detailed guidance:
- `skill: "agent-bricks"` - Knowledge Assistants, Genie Spaces, Multi-Agent Supervisors
- `skill: "aibi-dashboards"` - AI/BI Dashboards
- `skill: "asset-bundles"` - Databricks Asset Bundles
- `skill: "databricks-app-apx"` - Full-stack apps with APX framework
- `skill: "databricks-app-python"` - Python apps with Dash, Streamlit, Flask
- `skill: "databricks-config"` - Profile authentication setup
- `skill: "databricks-docs"` - Documentation reference
- `skill: "databricks-jobs"` - Lakeflow Jobs and workflows
- `skill: "databricks-python-sdk"` - Python SDK patterns
- `skill: "databricks-unity-catalog"` - System tables for lineage, audit, billing
- `skill: "mlflow-evaluation"` - MLflow evaluation and trace analysis
- `skill: "model-serving"` - Model Serving deployment and endpoint management
- `skill: "spark-declarative-pipelines"` - Spark Declarative Pipelines
- `skill: "synthetic-data-generation"` - Test data generation
- `skill: "unstructured-pdf-generation"` - Generate synthetic PDFs for RAG

## Testing Workflow

1. Start with simple queries to verify MCP connection works
2. Test individual tools before combining them
3. Use skills when building pipelines or complex workflows
