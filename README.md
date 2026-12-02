# South Korea EPS 4.0.4 (NEXTgroup) — 2035 NDC 61% Reduction Scenario

This is Energy Innovation (EI)'s **South Korea Energy Policy Simulator (EPS) 4.0.4**, calibrated by NEXTgroup
to Korea's national greenhouse gas inventory and energy statistics.
NEXTgroup used this model for the **electricity demand outlook** in
**[NEXT Electricity Outlook 2026](https://nextgroup.or.kr/ko/research/publications/74036a0d-9e3d-4f70-bf2d-c56f436f9a7f)**.

This model (EPS v4.0.4) does **not include electricity demand from AI data centers (AIDC) or other mega-projects.**
The latest model that includes them (EPS v4.0.7) is available in the EPS web version → <https://energypolicy.solutions/home/southkorea/en>

---

## 1. Scenario — 2035 NDC 61% Reduction

| | |
|---|---|
| File | `2035NDC_61pct_reduction.cin` (policy lever settings) |
| Implementation schedule | `InputData/plcy-schd/FoPITY/FoPITY-6.csv` (selected by the first line of the cin file, `Policy Implementation Schedule Selector = 6`) |
| Target | 2035 net emissions 61% below 2018 (289.5 Mt CO₂e). The EPS does not model international mitigation (34.0 Mt), so results are compared with the **domestic target of 323.5 Mt** |
| Design | Reflecting the government's major carbon reduction policy plans, policy lever values are set to meet the sector-level 2035 NDC emission targets. No carbon tax is used |

**Main policy levers by sector**

| Sector | Main policies (EPS levers) |
|---|---|
| Power | Renewable portfolio standard (`Renewable Portfolio Std Percentage`) · lower permitting and grid-connection costs for renewables · generation and construction subsidies · ban on new coal plants · early coal retirement |
| Transportation | Zero-emission vehicle (ZEV) purchase subsidies · ZEV sales mandate (`Additional Minimum Required ZEV Sales Percentage`; ZEV = battery-electric and hydrogen) · more EV chargers · reduced vehicle travel |
| Buildings | Electrification of new buildings · green retrofits of existing buildings · energy efficiency standards · distributed solar |
| Industry | Electrification of industrial fuel use · hydrogen-based steelmaking · clinker substitution in cement · equipment efficiency · additional industrial CCS |
| Agriculture & waste | Rice paddy water management · low-methane livestock feed · diet shift · reduced product demand · methane capture and destruction |
| Carbon sinks, CCUS & hydrogen | Forest management, afforestation and restoration · wetland restoration · shift to green hydrogen · direct air capture (DAC) |

**Results — net emissions (Mt CO₂e, `Output Total CO2e Emissions`)**

| Scenario | 2021 | 2030 | 2035 | 2040 | 2050 |
|---|--:|--:|--:|--:|--:|
| BAU (no policy) | 685.2 | 578.4 | 518.0 | 510.7 | 512.0 |
| 61% reduction | 685.2 | 467.9 | **323.8** | 270.3 | 211.1 |

In 2035, net emissions in the 61% reduction scenario are 323.8 Mt, within 0.1% of the domestic target of 323.5 Mt.
For the electricity demand projections, see the report.

> These figures were calculated with **Vensim DSS 10.4** when the report was prepared. Running the model with Vensim 11.x
> gives small differences in the power sector (generation mix) — in NEXTgroup's rerun, 2035 net emissions in the
> 61% reduction scenario are 322.0 Mt (−0.6%).

---

## 2. Folder Contents

| File | Description |
|---|---|
| `EPS.mdl` | The model (text format, for Vensim Pro and DSS) |
| `EPS.vpmx` | Published version of the same model (opens in the free Vensim Model Reader) |
| `InputData/` | Input data. The model reads the **csv** files; the xlsx files in the same folders are the editable sources used to produce them |
| `2035NDC_61pct_reduction.cin` | Policy levers for the 61% reduction scenario |
| `CreateDataLoggingScript.py` | Generates a Vensim command script (.cmd) for batch runs (DSS only) |
| `OutputVarsToExport.lst` | Output variables to export in batch runs |
| `WebAppData.xlsx` | Policy and graph settings for the web version |
| `ReadMe.docx` | EI's original read-me |
| `License.txt` · `LICENSE` | License (GNU GPL v3) |

---

## 3. How to Run

### 3-1. Install Vensim

The EPS runs in **Vensim**. Supported editions: **Model Reader (free), Pro, and DSS** (PLE and PLE Plus are not supported).

- If you are new to Vensim, download the free **Vensim Model Reader** → <https://vensim.com/download/>
- These instructions are for Windows.

### 3-2. Run in the Vensim interface (all editions, including Model Reader)

1. Download this repository (`git clone`, or **Code → Download ZIP** on GitHub).
   Keep the `InputData/` folder next to the model files — the model reads its csv files every time it runs.
2. Open `EPS.vpmx` in Vensim (Pro and DSS can also open `EPS.mdl`).
3. **BAU (no policy)**: Enter a name (e.g., `BAU`) in the **Run Name** box on the toolbar and click **Simulate** (▶).
4. **61% reduction scenario**: In the simulation setup, select `2035NDC_61pct_reduction.cin` as the **Changes** file,
   change the Run Name (e.g., `NDC61`), and click Simulate.
5. To view results, select a variable and use the graph and table tools, or load both runs to compare them.

> Do not keep the csv files in `InputData/` open in Excel or other programs while the model runs.
> Vensim cannot read files that are open, and the run will stop.

---

## 4. Credits and License

- Original model: **Energy Innovation, LLC** — Energy Policy Simulator. <https://energypolicy.solutions>
- Calibration for Korea and scenario: **NEXTgroup** — <https://nextgroup.or.kr>
- License: **GNU GPL v3**, same as EI's original model (`License.txt`).
