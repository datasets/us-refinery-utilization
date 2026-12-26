# Provenance

The workbooks behind two of the EIA's weekly tables, from https://www.eia.gov/dnav/pet/xls/, gzipped: PET_PNP_WIUP_DCU_NUS_W.xls (refinery inputs and utilization) and PET_CONS_WPSUP_K_W.xls (product supplied). Weeks to 18 December 2026.

- `pet_cons_wpsup_k_w.xls.gz` (sha256 b95821e08d332599034836b905c046b76c8ca24213872b4bb9876034e3e9df7f)
- `pet_pnp_wiup_dcu_nus_w.xls.gz` (sha256 79d57e13eb2b858879d08c515630a343960935c4cbee2831d6905ccb7dbe9213)

Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. They are a snapshot; the scheduled job updates `data/` only.

Licence (https://www.eia.gov/about/copyrights_reuse.php): US government publications are in the public domain and not subject to copyright protection; the EIA asks to be credited with the date.

Changes made: nine columns from the two workbooks, from the week of 8 February 1991, the first with figures for each main fuel; millions of barrels a day instead of thousands. No figure altered. The EIA gives no total use for the week of 3 May 1991.
