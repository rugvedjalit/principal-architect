# KB: Maps, GIS & Location

*Shapes, layers, accuracy and drawing rules are in `references/data-kinds.md`. This table is only the tools.*
*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). Use locally via `scripts/lookup_kb.py --domain maps`.*

## 1. Store and Search Places
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **PostGIS** | Map data inside PostgreSQL | Points, roads, plots, zones: near me, inside, overlap, area | Open Source | **⚠️ GPLv2** (used as a database extension this does not affect your app). Default choice |
| **DuckDB Spatial** | Map analysis on files | Large one-time analysis of GeoParquet or Shapefiles without a server | Open Source | **MIT** |
| **H3** | Hexagon grid | Heat maps, delivery zones, hiding exact places | Open Source | **Apache-2.0** |
| **SpatiaLite / GeoPackage** | Map data in one file | Offline field apps, hand over to GIS staff | Open Source | **⚠️ MPL / GPL / LGPL** (your choice) / open standard (GeoPackage) |

## 2. Serve Map Layers
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Martin / pg_tileserv** | Fast vector tiles from PostGIS | Show 100,000+ shapes smoothly | Open Source | **Apache-2.0 / MIT** (put a cache in front) |
| **PMTiles (Protomaps)** | Whole map in one file | Cheapest base map: one file in object storage, no server | Open Source | **BSD-3** (map data is OpenStreetMap, ODbL: show the credit) |
| **GeoServer / MapServer** | Standard GIS server (WMS, WFS) | Government and GIS teams that need standard layers | Open Source | **⚠️ GPLv2** (GeoServer) / **MIT** (MapServer). GeoServer needs 2 to 4 GB memory and fast security updates |
| **TiTiler** | Satellite and drone images as tiles | Show Cloud Optimized GeoTIFF without cutting it first | Open Source | **MIT** |

## 3. Show Maps on Screen
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **MapLibre GL JS** | Vector map for web and mobile | Modern, smooth maps, many shapes, own colours | Open Source | **BSD-3** (default for new work; no key needed) |
| **Leaflet** | Simple web map | A few hundred pins, weak phones | Open Source | **BSD-2** |
| **OpenLayers** | Full GIS map for the browser | Drawing plots, many map systems (projections), WMS | Open Source | **BSD-2** |
| **deck.gl / CesiumJS** | Big data and 3D globe | Millions of points, 3D cities, terrain | Open Source | **MIT** (deck.gl) / **Apache-2.0** (CesiumJS) |

## 4. Map Data and Paid Map Services
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **OpenStreetMap data** | Free world map | Base map, roads, places | Open Data (Free) | **⚠️ ODbL:** show "© OpenStreetMap contributors"; changed map databases you publish must be shared. Do not use its public tile server for a busy app |
| **Google Maps Platform** | Maps, places, routes | Best place search and traffic | Free Tier + Paid | Proprietary, priced per request, with a monthly free amount and a separate, lower India price list. Set a daily limit; you may not store most results |
| **Mappls (MapmyIndia) / Ola Maps** | Indian map services | Indian addresses, local languages, official border | Free Tier + Paid | Proprietary SaaS (Indian companies; compare place search with your own addresses) |
| **Mapbox / MapTiler / HERE** | World map services | Styled maps, geocoding, routing with one key | Free Tier + Paid | Proprietary SaaS (restrict the key to your domain) |
| **Esri ArcGIS** | Complete commercial GIS | The client already owns it, or needs certified GIS staff tools | Paid | Proprietary (priced per user). QGIS with PostGIS covers many of the same jobs |
| **Bhuvan (ISRO) / Copernicus Sentinel** | Government satellite data | Land, crops, floods | Free (terms apply) | Government data terms: read them before commercial use |

## 5. Routes, Addresses and Vehicle Planning
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **OSRM / Valhalla / GraphHopper** | Own route server | Distance and time without paying per request | Open Source | **BSD-2** (OSRM) / **MIT** (Valhalla) / **Apache-2.0** (GraphHopper). All India needs many GB of memory; take one state |
| **VROOM / OR-Tools** | Delivery planning | Which vehicle visits whom, in what order | Open Source | **BSD-2** (VROOM) / **Apache-2.0** (OR-Tools) |
| **Nominatim / Photon** | Address to place (geocoding) | Own address search from OpenStreetMap | Open Source | **⚠️ GPLv3** (Nominatim) / **Apache-2.0** (Photon). House numbers are weak in India: let people move the pin |
| **Traccar** | Vehicle and device tracking | GPS trackers of 200+ kinds on one map | Open Source + Paid | **Apache-2.0** |

## 6. Prepare Data and Work in the Field
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **GDAL / GeoPandas** | Convert and clean map files | Shapefile, KML, GeoTIFF, CAD to one clean format | Open Source | **MIT** (GDAL) / **BSD-3** (GeoPandas) |
| **QGIS / QField** | Desktop and phone GIS | Staff edit the same PostGIS layers; field survey offline | Open Source | **⚠️ GPLv2** (separate programs, no effect on your app) |
| **ODK / KoboToolbox** | Field forms with place and photo | Surveys without internet, no app to build | Open Source + Paid | **Apache-2.0** (ODK) / **⚠️ AGPLv3** (KoboToolbox) |
| **WebODM (OpenDroneMap)** | Drone photos to map and 3D | Surveys, construction progress | Open Source + Paid | **⚠️ AGPLv3** (needs 16 GB memory or more) |
