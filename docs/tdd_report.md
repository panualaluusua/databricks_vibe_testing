# TDD Raportti: Databricks AI Dev Kit & Vibe Coding

## Johdanto
Tässä sessiossa testasimme **Test-Driven Development (TDD)** -menetelmää osana "Vibe Coding" -työnkulkua. Tavoitteena oli selvittää, voiko lokaalia kehitystä ja pilvessä tapahtuvaa suoritusta yhdistää saumattomaksi kehityssilmukaksi ilman häiritsevää viivettä.

## Toteutus
Koska Databricks Community Edition ei tue Delta Live Tables (DLT) -ominaisuutta eikä API-pohjaista klusterin luontia, refaktoroimme pipeline-logiikan Pythonista SQL:ksi. Tämä mahdollisti **Serverless SQL Warehousen** hyödyntämisen laskentamoottorina.

### Arkkitehtuuri
1.  **Lokaali Test Harness (`test_pipeline_harness.py`)**: Python-skripti, joka toimii testiajurin roolissa. Se:
    -   Yhdistää Databricks-työtilaan (`databricks-sdk`).
    -   Lukee lokaalit SQL-tiedostot (`silver_logic.sql`, `gold_logic.sql`).
    -   Luul väliaikaiset näkymät (Temporary Views) ja CTE-rakenteet.
    -   Suorittaa kyselyt pilvessä ja vertaa tuloksia odotettuihin arvoihin.

2.  **Pilviresurssi**: Valmiiksi käynnistetty SQL Warehouse, joka suorittaa varsinaisen datan käsittelyn.

## TDD-Silmukka (Red-Green)
Kehitys eteni kurinalaisella "Red-Green" -syklillä:

1.  **🔴 Red (Failing Test)**: 
    -   Kirjoitimme ensin logiikan, joka tiesimme virheelliseksi (esim. puuttuva suodatus tai väärä laskukaava).
    -   Ajoimme testin lokaalisti -> Testi epäonnistui odotetusti.
    -   *Tämä vahvisti, että testimme ovat päteviä ja havaitsevat virheet.*

2.  **🟢 Green (Passing Test)**:
    -   Korjasimme SQL-tiedoston logiikan vastaamaan vaatimuksia.
    -   Ajoimme testin uudelleen -> Testi meni läpi.
    -   *Tämä vahvisti, että koodi toimii oikein.*

## Havainnot
-   **Latenssi**: Suurin huolenaihe oli verkon viive. Käytännössä "Vibe Coding" -kokemus oli kuitenkin erittäin sujuva. Testien suoritus kesti vain muutaman sekunnin, mikä on täysin riittävä nopeus aktiiviseen TDD-kehitykseen.
-   **Stateless-testaus**: SQL Warehousen kanssa jouduimme käyttämään CTE-pohjaista lähestymistapaa (Common Table Expressions) varmistaaksemme, että testit ovat riippumattomia istunnon tilasta.
-   **Johtopäätös**: Lokaalin tiedostoeditoinnin ja pilvisuorituksen yhdistelmä on tehokas tapa kehittää datalogiikkaa modernissa Databricks-ympäristössä.
