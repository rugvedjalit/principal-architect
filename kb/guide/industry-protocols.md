# Where, when and why: industry-protocols

One row for each tool in [`../industry-protocols.md`](../industry-protocols.md), which has the use, the price and the licence.

## 1. Health

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **HL7 FHIR** | Between hospital, lab, insurance and government systems | A health partner asks for data exchange | Modern and web-based, easier than HL7 v2 |
| **HL7 v2 / DICOM** | Inside hospitals: lab machines (v2), X-ray (DICOM) | A machine speaks only this | Nearly all hospital machines know them; for new data exchange FHIR replaces HL7 v2, but DICOM stays the standard for medical pictures |
| **HAPI FHIR / Medplum** | Java teams (HAPI), TypeScript teams (Medplum) | You must offer or store FHIR | Years of work are ready; do not build FHIR yourself |
| **Mirth Connect / Open Integration Engine** | Hospital server room | Several old systems must talk | Ready translators between formats; for one link small own code may do |

## 2. Banks and Payments

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **ISO 20022** | Between company and bank | The bank asks for files in this format | The world standard, one format for many banks |
| **ISO 8583** | Card machines and ATMs | Only as a card processor | The card world speaks it; shops use Razorpay or Stripe instead |
| **jPOS** | Card switch in Java | Only as a card processor | Long proven, no need to write the format yourself |

## 3. Factory Machines and Buildings

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Modbus** | Meters, pumps, small controllers | The device offers nothing else | Nearly every cheap device has it; OPC UA is safer |
| **OPC UA** | Factories with machines of several makers | Machine data goes to office systems | Has login and names for values, Modbus has neither |
| **Eclipse Milo / open62541 / asyncua** | Java, C, Python programs | Your program talks to machines directly | Free, no paid driver; Node-RED is easier for small links |
| **Node-RED** | Small computer beside the machine | Values must go from machine to MQTT or database | Draw instead of program; not for the main business app |
| **ThingsBoard** | Sensor projects | You need device lists, charts and alarms soon | Ready screens that save months; free for a business only up to 100 devices on one server, with a free key and its logo visible, so ask the price before you grow |

## 4. Long-Range Sensors, Vehicles and Charging

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **LoRaWAN** | Fields, water tanks, cities | Battery sensors far away send a little data | Reaches kilometres and batteries last years; Wi-Fi and 4G cannot do both |
| **ChirpStack / The Things Stack** | Server for LoRaWAN | You own the antennas | No fee per sensor; a network provider is easier for a few sensors |
| **OCPP** | Charging stations for cars | Chargers of different makers | One language for all, no tie to one maker |

## 5. Files Between Companies

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **SFTP** | Banks, insurers, large retailers | The partner sends files at night | Every old system knows it; an API is better when both sides can |
| **SFTPGo** | Your side of file exchange | Many partners each need an own folder | Web page for users and cloud storage, plain Linux SFTP has neither |
| **EDI (EDIFACT, X12) / AS2** | Orders and invoices with large chains | The customer demands it | No choice with these partners; use a service if you have only one |
| **Peppol / UBL** | Electronic invoices in Europe, UK, Singapore, Australia | Government or large customers ask for it | One link reaches all members; India has its own system |

## 6. Describe Messages

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **OpenAPI / AsyncAPI / CloudEvents** | Every API that others use | Two people or teams work on both sides | One description makes documents, tests and client code |
| **Protobuf / Apache Avro / JSON Schema** | Messages between services | Messages change while old readers still run | Protobuf is small and fast, JSON Schema easiest to read |
| **Apicurio / Karapace** | Kafka systems | Several teams write and read messages | Stops a bad change before it is sent; too much for one app |
| **Debezium** | Between main database and search, cache or reports | Copies must follow within seconds | Needs no change in the app; an outbox table is simpler at first |
