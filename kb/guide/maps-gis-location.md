# Where, when and why: maps-gis-location

One row for each tool in [`../maps-gis-location.md`](../maps-gis-location.md), which has the use, the price and the licence.

## 1. Store and Search Places

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **PostGIS** | In your PostgreSQL | Near me, zones, plots, areas | The most complete free map database; plain distance sums work only for a few points |
| **DuckDB Spatial** | Analysis on one computer | Big map files, asked once | No server; PostGIS when an app asks all day |
| **H3** | Delivery zones, heat maps | You group places or hide exact ones | Equal cells make counting simple; not for exact borders |
| **SpatiaLite / GeoPackage** | Field apps without internet | Map data in one file | Travels as a file; PostGIS for many users |

## 2. Serve Map Layers

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Martin / pg_tileserv** | Between PostGIS and map page | Too many shapes for one download | Sends only what is visible; GeoServer for government standards |
| **PMTiles (Protomaps)** | Base map in any app | You want no map bill | One file in storage, no server and no price per view; Google has better places |
| **GeoServer / MapServer** | Government and survey offices | Partners ask for WMS or WFS | Knows all official standards; heavier than Martin |
| **TiTiler** | Satellite and drone pictures | Pictures are large GeoTIFF files | Cuts map pictures live from one large file, so nothing must be prepared or stored twice; GeoServer does more but is heavier |

## 3. Show Maps on Screen

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **MapLibre GL JS** | Map on web pages and phones | New map with own look | Smooth and free; Leaflet is simpler for a few pins |
| **Leaflet** | Simple maps | Up to some hundred pins | Smallest and easiest; slow with many shapes |
| **OpenLayers** | Survey and plot drawing | Other map systems or exact editing | Strongest for drawing and projections; more to learn |
| **deck.gl / CesiumJS** | Millions of points (deck.gl), 3D earth (Cesium) | Normal maps are too slow or flat | Uses the graphics card fully; too much for pins |

## 4. Map Data and Paid Map Services

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **OpenStreetMap data** | Base maps, roads, routes | You want data without price per view | Free and rich in cities; check quality in villages |
| **Google Maps Platform** | Delivery, travel, place search | Finding places and traffic must be very good | Best places and traffic; price per request |
| **Mappls (MapmyIndia) / Ola Maps** | Apps in India | Indian addresses and languages | Often knows small Indian places better; test with your addresses |
| **Mapbox / MapTiler / HERE** | Styled maps, cars (HERE) | You want ready beauty and support | Nicer styles than Google; still a price per use |
| **Esri ArcGIS** | Large offices that own it | Staff are trained on it | Complete professional suite; QGIS is free and enough for many |
| **Bhuvan (ISRO) / Copernicus Sentinel** | Farming, floods, land use | Satellite pictures every few days are enough | Free; paid satellites see smaller things |

## 5. Routes, Addresses and Vehicle Planning

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **OSRM / Valhalla / GraphHopper** | Delivery and travel apps | Very many distance questions | No price per request; no live traffic as Google has |
| **VROOM / OR-Tools** | Delivery rounds | More than about 10 stops or several vehicles | Plans better than a person; VROOM is easier, OR-Tools can do more |
| **Nominatim / Photon** | Address search on own server | Large volume or private data | No price per search; Photon is nicer while typing |
| **Traccar** | Vehicle and asset tracking | GPS devices of many makers | Knows very many devices ready-made; no need to read protocols yourself |

## 6. Prepare Data and Work in the Field

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **GDAL / GeoPandas** | Data preparation | Map files come in many formats | Opens almost everything; the base of most other tools |
| **QGIS / QField** | Office (QGIS), field phone (QField) | Staff edit map data | Free and works on the same PostGIS; replaces ArcGIS for many jobs |
| **ODK / KoboToolbox** | Field surveys, NGOs | People collect answers without internet | No app to build; Kobo is easier, ODK more flexible |
| **WebODM (OpenDroneMap)** | Drone surveys | You make maps from drone photos | No price per survey as with paid services; needs a strong computer |
