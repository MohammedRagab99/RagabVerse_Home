# Ragab Home Atlas

Editable apartment study with existing/proposed/compare views, original evidence archive, and Home Assistant and MQTT adapters.

Serve `dist` using a local static HTTP server (for example `python -m http.server 8766 --directory dist`). Do not open index.html directly: module/data loading requires HTTP.

## Editing
Use Edit layout for room finishes, height, notes, vertices, openings and furniture. Furniture can be dragged or positioned numerically. Edits are stored in the current browser only. Export project creates a portable JSON backup; Import restores it. Undo/redo lasts for the current session. The shipped source model is `dist/data/project.json`.

## Evidence and accuracy
288 photos, 90 PDF pages, 15 Word documents, one workbook and six extracted chat conversations are included. Source plan areas are preserved separately from approximate traced polygons. Height is 2.85 m per the user's instruction. Opening vertical dimensions, floor level changes and furniture placement are provisional. Bedroom folder correspondence is explicitly provisional. This is an editable visual reconstruction, not a verified as-built survey.

## IoT
Demo runs without network/device control. Select Home Assistant with its `/api/websocket` endpoint or MQTT with a broker WebSocket listener. Hosted HTTPS requires WSS. Enter credentials per session; they are not exported or persisted. Configure actual entity IDs or exact state/command topics and explicitly enable physical commands. State feedback, not successful publishing alone, updates live device values. ESP32/Arduino firmware and broker/HA configuration are external to this website. Hardware testing requires the user's configured systems.

## Source files
`app.js` UI/editor, `scene.js` Three.js model, `iot.js` protocol adapters, `style.css` responsive layout. Vendor libraries are bundled with licenses. `prepare.py` reconstructs assets/data from the adjacent original workspace corpus and is not required to run the site. Keep original files when re-running it.

## Revised plan and shared-wall topology
The user confirmed that the latest attached plan controls geometry and openings; the corrected written report supplies finishes and lighting only. Eleven spaces remain, including the WC and shared stairwell. Unlabelled exterior gaps are not modelled as rooms. Compass: top West, right North. The latest image was manually traced at a provisional 50 pixels/metre; original dimension references and areas remain separate.

Walls are assembled once from a world-coordinate boundary network. Adjacent rooms share one opening, frame and leaf. Tests assert seven physical hinged doors, two sliding openings and one reception/hall passage, with all seven hinged doors associated with both adjoining rooms. Corners receive closed caps, and skirting is interrupted at openings.

## Ceiling guide and latest photo corrections
Revision 7 applies the latest ceiling guide: slab 285 cm; suspended underside 272 cm; floating islands in reception/studio; 40 cm bedroom trays with exposed 285 cm centre; flat MR ceilings in wet rooms; no suspended ceiling in balcony/stairwell. Lip, recess, shadow gap and curtain pocket dimensions are editable. The guide's cellar and inconsistent area totals are not adopted because the confirmed plan has no cellar. 59 proposed fixtures follow explicit guide room counts, with living/studio counts retained from the prior lighting report; stairs use 2 of the stated range 2–3. Strip quantities remain source estimates.

Balcony rail sections follow the chamfered exterior, with low masonry curb, horizontal rails, upper beam and the existing cupboard. Stairwell includes opposing flights, central mesh lift enclosure and red landing door based on photos. Heights, rise/run and lift dimensions remain approximate.

Studio furniture follows المكتب .docx: oak #B08D57, charcoal #4A4947, off-white #F3EFE6, 180×80×75 cm desk, illuminated book niche, library 240×20 cm. Library height was adapted from 285 to 270 cm to clear the new ceiling; this is explicitly documented in room notes. Plan compass controls placement.

Arabic/English interface and light/dark appearance have persistent browser preferences. Original source texts and technical IDs remain untranslated. Interior explorer supports room viewpoints and keyboard/touch movement, without collision physics. Rendering is a procedural visual reconstruction, not photogrammetry.

Validation: test-walls.mjs (shared openings and no overlapping wall intervals), test-ceilings.mjs (contained outlines, ceiling levels, fixture positions, library clearance), test-iot.mjs (mock HA/MQTT authentication, subscriptions, command gating and state feedback). No physical IoT hardware was connected.

Publishing is currently blocked by HTTP 403 from the Sites Git upload endpoint. The private Site identity is retained; no successful live deployment has been reported. Local files remain complete.
Previous-revision browser edits are preserved under the Previous edits export control when a new source revision is loaded.


## Mobile and detailed dimensions
Run Start-Home-Atlas.ps1 to start the static home-Wi-Fi server in the background. The current phone URL is http://192.168.1.10:8766/ (same Wi-Fi, computer running). Router DHCP can change this IP. This is LAN access, not internet hosting. The running server process ID is stored in server.pid. Browser edits are independent on each device; use project export/import to transfer them.

Detailed dimensions opens a vector drawing with every wall segment, opening offsets/widths/sills/heights, source plan dimensions and vertical ceiling/floor datums. Select any room or whole-apartment overview; SVG export preserves a printable vector diagram. Wall dimensions derive from the editable traced geometry and are not survey-certified.
