# Income & low-income maps (Census 2021, income year 2020)
Files: ontario_income_cd.png, ontario_lowincome_cd.png, gta_income.png, gta_lowincome.png
Data CSVs: ontario_cd_income_lowincome_census2021.csv (49 CDs), gta_csd_income_lowincome_census2021.csv (27 CSDs in Durham/York/Toronto/Peel/Halton),
toronto_nbhd_income_lowincome_census2021.csv (158 neighbourhoods)
Scripts: build_income_data.py (extract), map_income.py (render)
Measures: median after-tax household income (2020 $); prevalence of low income, LIM-AT (% of persons in private households).
Sources:
- StatCan 98-10-0057-01 https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=9810005701
- StatCan 98-10-0103-01 https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=9810010301
- City of Toronto Neighbourhood Profiles 2021 (raw/profiles.xlsx) https://open.toronto.ca/dataset/neighbourhood-profiles/
- Boundaries: StatCan 2021 cartographic boundary files (CD, CSD layers) via https://geo.statcan.gc.ca/geo_wa/rest/services/2021/Cartographic_boundary_files/MapServer ; Toronto 158 neighbourhoods (City of Toronto)
Missing: Mississaugas of Scugog Island and Chippewas of Georgina Island (First Nations reserves) - no published values; hatched.
T1FF (tax-filer) small-area data for 2023 exists (Community Data Program tables F-18/F-19/F-20 etc. by CD/CSD/CT) but is members-only; public StatCan T1FF tables (11-10-0018/0009/0017/0020) only go to CMA/CA level (latest 2023), so not used.
