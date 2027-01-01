# Kinds of Data: Where Each One Lives and How to Treat It

*Internal reference. Read section 1, then only the sections for the kinds this
project has. Tools: `lookup_kb.py --domain databases | files | maps`.*

## 1. Three rules for every project

1. **One home.** Each kind of data has exactly one place that is right when two
   places differ. Everything else is a copy that can be thrown away and rebuilt.
2. **Big files outside, facts inside.** The file goes to file storage. The database
   keeps one row about it: `id, owner, storage key, original name, real type, size,
   sha256, status, created_at`. Nothing else may point to a file.
3. **Fewest homes that do the job.** Start with PostgreSQL and one file store. Add
   another database only when a number in the "Split when" column is reached.

Fill `data_map` in `project.json`: `project.py fields data_map`.

| Kind | Home at the start | Split when |
|---|---|---|
| `records` people, orders, bookings | Relational (PostgreSQL) | see scaling ladder in [databases](./databases-and-storage.md) |
| `money` payments, balances, stock | Relational, append-only entries | never away from transactions |
| `text` articles, notes, chat | Relational (`text` or `jsonb`) | chat above about 10,000 messages a second |
| `image`, `video`, `audio`, `pdf`, `document`, `medical-image`, `3d` | File storage (S3-compatible, or a disk folder on your own server) | day one |
| `map` points, lines, plots, zones | PostGIS inside PostgreSQL | tiles and satellite images: file storage, day one |
| `sensor` values with a time | Relational table split by month | above 1,000 values a second or 100 million rows: time-series database |
| `events` clicks, audit trail | Relational, append-only, split by month | reports slow down normal work: columnar database |
| `search` index | PostgreSQL text search | 500,000+ rows, typing mistakes or filters matter |
| `vector` meaning of text or images | `pgvector` | above 1 to 5 million |
| `graph` who is linked to whom | Relational with recursive queries | more than 3 steps deep, often |
| `session`, counters, locks | Relational | two or more app servers, or heavy traffic: Valkey |

`search`, `vector` and cache are normally **copies**, not homes.

## 2. Images

- Keep the **original** privately and untouched. Make 3 sizes for the screen (about
  320, 800 and 1600 px wide) in WebP or AVIF, with JPEG for old devices.
- On upload, in a worker: check the real type (not the file name), limit megabytes
  **and** pixels, turn it upright, **remove hidden data** (a phone photo often
  contains the exact place), then save the sizes.
- iPhone photos arrive as HEIC: convert them. SVG can contain a program: clean it or refuse it.
- Shrink on the phone before sending. 4 MB becomes 300 KB, and slow internet works.
- Save width, height and a short description (`alt`) in the database, so pages do
  not jump and blind people can use them.
- Faces, identity cards, patients, children: private storage, links that expire
  within minutes, a log of who looked.

## 3. PDF

| You need to | Do this |
|---|---|
| Make an invoice, ticket, certificate | HTML template to PDF in a worker. Save the data **and** the finished file: an old invoice must never change |
| Number them | Number from the database in one transaction, no gaps where the law asks for it |
| Show Indian or other scripts | Put the fonts inside the PDF (Noto fonts). Test joined letters by eye |
| Prove it is real | QR code to a check page on your site; digital signature where the law needs one |
| Keep for many years | PDF/A, checked with veraPDF |
| Read uploaded PDFs | Try the text inside first; OCR only for scans. Show a person what was read before saving |
| Let others upload them | Size and page limit, virus scan, read them in a separate process without internet |

A black box drawn over text does not hide it. To hide text, remove it or turn the page into an image.

## 4. Office files, Excel and CSV

- Treat a spreadsheet as **import**, never as the database. Steps: upload, check
  every row, show errors by row number, the user confirms, save all or nothing.
- Keep phone numbers, PIN codes and ids as text (leading zeros disappear). Ask for
  the date format. Indian Excel files often have day first.
- Export: cells starting with `=`, `+`, `-` or `@` can run as formulas. Put `'` in front.
- New versions of a document are new files with a version number; never overwrite.

## 5. Video and audio

- Upload in parts that continue after a break. Never through the app's memory.
- Below a few hundred hours a month a managed video service is usually cheaper and
  easier than your own converter. Otherwise FFmpeg in its own worker.
- Keep the original, make 360p, 720p and 1080p parts (HLS, H.264 and AAC play
  everywhere), a cover picture and subtitles.
- **Cost = minutes watched x size.** 1 hour in 720p is roughly 1 GB for each viewer:
  put this in the plan, and compare the delivery price first.
- CCTV: cameras stay on a private network; decide how many days to keep, and delete by itself.

## 6. Maps and GIS

**Shapes.** Point (shop), line (road, pipe), polygon (plot, ward, delivery zone),
raster (satellite or drone picture), point cloud (laser scan), and the facts
attached to each object (owner, type, date measured).

