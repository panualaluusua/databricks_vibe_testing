# Arkkitehtuuri

## Yleiskuvaus

Databricks AI Dev Kit -projekti, jossa kehitetään datapipeline-logiikkaa TDD-menetelmällä. Lokaali kehitys yhdistetään Databricks-pilvisuoritukseen.

## Komponentit

### Lokaali kehitysympäristö
- **Test harness** (`tests/test_pipeline_harness.py`): Ajaa SQL-logiikan Databricks SQL Warehousessa ja vertaa tuloksia odotettuihin arvoihin
- **SQL-tiedostot** (`sql/silver_logic.sql`, `sql/gold_logic.sql`, `sql/revenue_logic.sql`): Pipeline-transformaatiot erillisinä tiedostoina
- **MCP-palvelin**: Databricks-integraatio Claude Coden kautta

### Pipeline-bundles
- **NYC Taxi pipeline** (`pipelines/nyctaxi/`): Databricks Asset Bundle NYC Taxi -datalle

### Databricks-pilvi
- **SQL Warehouse**: Serverless-laskentamoottori SQL-kyselyille ja testeille
- **Unity Catalog**: Datan hallinta (catalog.schema.table)

## Tietovirta

```
Lokaali SQL-tiedosto -> Test Harness -> SQL Warehouse -> Tulokset -> Assertiot
```

## Teknologiat
- Python, databricks-sdk
- Databricks SQL Warehouse (Serverless)
- Unity Catalog
- MCP (Model Context Protocol) -integraatio
