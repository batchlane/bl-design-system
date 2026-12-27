# Phase 1 cross-review before app integration

Local snapshots by subject, without remote verification. Ecosystem #18 4010605, #19 13381e8, #20 d386999 and design #8 26a4cc0.

## 1. Producer and accounting

Block posting. #18 expects workforce.production.completed, UUID event_id/bl_one_org_id/source_id/correlation_id, producer, occurred_at, schema_version, source_revision and payload. #19 workforce.output.v1 uses opaque id/tenant/trace/cause, source, partition, at and data (event replaces id on delivery). Its Books projection of job/product/qty/unit omits warehouse, lot and revision. Agree a verified org and ID mapping, job → work_order_id, product → sku and integer pcs → decimal strings with validated units. Reject missing mappings. Keep #18 fresh human approval before v1 posting.ts and inventory.ts effects. #19 subscription alone cannot authorize posting.

## 2. Delivery and identity

Block direct consumption. #20 workforce.stage-output.v1 projects workforce.fulfillment-output.v1 with org_id/event_id/allocation_id/revision and cumulative accepted_total in piece. #19 sends order/line/product and incremental qty in pcs for final press_pack. Agree terminal stage and allocation mapping. Replace only newer snapshots. Adding 23 then 25 would count 48. Keep worker identity private. #18 books.stock.delta carries signed delta, warehouse, movement and sequence, unlike #19 books.stock_added.v1 positive qty. Define reversal and gap recovery before enabling mirrors. Retry a failed delivery only.

AI v1 25c9783 src/features/chat/workflow.ts accepts crm. #19 receipt uses networks. #8 maps the display name. Normalize crm, bl-crm and bl-networks to one Networks badge, retain supplied routes and adapter IDs. No agreed transport rename. Confirm service key before registration.

## 3. Operator density

Compare v1 Workspace.tsx screens with #8 at 1280×720 and 390×844 before signoff. Books 8944fef should fold Refresh into the ledger row. Drive e88def7 Explorer.tsx should reuse its aside for preview. Replace padded CRM e1e74dc cards with #20's 12 visible rows at 1366×768. Keep Workforce d1e6a2a disclosures and collapse grid navigation. AI 25c9783 needs inline review and collapsed receipts above the composer. Reject fixed banners, permanent metrics and stacked drawers. Check first content offset, visible count, keyboard return and 44px touch controls against v1. Rendered app parity remains open.
