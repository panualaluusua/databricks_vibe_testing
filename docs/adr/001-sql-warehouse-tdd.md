# ADR-001: SQL Warehouse TDD-lähestymistapa

## Status
Hyväksytty

## Konteksti
Databricks Community Edition ei tue Delta Live Tables (DLT) eikä API-pohjaista klusterin luontia. Tarvitsimme tavan ajaa TDD-sykliä lokaalisti pilviresursseja vasten.

## Päätös
Refaktoroimme pipeline-logiikan Pythonista SQL:ksi ja käytämme Serverless SQL Warehousea laskentamoottorina. Testit ajavat SQL:n CTE-rakenteilla väliaikaisten näkymien kautta.

## Seuraukset
- **Positiivinen**: Nopea TDD-sykli (muutama sekunti per testiajo), stateless-testaus
- **Positiivinen**: SQL-logiikka on helppo siirtää suoraan DLT-pipelineihin myöhemmin
- **Negatiivinen**: CTE-pohjainen lähestymistapa vaatii ylimääräistä rakennetta testeihin
- **Negatiivinen**: Ei kata DLT-spesifisiä ominaisuuksia (expectations, streaming)
