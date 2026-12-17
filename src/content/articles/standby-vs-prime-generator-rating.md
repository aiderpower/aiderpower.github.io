---
title: "Standby vs Prime Power: Why Two Generators With the Same kW Are Not the Same Machine"
seoTitle: "Standby vs Prime Generator Rating (ESP vs PRP Explained)"
description: "Same kW, different price — usually the duty rating. See how ESP, PRP, COP and DCP differ and how to choose the right one."
category: "Duty & Ratings"
tags: ["Standby Power", "Prime Power", "ESP", "PRP", "ISO 8528", "Generator Sizing"]
author: "Aider Power Engineering"
authorBio: "Aider Power Engineering is the technical team of Aider Power, the Xiamen operations center of Kangwo Holding. Ratings and sizing guidance follows ISO 8528-1 and manufacturer-published documentation."
standardReference: "ISO 8528-1:2018"
standardUrl: "https://www.iso.org/standard/68539.html"
publishDate: 2026-12-17
updatedDate: 2026-12-17
heroImage: "/images/kb/105-06-generator-exhaust-system.webp"
heroAlt: "Industrial diesel generator installation showing engine and exhaust system"
featured: true
draft: false
---

Two generators are quoted at 500 kW. One is noticeably cheaper. A buyer assumes the cheaper one is a discount and the dearer one is a markup — but in many cases they are not being asked to compare the same machine. One figure is a standby rating; the other is a prime or continuous rating. The numbers look identical on a quotation line and describe completely different operating duties.

Getting this distinction wrong does not just cost money at purchase. It leads to engines that age early, cylinders that glaze, warranties that are refused, and sites that lose power when they needed it most. This guide explains what each rating under ISO 8528 actually means, why the same physical set carries different numbers under different ratings, and how to choose the duty that matches your site.

## The Short Answer: Which Rating Do I Need?

**Standby power (ESP) is an ISO 8528 rating for emergency use, limited to about 200 operating hours per year at variable load, with no overload capability.** Prime power (PRP) is the ISO 8528 rating for unlimited hours at variable load with a 24-hour average capped near 70% and 10% overload available. These are definitions, not marketing labels — which is why a set's nameplate carries different kW figures under each.

If the grid is reliable and the set only runs during outages — roughly 200 hours a year or less, at variable load — specify **standby (ESP)**. If the set is the regular power source for a site with an unstable or absent grid, running variable load for unlimited hours, specify **prime (PRP)**. If the load is constant and the machine runs around the clock, specify **continuous (COP)**. A Tier III or Tier IV data centre normally uses a dedicated **data centre power (DCP/DCC)** rating with N+1 or 2N redundancy.

Choosing between these is a question about how many hours the machine runs, whether the load is constant or changing, and how reliable the grid is — not a question about which number looks larger on the datasheet.

## The Five ISO 8528 Duty Ratings