| You need to | Do this |
|---|---|
| Show a few hundred pins | Leaflet or MapLibre with GeoJSON |
| Show 1,000 to 100,000+ objects | Vector tiles from PostGIS (Martin), or one PMTiles file; group pins that are close |
| Show satellite or drone pictures on the map | See "Drone `.tif` files" below |
| "Near me" | `ST_DWithin` on a `geography` column with its own GiST index, so the distance is in **metres**. On plain 4326 `geometry` the same number means degrees and finds everything |
| "Is it inside the zone?" | `ST_Covers` with the zone polygon |
| Area and length | Calculate on `geography`, or in the local metre system (UTM) |
| Draw and edit plots | OpenLayers or MapLibre with snapping; keep every old version with who and when |
| Give data to GIS staff | GeoPackage or WFS. They can open the same PostGIS tables in QGIS |

**Drone `.tif` files.** A `.tif` of 50 MB or more is nearly always a **map picture**
(orthomosaic) that lies exactly under the plots, not a photo. Ask: "Should it lie on the
map?" Check with `gdalinfo` that it has a coordinate system. Then make a Cloud Optimized
GeoTIFF with GDAL, keep it in file storage, and show it as tiles (TiTiler, or tiles cut
once with GDAL). Do not turn it into a JPEG with an image library: the place is lost and
the memory fills up. Ordinary photos of a plot are a separate kind of data.

**Base map.** Name where the background comes from and list it under `technologies`, for
example a PMTiles file with OpenStreetMap data. Without one the plots lie on an empty page,
which is enough when the drone picture covers the whole area.

**Mistakes that cost weeks**
- **Coordinate system (SRID).** Save in WGS 84 (EPSG:4326). Files from surveyors often
  use UTM (India: zones 42N to 47N). Ask, convert on import, and check one known point.
- **Order.** GeoJSON and PostGIS use longitude first, people say latitude first. A pin
  in the sea is usually this.
- **Broken shapes.** Check `ST_IsValid` on import and repair with `ST_MakeValid`.
- **Accuracy.** A phone is right to about 5 to 20 m outside, worse inside. Save the
  accuracy with the point. It is not a survey and proves no boundary.
- **Terms.** OpenStreetMap's own tile server is not for busy apps. Show its credit.
  Google: keep coordinates at most 30 days, the Place ID may stay.
- **Borders and fine data.** India has rules about the country outline and about data finer
  than 1 m: read the maps rows in [../industries/real-estate.md](../industries/real-estate.md).
- **Live location** of a person is private data: ask, show when it is on, keep it
  short, round it or use H3 cells in reports.

**Moving objects:** send a place every 10 to 30 seconds or 50 m, not every second. Keep
"where now" in one row for each vehicle and the history in a table split by month.

**Field survey without internet:** ODK or QField may already do the whole job.

## 7. Sensors and machines

- Each value: device id, **time at the device**, time received, value, unit, quality flag.
- Devices lose connection and send late or twice: unique on (device, time, name).
- Keep raw values for weeks, averages by minute or hour for years.
- "No data for 10 minutes" is an alarm too. Sending a command to a machine needs a
  confirmation, a limit, and a safe state when the connection is lost.

## 8. Medical images, 3D and building plans

- **DICOM:** keep in a medical image server (Orthanc), not as JPEG. The database keeps
  patient id and study id. Patient names are inside the file: remove them before teaching or AI use.
- **3D:** glTF/GLB for the web, compressed, under about 5 MB for phones. Keep the CAD original.
- **Building plans:** IFC for models, PDF for people, DWG only as an original.

## 9. Money and stock

- Whole paise or cents, with the currency. Tax rate and price are **copied** into the
  invoice line; a later price change must not change an old invoice.
- Never edit an entry. Write a second one that corrects it. Balance = sum of entries.
- Every day, compare your totals with the bank or payment provider.

## 10. Keeping copies in step

Write this for every copy in `data_map`: `updated_by`, `max_age`, `rebuild`.

1. **Write to the home first, in one transaction**, together with a row in an `outbox`
   table. A worker reads the outbox and updates the copies. Never write to two
   databases one after the other from the same request: one will fail some day.
2. **Every message carries a version number** of the record, raised by 1 in the same
   transaction. Not the clock: two changes in one second, or two servers, get it wrong. A copy
   ignores anything older than what it has. Applying the same message twice changes nothing.
3. **Say how old a copy may be**, in seconds or minutes, and measure it. Alarm when the
   oldest unsent outbox row is older than that.
4. **Decisions use the home.** Search may show "in stock" 5 seconds late; the purchase
   checks PostgreSQL. After saving, show the user their own change from the home.
5. **Rebuild command.** One tested command makes the copy again from the home, into a
   new index, and then switches over. Run it once before launch.
6. **Compare at night:** count and a few samples in home and copy. Repair the differences.
7. **Delete everywhere.** Deleting a person also removes files, sizes, search entries,
   vectors and cache, and it is written down how long backups still hold them.
   **Except what a law makes you keep** (invoices, payments, medical records, logs):
   lock it away from daily use and delete it when its time is over.

**Files and database together.** Save the file first, then the row with status `ready`.
Deleting is done in two steps: mark the row `deleted_at`, and remove row and file together
only after the oldest backup you keep is newer than that (for example 35 days). A nightly
job removes **uploads that never got a row** after 24 hours, never while a backup runs,
and reports rows without a file.

**Backup together.** Back up file storage **and** the database: database first, files
second. Files never change after saving and are removed late (see above), so a restored
database finds every file.
Test the restore with both. Copies need no backup if the rebuild takes less time than
the allowed downtime.
