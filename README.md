# Where Should Intel Build a Data Center?

A Tableau and Python analysis of hourly 2022 US electricity data across 13 regions. It asks which region best combines surplus power, renewable generation, and stable supply.

This is a portfolio project from the Global Career Accelerator, with a brief co-designed with Intel's Sustainability Team. It is coursework, not work performed for Intel.

**Recommendation: Northwest (NW).** It has the second-largest surplus (+21.7M MWh), the highest renewable share (52.3%), and the steadiest daily demand and generation of any region. Central (CENT) is the runner-up.

## Findings

**Five of 13 regions generate more than they use.**

![Net production by region](charts/net_production.png)

**NW and CENT are the only net producers in the top three for renewables.** California is third but has the largest deficit.

![Renewable share by region](charts/renewable_share.png)

**Northwest renewables are steady.** Output varies 1.4x across the day, compared with 3.9x in solar-heavy California. Hydropower is NW's largest source (35%).

![Renewable generation by hour](charts/renewable_by_hour.png)

## Risks

- NW ran a deficit in November and December.
- Most of NW's surplus comes from generation-only balancing authorities, so local availability would need confirming.
- Hydropower depends on water conditions.
- CENT's surplus is smaller but positive every month. About a third of its generation is coal.

![Northwest supply and demand](charts/nw_supply_demand.png)

## Method

- Net production = net generation - demand
- Renewable share = (wind + solar + hydropower and pumped storage) / net generation
- Stability = standard deviation / mean of daily totals
- About 549,000 hourly rows by balancing authority, 2022 only. Missing values are ignored in sums.

The Tableau dashboard uses calculated fields, a day/week/month parameter, and region filters. `analysis.py` reproduces the charts above.

## Run it

The data ships with the course workbook and isn't included here. Place `energy_dataset.csv` in `data/`, then:

```bash
pip install pandas matplotlib
python3 analysis.py
```
