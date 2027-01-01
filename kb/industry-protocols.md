# KB: Industry Protocols: Health, Banks, Factories, Sensors, Business Files

*Use one only when a machine, partner or law demands it. Put it behind one small adapter, so the rest of the app never sees it. How to work with them: `references/comms-transfer-email.md`.*
*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). Use locally via `scripts/lookup_kb.py --domain protocols`.*

## 1. Health
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **HL7 FHIR** | Health records over web API | Share patients, visits, prescriptions; India's ABDM uses it | Open Standard (Free) | Free standard. Use the exact version and profile your partner names (often R4) |
| **HL7 v2 / DICOM** | Hospital machine messages and images | Lab machines and hospital systems (v2); X-ray, CT, MRI (DICOM) | Open Standard (Free) | Old and widely used. Not encrypted by itself: keep inside the hospital network or a VPN |
| **HAPI FHIR / Medplum** | FHIR server | Ready storage and API for FHIR records | Open Source + Paid | **Apache-2.0** |
| **Mirth Connect / Open Integration Engine** | Hospital message translator | Connect lab machines and old hospital systems | Commercial / Open Source | **⚠️ Mirth Connect is commercial from version 4.6** (the last open version, 4.5.2, gets no security fixes). Open Integration Engine is the open-source continuation (**MPL-2.0**) |

## 2. Banks and Payments
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **ISO 20022** | Bank messages (XML) | Bank transfers, statements, salary files | Open Standard (Free) | Free message library; each bank adds its own rules. Ask the bank for its sample files first |
| **ISO 8583** | Card machine messages | Card switches and ATMs only | Paid Standard | Normal shops never need this: use a payment provider |
| **jPOS** | ISO 8583 toolkit (Java) | Card switch projects | Open Source + Paid | **⚠️ AGPLv3 or commercial** |

## 3. Factory Machines and Buildings
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Modbus** | Simple machine registers | Energy meters, pumps, small controllers | Open Standard (Free) | No login and no encryption: keep on a separate network, read through a gateway |
| **OPC UA** | Modern machine data | Controllers (PLC) and machines of several makers | Open Standard (Free) | Turn on certificates; many installations leave security off |
| **Eclipse Milo / open62541 / asyncua** | OPC UA libraries | Read machine values in Java, C or Python | Open Source | **EPL-2.0** (Milo) / **MPL-2.0** (open62541) / **⚠️ LGPL-3.0** (asyncua) |
| **Node-RED** | Flow tool between machines and apps | Modbus or OPC UA to MQTT or database without much code | Open Source | **Apache-2.0** (set a password: it has none at first) |
| **ThingsBoard** | IoT platform | Devices, dashboards and alarms ready-made | Source-Available + Paid | **⚠️ BSL 1.1** from version 4.4 (older versions were Apache-2.0). Free in business only up to 100 devices on one server, with a licence key and the ThingsBoard name visible; above that it is paid |

## 4. Long-Range Sensors, Vehicles and Charging
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **LoRaWAN** | Long-range, low-power radio | Farm, water and city sensors on batteries for years | Open Standard (Free) | Very small and rare messages (some bytes, every few minutes). Use the frequency allowed in your country |
| **ChirpStack / The Things Stack** | LoRaWAN server | Receive LoRaWAN sensors and pass them to MQTT | Open Source + Paid | **MIT** (ChirpStack) / **Apache-2.0** (The Things Stack) |
| **OCPP** | Charging points for electric vehicles | Talk to chargers of any maker | Open Standard (Free) | Free standard; check which version the charger really speaks (1.6 or 2.0.1) |

## 5. Files Between Companies
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **SFTP** | Secure file exchange | Banks, insurers, big retailers: one file every night | Open Standard (Free) | Use keys, not passwords. Write to a temporary name, then rename; keep a list of files already read |
| **SFTPGo** | SFTP and web file server | Give each partner a folder, files land in object storage | Open Source + Paid | **⚠️ AGPLv3** |
| **EDI (EDIFACT, X12) / AS2** | Orders and invoices between big companies | Large retailers and car makers demand it | Open Standard (X12 paid) | EDIFACT and AS2 are free; the X12 documents need a paid licence. Costly to map by hand: for one partner, ask for CSV or an API first. ⚠️ OpenAS2 is GPLv3 |
| **Peppol / UBL** | Electronic invoices | Invoices to governments and companies in the EU, UK, Singapore, Australia and more | Open Standard (Free) | Needs an approved access point. India uses its own GST e-invoice format |

## 6. Describe Messages
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **OpenAPI / AsyncAPI / CloudEvents** | Written contract for APIs and events | Everyone builds against the same description | Open Source | **Apache-2.0** (OpenAPI for request APIs, AsyncAPI for messages, CloudEvents for the envelope) |
| **Protobuf / Apache Avro / JSON Schema** | Message formats with rules | Change a message without breaking old readers | Open Source | **BSD-3** (Protobuf) / **Apache-2.0** (Avro). JSON Schema is enough for most apps |
| **Apicurio / Karapace** | Schema registry | Refuse a message change that would break readers (Kafka systems) | Open Source | **Apache-2.0** |
| **Debezium** | Change reader for databases (CDC) | Keep search, cache or reports in step with the main database | Open Source | **Apache-2.0** (usually needs Kafka; start with an outbox table) |
