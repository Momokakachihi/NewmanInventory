# Learning Progress

No learning events recorded yet.

## Onboarding

- Learner is improving and extending the NewmanInventory application.
- Learner began working with the codebase about three days ago.
- Learner is a beginner in Python and Flask and has a database background.
- Learner's goals are to understand code flow, debug confidently, and add features with understanding.
- Learner understands at a high level that SQLite stores data, Flask serves HTML, and Python files provide application functionality.

## Inventory expansion design

- Confirmed navigation areas: Overview, Inventory, Storage, Import, Report, Delivery Report, and STS.
- Loading remains the existing truck scan flow; Inventory now lets the user choose Load truck or Unload truck.
- Unloading checks frame number or engine number against the master inventory. Unknown scans are stored in `no_file_motorcycles`.
- A later workbook import reconciles matching No File records into the master inventory while preserving a reconciliation movement history.
- Report groups scans by truck; the user selects a truck and the printable report uses the current print date.
- Delivery Report groups all motorcycles sharing a DR number and derives dispatch date from the `DISPATCHED` movement.
- STS has Without DR and Assigned DR sections with editable DR numbers.
- A dedicated Import page is the chosen location for workbook uploads.

## STS report redesign

- The report follows the supplied STS form layout for Newmann 478 Trucking.
- The user selects a loaded truck and manually enters driver, helper, destination, truck plate number, and date prepared.
- Rows group motorcycles by DR number, or by a stored STS number when available; quantity is calculated per group.
- STS/DR Date comes from the imported DR date. Dispatched Date comes from the DISPATCHED movement. ETD and ETA remain blank.
- A future separate STS workbook import is still pending because its exact headers and matching fields are not yet available.

## Report status behavior

- The printable truck Report shows only motorcycles with an unfinished live truck scan.
- Received/completed scans are excluded from the printable Report.
- The Report does not include a separate status column.

## Truck plate mapping

- Truck 01 through Truck 16 are mapped in alphabetical order to the sixteen user-provided plate numbers.
- New Inventory scans store the selected plate number as the truck identifier.
- Existing `Truck 01` through `Truck 16` records are displayed using their mapped plate numbers.
- The printable Report automatically uses the selected truck plate and no longer asks for manual plate entry.

## Storage UI redesign

- Storage now follows the supplied design with a selected warehouse, stock summary, searchable inventory table, model/status filters, refresh control, and pagination.
- The redesign keeps the existing `/api/storage` endpoint and filters its returned records by the selected warehouse in the browser.

## Overview navigation redesign

- The new reference-style navigation was applied to Overview only as the first visual checkpoint.
- The header, Newman logo, navigation text, spacing, icons, and active underline were enlarged while preserving all existing routes and the authenticated Logout action.
- Other page navigation bars remain unchanged until the Overview design is approved.
- The Overview header was then matched to the supplied PNG design with a 110px desktop header, larger branding, `478 TRUCKING SERVICES CORPORATION` subtitle, and supplied icon assets for the navigation links.
- The header proportions were corrected to match the full Overview screenshot: compact 59px desktop header, smaller logo/icons/text, tighter navigation spacing, and a 940px content width.
- The approved Overview navigation is now shared across Overview, Inventory, Storage, Import, Report, Delivery Report, and STS through `static/css/navigation.css`.
- Added the supplied gold user icon for the authenticated Logout action; each page keeps its own active navigation tab.
- Applied the Overview typography and shared header styling consistently to all application tabs, including Roboto headings/navigation and Lora body text.
- Redesigned Storage to the supplied workspace layout with a warehouse selector, stock summary, searchable/filterable inventory table, refresh control, and pagination.
- Reduced the Inventory `Load or unload motorcycles` heading to the same compact scale as the Overview heading.

## Unload behavior

- Unloading is allowed for any known motorcycle that is not currently in the warehouse, including motorcycles previously marked `DISPATCHED`.
- Unloading a dispatched motorcycle removes its `DISPATCHED` movement records, changes its current status to `IN_WAREHOUSE`, and records a new `RECEIVED` movement.
- Unloading deletes all `inventory_scans` rows for that motorcycle so a later load/dispatch cycle creates only one dispatch-history entry.
- Live Truck Load now shows one table per truck with one `Dispatched` button in the truck header; dispatching applies to every active motorcycle on that truck and does not require a destination.
- Overview departure charts now count dispatches by the warehouse the motorcycles departed from (`from_location`), while All warehouses counts all dispatches.
- Overview chart now counts permanent `LOADED` movements created when motorcycles are scanned onto trucks, grouped by the warehouse they came from.
- Overview chart automatically uses the current calendar year for its January-December heading, full-year label, and API data filter.
- Overview now matches Storage's larger warehouse-page sizing, and Overview/Storage explicitly use Roboto for headings and controls with Lora for body content.
- Inventory now matches the larger Storage/Overview sizing and uses Roboto for headings and controls with Lora for body content and tables.
- Report now has a larger web-only preparation form matching the application styling; the existing printable STS layout remains unchanged for print.
- Report print layout now expands the STS header and table to the full printable page width to reduce unused space on the right.
- Shared navigation is now slightly larger across all tabs, with a taller bar, larger icons, text, logo, and link spacing while retaining responsive mobile sizing.

## Windows installer

- The user chose a Windows installer with a desktop shortcut and a fresh database on the new host PC.
- Starting the shortcut opens a host window and browser; closing the host window stops the server for other laptops.
- The installer keeps the database in the Windows user's local application data rather than bundling the current project database.