**ISO 8528-1:2018 defines five duty ratings for generator sets — ESP (emergency standby), PRP (prime), LTP (limited-time), COP (continuous) and DCP (data centre power) — each with its own limits on annual hours, load type and average load.** Understanding the columns is the fastest way to read a specification sheet honestly. The definitions below follow [ISO 8528-1:2018](https://www.iso.org/standard/68539.html) (Edition 3, confirmed current after its 2023 review); always verify the exact unit against the engine manufacturer's documentation.

| Rating | Full name | Annual hours | Load type | 24 h average load | Overload | Typical buyer |
|---|---|---|---|---|---|---|
| **ESP** | Emergency Standby Power | ≤ 200 h | Variable | ≤ 70% | None | Hospital, office, fire service, data centre backup |
| **PRP** | Prime Power | Unlimited | Variable | ≤ 70% | 10%, 1 h in 12 (≤ 25 h/yr) | Construction site, mine, weak-grid facility |
| **LTP** | Limited-Time Power | ≤ 500 h | Constant | 100% | None | Peak shaving, demand response |
| **COP** | Continuous Power | Unlimited | Constant | 100% | None | Remote plant, oil field, island microgrid |
| **DCP** | Data Centre Power | Unlimited | Variable or constant | No 70% cap | None | Tier III/IV data centre |

Four points matter more than the rest:

1. **For the same engine, ESP is the largest number and COP the smallest** — typically a 10–17% spread, with no fixed conversion factor between them.
2. **The PRP "70%" is a 24-hour average load limit, not a power ceiling.** A 500 kW PRP set can deliver 500 kW for a period, but its average over 24 hours should stay near 350 kW.
3. **Only PRP has a defined overload capability** (10% for one hour in twelve, capped at around 25 hours a year). The other ratings have none.
4. **A genset rating is always below the engine rating** — the alternator rating deducts parasitic loads such as the fan, charge alternator and air filter, typically 5–10%.

That last point is a frequent source of confusion. A person comparing an engine's published output with a generator set's nameplate is comparing two different things before the duty rating is even considered.

## Why the Same kW Figures Carry Different Prices

When two sets are quoted at the same kW but at very different price points, the rating is only one of three usual causes:

- **Duty class.** An ESP-rated 500 kW machine is built and warranted for short, light-duty running. A PRP or COP machine of the same displayed kW must sustain far more operating hours at higher average load; the engineering margin, cooling and component spec reflect that.
- **Engine brand and origin.** The engine is roughly 60–70% of a set's cost and determines service life and fuel consumption. Well-known premium engines and equivalent regional brands are not the same product, even at matched output.
- **Parasitic load deductions.** Different manufacturers deduct cooling and auxiliary loads differently. Two "500 kW" nameplates can represent different engine sizes underneath.

A fair comparison therefore has to be **the same duty rating, under the same ambient and altitude conditions, with the same alternator and control specification**. A quotation that omits the duty rating is not a comparable quotation — ask for it in writing before comparing numbers.

## Can a Prime Generator Run at Full Load?

Yes, for a period — but not continuously as a normal operating point. PRP's defining constraint is a 24-hour average load of about 70%. Running a prime-rated set at 100% around the clock moves it outside the rating it was sold under and into continuous-duty territory, where a COP rating applies.

This is why "can a prime generator run at full load" and "should it" have different answers. The machine will physically do it; the rating, the service interval and the warranty may not cover it. If your site genuinely needs constant full output, specify COP from the start rather than buying PRP and running it beyond its definition.

<img src="/images/kb/105-06-generator-exhaust-system.webp" alt="Diesel generator engine and exhaust installation at an industrial project" loading="lazy" class="rounded-lg w-full my-6" />

## Standby Rating and the Low-Load Problem

A standby set is a poor choice for a site with frequent or long outages. ESP assumes short, occasional runs at variable load with a 70% average ceiling. In a location with daily load shedding or multi-day grid failures, a set sold as "500 kW standby" may be asked to carry real load for hundreds of hours a year — far beyond ESP's 200-hour envelope.

Running a large set lightly loaded is its own problem. Sustained operation below roughly 30% load can cause wet stacking: unburned fuel and soot deposit in the exhaust, cylinder walls glaze and output falls. The remedy is correct sizing to the real load profile, or a parallel configuration that keeps each running unit in a useful operating band. Our guide on [wet stacking and low-load running](/articles/diesel-generator-wet-stacking-low-load/) covers the field signs and remedies in detail.

## Prime Power and Weak-Grid Sites

PRP is the usual answer where the grid is unreliable but the load varies — a factory that shifts production between grid and generator, a construction site, or a mine. Its 10% overload allowance is useful for motor starting, which is one reason prime-rated sets are specified for sites with large pumps or compressors.

The practical question is the daily pattern. Log the running load, the largest motor to start, and how both change by hour. If the average sits near 70% of the nameplate with occasional peaks, PRP is a sensible match. If the load is nearly constant and the set runs continuously, move to COP.

## Continuous Power and Remote Sites

COP assumes constant load and unlimited running hours, with no overload allowance. It is the rating for an off-grid plant, an oil field or an island microgrid — places where the generator *is* the grid rather than a backup to it. Because the duty is severe, the cooling system, alternator and service intervals are specified accordingly. A standby-rated set is not an economical substitute here; it simply moves the cost into premature failure.

## Data Centre Power (DCP) and Redundancy

Since the 2018 revision of ISO 8528, DCP/DCC addresses data centres specifically. Unlike ESP and PRP, it does not impose the 70% 24-hour average ceiling, reflecting how backup sets in Tier III and Tier IV facilities are actually operated and tested.

A data centre decision is rarely about a single machine. Capacity is usually arranged with N+1 or 2N redundancy, with parallel control, fast transfer and periodic load-bank testing. The set must accept load quickly and hold voltage and frequency with nonlinear IT loads — which is why alternators with permanent magnet excitation (PMG) are commonly specified for UPS-fed loads. Sizing from IT load alone is not enough: use a measured profile and include redundancy in the calculation.

## Sizing for Nonlinear Loads and Starting Surge

Two effects routinely cause a correctly rated set to appear undersized:

- **Nonlinear loads.** With a UPS upstream, the usable capacity of a set can fall to roughly 60–75% of nameplate depending on rectifier type. A 6-pulse SCR rectifier has the largest effect; a high-frequency IGBT front end the least. This is an alternator and control question as much as a kW question.
- **Motor starting surge.** A direct-on-line motor can draw two to three times its running kVA at start. The sizing case is therefore the larger of the steady-state case with margin and the starting case with the largest motor at its starting factor. Our [generator sizing tool](/sizing-calculator/) walks through this calculation.

Both effects argue for sizing from a measured load survey, not from a nameplate total.

## How to Read a Quotation Before You Compare Prices

Before putting two quotes side by side, confirm the following in writing:

1. **Duty rating** — ESP, PRP, LTP, COP or DCP, with annual hour and load assumptions.
2. **Engine make and model**, and the genset output after parasitic deductions.
3. **Alternator** — brand, excitation type (brushless or PMG), and voltage regulation class.
4. **Ambient and altitude conditions** assumed, and the derating applied. Above roughly 40 °C and at altitude, output falls; a quote without stated conditions is not comparable.
5. **Control and transfer scope** — manual, auto-start, ATS, or paralleling.
6. **Reference standard** — the ISO 8528 rating, and any project standard such as NFPA 110 for emergency systems.

Once these are equal, a price difference reflects a real difference in product. Until they are equal, the kW figure alone tells you very little.

## Frequently Asked Questions

### Is standby power the same as peak power?

No. Standby (ESP) is an emergency duty limited to about 200 hours a year at variable load. Peak or limited-time power (LTP) is a planned duty up to 500 hours a year at constant load, used for peak shaving. They are different ratings with different purposes.

### Why is the ESP number bigger than the COP number for the same set?

The ratings assume different operating severity. ESP allows short, occasional running at lower average load, so more output can be claimed from the same hardware. COP assumes continuous constant load, so the sustainable output is lower. The spread is typically 10–17% and has no fixed conversion factor.

### Can I use a standby-rated generator for a construction site?

Only if the site's running hours and load pattern genuinely fit ESP. Construction sites with daily operation normally need prime power. Using a standby set beyond its duty is a common cause of early failures and warranty disputes.

### What does the 0.8 power factor on a datasheet mean?

Most diesel generators are rated at 0.8 lagging power factor, so kW = kVA × 0.8. A 625 kVA set at 0.8 pf is rated 500 kW. Comparing kVA figures without checking the power factor — or comparing kW to kVA — produces misleading conclusions.

### How do ambient temperature and altitude affect the rating?

Output falls as air density drops. As a general guide, expect a reduction of roughly 3–5% per 300 m of altitude, and a further 3–5% for every 5 °C above about 40 °C. Always use the engine manufacturer's published derating curve for the exact unit rather than a rule of thumb.

---

Need help choosing the duty rating for your site? [Send us your load profile and operating hours](/contact/) and we will return a rating range with configuration notes.
