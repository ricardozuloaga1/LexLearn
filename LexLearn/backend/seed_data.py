"""
Seed script to populate database with initial modules and questions
"""
from app import create_app, db
from app.models import Module, Question

app = create_app()


# LexLearn course content based on:
# "Legal Counsel's Treatise on Energy Trading: Environmental Commodities,
#  Power Markets, and Regulatory Compliance"
#
# The modules below are structured to cover the entire document, with each
# module focusing on a coherent topic area. Questions (MCQ + free-text)
# are designed to test both recall and application of the concepts.

SAMPLE_MODULES = [
    # Module 1 – Role of Legal Counsel & Firm Ecosystem
    {
        "title": "Role of Legal Counsel & Firm Ecosystem",
        "slug": "role-legal-counsel-firm-ecosystem",
        "short_description": "Hybrid business model, principal vs. broker, swap dealer risk, and affiliate rules.",
        "long_description": (
            "Covers the role of Legal Counsel within a diversified energy transition "
            "firm, including the hybrid business model (trading, capital advisory, "
            "asset ownership), principal vs. agency risk, swap dealer thresholds, "
            "and affiliate conduct rules."
        ),
        "reading_content": """# Role of Legal Counsel & Firm Ecosystem

Legal Counsel in an energy transition financial services firm operates at the
intersection of **physical commodity law**, **financial derivatives regulation**,
and **corporate governance**. Unlike a traditional utility legal department,
which may focus on rate proceedings and physical infrastructure, counsel to a
liquidity provider and market-maker sits much closer to capital markets,
environmental policy, and proprietary trading.

The attorney effectively acts as a **risk architect**: designing contractual
and regulatory frameworks that allow the firm to act as a *principal* in
fragmented, sometimes opaque, environmental and power markets, without
violating regulatory boundaries or exposing the balance sheet to unmanaged risk.

## 1. Hybrid Business Model

Many firms are organized into three integrated but legally distinct verticals:

1. **Commodity Transactions (Trading)** – the principal trading desk, buying and
   selling RECs, carbon offsets, power, gas and related products.
2. **Capital Advisory (Investment Banking / Finance)** – a financing arm that
   arranges tax equity, debt and structured capital for projects.
3. **Asset Ownership (Development / IPP)** – affiliated entities that own and
   operate generation or fuel assets.

Understanding the legal boundaries between these verticals is a first-priority
task for incoming counsel.

## 1.1 Commodity Transactions: Principal vs. Broker

On the **Commodity Desk**, the firm frequently acts as a *principal* rather than
an introducing broker. Acting as principal means:

- The firm **takes title** to commodities (e.g., RECs, offsets, power) and holds
  them on its own balance sheet.
- The firm therefore bears **counterparty credit risk**: if a buyer or seller
  defaults, the firm may be left with an unwanted position or an obligation to
  cover downstream trades.

Legal implications include:

- Negotiation of robust **Master Trading Agreements** (ISDA, EEI, NAESB) with:
  - Independent Amount (initial margin) and variation margin mechanics.
  - Cross-default and Material Adverse Change (MAC) clauses.
- Monitoring **Dodd-Frank** and **Volcker Rule** implications, especially:
  - Tracking the firm's gross notional **swap dealing** activity against the
    current **$8 billion de minimis threshold** for Swap Dealer registration.

## 1.2 Capital Advisory & Deal Structuring

The **Capital Advisory** vertical structures tax equity, debt and mezzanine
financing for energy projects. Legal counsel:

- Drafts **engagement letters**, NDAs and fee arrangements.
- Advises on the **capital stack** and investor expectations.
- Coordinates with the trading desk to structure **revenue hedges** such as:
  - Long-term PPAs.
  - Fixed-price REC or carbon swaps.

A key goal is to ensure that offtake and hedge agreements are **bankable**—
containing terms (e.g., creditworthy guarantors, curtailment protections) that
tax equity and lenders require.

## 1.3 Asset Ownership & Affiliate Rules

Where the firm also owns assets (e.g., through a sister company), strict rules
govern interactions between the asset-owning affiliate and the trading entity.
Under FERC standards of conduct and anti-manipulation rules:

- There must be **information barriers** between asset management and trading.
- Shared personnel may be designated **No-Conduit Employees**, trained not to
  pass non-public, market-sensitive information between affiliates.

Violations (e.g., trading on non-public outage or interconnection data) can
trigger severe enforcement under FERC's anti-manipulation authority.

## 1.4 Data, Analytics & Legal Risk

Proprietary research, market intelligence and price data are core to the
business model, but they create legal issues around:

- **Intellectual Property** – drafting data subscription and license agreements
  to protect IP while limiting liability for client trading losses.
- **Market Manipulation / Misrepresentation** – ensuring that published market
  commentary and client communications are accurate, not misleading, and do not
  constitute fraudulent attempts to move indices or market prices.
""",
        "order": 1,
        "questions": [
            {
                "type": "mcq",
                "prompt": "In the firm's hybrid business model, which three verticals must Legal Counsel understand and keep legally distinct?",
                "options": [
                    "Commodity Transactions, Retail Sales, and Human Resources",
                    "Commodity Transactions, Capital Advisory, and Asset Ownership",
                    "Asset Ownership, IT Services, and Compliance",
                    "Retail Brokerage, Insurance, and Asset Management",
                ],
                "correct_option_indices": [1],
                "explanation": "The treatise describes three key verticals: Commodity Transactions (Trading), Capital Advisory, and Asset Ownership.",
                "difficulty": "basic",
                "order": 1,
            },
            {
                "type": "mcq",
                "prompt": "Why does acting as a principal (liquidity provider) materially change the firm's risk profile compared to acting purely as a broker?",
                "options": [
                    "Because brokers cannot trade derivatives while principals can",
                    "Because principals take title and credit risk on their own balance sheet",
                    "Because principals are exempt from FERC jurisdiction",
                    "Because principals are prohibited from using master trading agreements",
                ],
                "correct_option_indices": [1],
                "explanation": "As principal, the firm holds positions on its own balance sheet and is directly exposed to counterparty default and market risk.",
                "difficulty": "basic",
                "order": 2,
            },
            {
                "type": "mcq",
                "prompt": "What is the current de minimis threshold under Dodd-Frank for determining whether a firm must register as a Swap Dealer (assuming no other exceptions)?",
                "options": [
                    "$50 million in gross notional swap dealing activity over 12 months",
                    "$1 billion in gross notional swap dealing activity over 12 months",
                    "$8 billion in gross notional swap dealing activity over 12 months",
                    "$100 billion in gross notional swap dealing activity over 12 months",
                ],
                "correct_option_indices": [2],
                "explanation": "The treatise highlights the $8 billion de minimis threshold for swap dealing activity.",
                "difficulty": "basic",
                "order": 3,
            },
            {
                "type": "free_text",
                "prompt": "Explain how Legal Counsel should approach information barriers and 'No-Conduit' rules when the firm owns generation assets through affiliates and also runs a trading desk.",
                "reference_answer": (
                    "Counsel must design and enforce functional separation between asset "
                    "management affiliates and the trading desk. Traders cannot receive non-"
                    "public, market-sensitive information such as outage schedules or "
                    "interconnection status. Shared employees need to be trained as 'No-"
                    "Conduit' personnel, with clear policies, logs and audits to ensure they "
                    "do not pass information across the wall. This is necessary to comply "
                    "with FERC standards of conduct and anti-manipulation rules."
                ),
                "explanation": "This tests your understanding of affiliate rules and information barriers under FERC standards of conduct.",
                "difficulty": "intermediate",
                "order": 4,
            },
            {
                "type": "free_text",
                "prompt": "Describe how Legal Counsel can use master trading agreements and credit support provisions to mitigate the incremental risks of acting as a principal liquidity provider.",
                "reference_answer": (
                    "Counsel negotiates and customizes ISDA, EEI and NAESB master agreements "
                    "with strong credit and collateral mechanics: Independent Amounts "
                    "(initial margin), variation margin, close-out and cross-default "
                    "provisions, material adverse change triggers, and parent guarantees. "
                    "They also align these terms with internal credit policies so that when "
                    "counterparty risk deteriorates the firm can lawfully demand collateral "
                    "or reduce exposure."
                ),
                "explanation": "Draws together the discussion of principal trading, credit risk and documentation tools.",
                "difficulty": "intermediate",
                "order": 5,
            },
        ],
    },

    # Module 2 – Renewable Energy Certificates (RECs)
    {
        "title": "Renewable Energy Certificates: Legal Physics & Markets",
        "slug": "recs-legal-physics-and-markets",
        "short_description": "Unbundling, property rights, compliance vs. voluntary REC markets, and registry mechanics.",
        "long_description": (
            "Explores RECs as environmental commodities, the legal fiction of "
            "unbundling, compliance and voluntary markets, the null power doctrine, "
            "and how registry systems govern title transfer and eligibility."
        ),
        "reading_content": """# Renewable Energy Certificates (RECs)

Renewable Energy Certificates (RECs) are the **property rights** to the
environmental and non-power attributes of one MWh of qualifying renewable
generation. They are the legal currency for renewable energy claims in
North America and are distinct from the underlying physical electricity.

## 2.1 Legal Physics of Unbundling

Once electricity enters the grid, it is physically indistinguishable regardless
of generation source. REC law creates a **legal fiction** that allows the
environmental attribute to be separated from the "brown" electron:

- **Bundled REC transactions** – the buyer purchases both energy and the REC
  together, typically via a long-term PPA.
- **Unbundled REC transactions** – the generator sells power into the grid but
  transfers the REC separately to another buyer, which may be in a different
  location or load zone.

Under FTC and state rules, if a generator sells the REC to a third party, the
remaining electricity becomes **null power** and cannot be claimed as green by
the power buyer.

## 2.2 Compliance vs. Voluntary Markets

RECs exist in:

- **Compliance markets (RPS)** – state Renewable Portfolio Standards require
  Load Serving Entities to procure a certain percentage of renewable energy.
- **Voluntary markets** – corporations and institutions purchase RECs to meet
  sustainability or Scope 2 goals.

Key legal concepts include:

- **Alternative Compliance Payment (ACP)** – a per-MWh penalty for failing to
  surrender sufficient RECs; it typically sets an economic price ceiling.
- **Regulatory Surplus** – voluntary buyers want assurance their RECs are not
  also counted toward a government's RPS target; contracts should represent
  that RECs are surplus to any regulatory requirement.

## 2.3 Registries and Title Transfer

RECs are tracked in electronic registries such as:

- WREGIS (Western US)
- NEPOOL GIS (New England)
- PJM GATS (Mid-Atlantic)
- M-RETS (Midwest)

Key points:

- **Title transfer** generally occurs when the REC is transferred in the
  registry system, not on contract signature alone.
- Registry **minting schedules** (e.g., quarterly) may constrain delivery
  obligations.
- **Inter-registry transfers** have eligibility and import/export rules; counsel
  must confirm that a transferred REC still meets the buyer's compliance or
  voluntary use case.
""",
        "order": 2,
        "questions": [
            {
                "type": "mcq",
                "prompt": "What does a single REC legally represent?",
                "options": [
                    "The ownership of a physical solar panel",
                    "The environmental attributes of 1 MWh of renewable electricity",
                    "The right to use the transmission grid",
                    "The avoided emissions from an energy efficiency project",
                ],
                "correct_option_indices": [1],
                "explanation": "A REC represents the environmental and non-power attributes of 1 MWh of qualifying renewable generation.",
                "difficulty": "basic",
                "order": 1,
            },
            {
                "type": "mcq",
                "prompt": "In most REC registries, when does legal title to a REC typically pass from seller to buyer?",
                "options": [
                    "On the trade date when the confirmation is signed",
                    "When the associated PPA is executed",
                    "When the REC transfer is confirmed within the registry system",
                    "When the buyer retires the REC for reporting",
                ],
                "correct_option_indices": [2],
                "explanation": "Contracts usually align transfer of title with confirmation of transfer in the registry, not just contract execution.",
                "difficulty": "intermediate",
                "order": 2,
            },
            {
                "type": "mcq",
                "prompt": "Which statement best describes 'Regulatory Surplus' in voluntary REC purchases?",
                "options": [
                    "RECs that are surplus to a seller's inventory limit",
                    "RECs that have expired and can no longer be used",
                    "RECs that are not also counted toward a government's compliance target",
                    "RECs that are double-counted by design",
                ],
                "correct_option_indices": [2],
                "explanation": "Voluntary buyers want assurance that RECs are not simultaneously used to satisfy a regulatory obligation.",
                "difficulty": "intermediate",
                "order": 3,
            },
            {
                "type": "free_text",
                "prompt": "Explain the 'null power' doctrine and why it matters for corporate renewable claims.",
                "reference_answer": (
                    "If a generator sells the REC associated with a MWh of renewable power, "
                    "the remaining electricity is treated as 'null power' under FTC and "
                    "state guidelines. The buyer of the physical electricity alone cannot "
                    "claim to be using renewable energy, because the environmental attribute "
                    "has been transferred to the REC buyer. This doctrine prevents double "
                    "counting of environmental benefits and is critical when drafting PPAs "
                    "and REC sale agreements."
                ),
                "explanation": "Tests your understanding of unbundling, ownership of attributes and green marketing rules.",
                "difficulty": "intermediate",
                "order": 4,
            },
            {
                "type": "free_text",
                "prompt": "You are asked to review a REC supply agreement for a voluntary buyer. List at least three representations or covenants you would focus on to address compliance and greenwashing risk.",
                "reference_answer": (
                    "Key representations/covenants include: (1) that the RECs are validly "
                    "issued in the specified registry and meet the program's eligibility "
                    "criteria (vintage, technology, location, tier), (2) that the RECs are "
                    "free of encumbrances and have not been previously sold, retired or "
                    "counted toward any compliance obligation, i.e., they are 'regulatorily "
                    "surplus', and (3) that the seller will not make conflicting renewable "
                    "claims and will cooperate in providing documentation for the buyer's "
                    "reporting. Counsel may also seek indemnities for invalidation or "
                    "double counting."
                ),
                "explanation": "Connects REC contract drafting to compliance, marketing and litigation risk.",
                "difficulty": "advanced",
                "order": 5,
            },
        ],
    },

    # Module 3 – Carbon Markets
    {
        "title": "Carbon Markets: Compliance Systems & Voluntary Offsets",
        "slug": "carbon-markets-compliance-voluntary",
        "short_description": "California Cap-and-Trade, buyer liability, voluntary offsets, and enforcement themes.",
        "long_description": (
            "Covers compliance carbon systems such as California's cap-and-trade, "
            "the buyer liability problem, Golden credits, voluntary carbon markets, "
            "CFTC jurisdiction, and greenwashing litigation risk."
        ),
        "reading_content": """# Carbon Markets: Compliance & Voluntary

Carbon markets are broadly divided into:

- **Compliance systems** – such as California Cap-and-Trade (CCA), RGGI and the
  EU ETS, where regulated entities must surrender allowances or offsets.
- **Voluntary Carbon Markets (VCM)** – where corporates buy offsets to support
  climate goals outside a legal mandate.

## 3.1 Compliance Carbon: California Cap-and-Trade (CCA)

In CCA, emitters must surrender a mix of allowances and eligible offsets.
Offsets can be invalidated if:

- A project is found to be fraudulent, or
- There is a permanence failure (e.g., forest fire causing a reversal).

California uses **buyer liability**: if an offset is invalidated after sale,
the compliance burden (and penalty risk) remains with the buyer.

Market practice distinguishes:

- **Standard or buyer-liable credits** – cheaper, with buyers bearing the
  invalidation risk.
- **'Golden' credits** – more expensive, where sellers indemnify buyers or
  commit to replace invalidated credits.

## 3.2 Voluntary Carbon Markets (VCM)

The VCM deals in Verified Emission Reductions (VERs) issued by registries such
as Verra and Gold Standard.

Key legal points:

- The CFTC has asserted that voluntary carbon credits are **commodities** under
  the Commodity Exchange Act, giving it anti-fraud and anti-manipulation
  jurisdiction over the spot VCM.
- Increasing regulatory and civil scrutiny focuses on **greenwashing**:
  - Overstating permanence or additionality.
  - Using low-quality or double-counted credits to support 'net zero' claims.

Counsel must therefore treat offset marketing claims with the same discipline
as securities or consumer advertising.
""",
        "order": 3,
        "questions": [
            {
                "type": "mcq",
                "prompt": "What is the key legal feature of California's offset regime that creates 'buyer liability'?",
                "options": [
                    "Offsets automatically expire after one year",
                    "If an offset is invalidated, the compliance obligation remains with the buyer",
                    "Offsets can only be traded once",
                    "Offsets are not recognized in other cap-and-trade systems",
                ],
                "correct_option_indices": [1],
                "explanation": "Under CCA, invalidation risk travels with the credit, so buyers remain responsible even after purchase and retirement.",
                "difficulty": "intermediate",
                "order": 1,
            },
            {
                "type": "mcq",
                "prompt": "Why do 'Golden' credits typically trade at a premium to standard CCA offsets?",
                "options": [
                    "They have a longer vintage life",
                    "They are issued only for forestry projects",
                    "The seller provides indemnity or replacement protection against invalidation",
                    "They are exempt from CFTC jurisdiction",
                ],
                "correct_option_indices": [2],
                "explanation": "Golden credits shift invalidation risk back to the seller through indemnities or replacement covenants.",
                "difficulty": "intermediate",
                "order": 2,
            },
            {
                "type": "mcq",
                "prompt": "What jurisdiction has the CFTC asserted over voluntary carbon credits?",
                "options": [
                    "They are securities regulated solely by the SEC",
                    "They are not regulated at all",
                    "They are commodities subject to CFTC anti-fraud and anti-manipulation authority",
                    "They are banking products regulated by the Federal Reserve",
                ],
                "correct_option_indices": [2],
                "explanation": "The CFTC has treated voluntary credits as commodities, enabling enforcement against fraud and manipulation.",
                "difficulty": "basic",
                "order": 3,
            },
            {
                "type": "free_text",
                "prompt": "Draft the key elements of an indemnity clause that allocates offset invalidation risk in a California compliance carbon offtake agreement.",
                "reference_answer": (
                    "An indemnity clause might state that if any offset delivered under "
                    "the agreement is later invalidated by CARB, the seller will either "
                    "deliver replacement eligible offsets or reimburse the buyer for all "
                    "reasonable costs, penalties and damages arising from the invalidation. "
                    "It should define the invalidation events covered, the time period "
                    "during which the indemnity applies, caps or baskets (if any), "
                    "procedures for notice and defense, and clarify whether the remedy is "
                    "exclusive. The clause should also address how disputes over project "
                    "eligibility or methodology changes are handled."
                ),
                "explanation": "Connects buyer liability, Golden credits and practical drafting of risk allocation.",
                "difficulty": "advanced",
                "order": 4,
            },
            {
                "type": "free_text",
                "prompt": "List at least three legal or regulatory sources of 'greenwashing' risk when a firm markets voluntary carbon products or 'carbon neutral' services.",
                "reference_answer": (
                    "Sources include: (1) FTC 'Green Guides' and consumer protection law "
                    "prohibiting deceptive environmental marketing, (2) SEC climate and ESG "
                    "disclosure rules for public companies, and (3) CFTC anti-fraud and "
                    "anti-manipulation authority over carbon credits as commodities. "
                    "Additionally, plaintiffs may bring securities fraud or consumer class "
                    "actions if claims about permanence, additionality or net zero status "
                    "are materially misleading."
                ),
                "explanation": "Tests your ability to integrate enforcement themes across agencies in the treatise.",
                "difficulty": "advanced",
                "order": 5,
            },
        ],
    },

    # Module 4 – Renewable Fuels: RINs & LCFS
    {
        "title": "Renewable Fuels: RINs, Q-RINs & LCFS Credits",
        "slug": "renewable-fuels-rins-lcfs",
        "short_description": "RFS RIN mechanics, strict liability, Q-RINs, and California LCFS transaction reporting.",
        "long_description": (
            "Examines Renewable Identification Numbers (RINs) under the federal RFS, "
            "EPA's strict liability approach, the Quality Assurance Program and Q-RINs, "
            "and California's LCFS credit trading and reporting rules."
        ),
        "reading_content": """# Renewable Fuels: RINs and LCFS

The renewable fuels space is driven by:

- The federal **Renewable Fuel Standard (RFS)** and
- State **Low Carbon Fuel Standard (LCFS)** programs.

## 4.1 Renewable Identification Numbers (RINs)

RINs are the compliance currency of the RFS. They are:

- Generated when a qualifying gallon of renewable fuel is produced.
- Tracked in the EPA's EMTS system.

The EPA applies a **strict liability** standard:

- If RINs are generated fraudulently, the EPA can invalidate them even if a
  refiner bought them in good faith.
- Obligation parties remain out of compliance and subject to penalties.

To mitigate this, EPA created the **Quality Assurance Program (QAP)**:

- Third-party auditors verify RIN generation.
- **Q-RINs** carry an affirmative defense: purchasers of Q-RINs may avoid civil
  penalties if the RINs are later found invalid, provided they meet QAP rules.

## 4.2 Low Carbon Fuel Standard (LCFS)

California's LCFS requires transportation fuels to meet declining **carbon
intensity (CI)** targets. Entities that over-comply generate LCFS credits.

Key compliance points:

- LCFS trades are reported in the **LRT-CBTS** system.
- The regulation distinguishes reporting types (Type 1, Type 2, Type 3, etc.),
  including spot vs. forward or structured deals.
- Misreporting transaction type or counterparty roles is a compliance
  violation, not just an operational error.
""",
        "order": 4,
        "questions": [
            {
                "type": "mcq",
                "prompt": "Under EPA's RFS program, what is the legal standard applied to buyers who unknowingly purchase fraudulent RINs?",
                "options": [
                    "No liability if the buyer acted in good faith",
                    "Strict liability: the buyer can still be out of compliance and penalized",
                    "Liability only for willful misconduct",
                    "Liability only for negligence",
                ],
                "correct_option_indices": [1],
                "explanation": "The treatise emphasizes EPA's strict liability approach: buyers of bad RINs may still face invalidation and penalties.",
                "difficulty": "intermediate",
                "order": 1,
            },
            {
                "type": "mcq",
                "prompt": "What is the main legal benefit of purchasing Q-RINs instead of standard RINs?",
                "options": [
                    "They never expire",
                    "They are cheaper",
                    "They confer an affirmative defense against civil penalties if later invalidated",
                    "They are exempt from all RFS reporting",
                ],
                "correct_option_indices": [2],
                "explanation": "Q-RINs verified under the QAP program provide an affirmative defense to certain enforcement actions.",
                "difficulty": "intermediate",
                "order": 2,
            },
            {
                "type": "free_text",
                "prompt": "As Legal Counsel, how would you draft the 'Product' definition and warranty language in a RIN or RNG offtake contract to capture Q-RIN protections and invalidation risk?",
                "reference_answer": (
                    "The Product definition should specify that the credits are 'Q-RINs' "
                    "generated and verified pursuant to EPA's Quality Assurance Program, "
                    "including the applicable program type. Warranties should state that "
                    "the RINs were validly generated, not previously used or retired, and "
                    "meet all RFS requirements. Counsel may also require the seller to "
                    "maintain auditor reports and to indemnify or replace RINs in the "
                    "event of invalidation, while referencing the affirmative defense "
                    "framework to clarify each party's expectations of regulatory risk."
                ),
                "explanation": "Links Q-RIN concepts to actual drafting in offtake contracts.",
                "difficulty": "advanced",
                "order": 3,
            },
            {
                "type": "free_text",
                "prompt": "Briefly describe the LCFS transaction reporting framework and why legal oversight of 'Type' classification in LRT-CBTS matters.",
                "reference_answer": (
                    "LCFS credit transfers must be reported in California's LRT-CBTS "
                    "system, with trades categorized by type (e.g., Type 1 spot vs. Type 2 "
                    "forward or structured deals). Misclassifying a structured forward as "
                    "a simple spot trade can be a regulatory violation. Legal oversight is "
                    "needed to ensure that middle and back office teams correctly map "
                    "contract structures, tenors and delivery terms to the right reporting "
                    "type so that the firm's records match regulatory expectations."
                ),
                "explanation": "Tests your integration of LCFS credit trading, operations and compliance risk.",
                "difficulty": "intermediate",
                "order": 4,
            },
        ],
    },

    # Module 5 – Power & Capacity Markets, VPPAs
    {
        "title": "Power & Capacity Markets, LMP & VPPAs",
        "slug": "power-capacity-markets-vppas",
        "short_description": "RTO/ISO tariffs, LMP, congestion hedging, capacity performance and virtual PPAs.",
        "long_description": (
            "Covers the role of RTOs/ISOs, tariffs as federal law, locational "
            "marginal pricing, FTRs, capacity market performance risk, and the "
            "structure and Dodd-Frank implications of Virtual PPAs."
        ),
        "reading_content": """# Power & Capacity Markets, LMP & VPPAs

Physical power markets in the US are run largely by **RTOs/ISOs** (e.g., PJM,
MISO, CAISO, ERCOT) under FERC-jurisdictional tariffs.

## 5.1 Tariffs as Law and LMP

- An RTO's **Tariff** is approved by FERC and has the force of federal law.
- Locational Marginal Price (LMP) reflects:
  - **Energy** cost,
  - **Congestion** on the grid, and
  - **Marginal losses**.

Traders use instruments such as **Financial Transmission Rights (FTRs)** and
virtual bids to hedge congestion risk between generation nodes and delivery
hubs.

## 5.2 Capacity Markets & Performance Risk

Certain RTOs operate **capacity markets** to pay generators for being available
in future years (resource adequacy). For example, PJM's Capacity Performance
model:

- Pays a capacity fee, but
- Imposes severe **Non-Performance Charges** if a resource fails to generate
  during emergency events.

Legal Counsel must negotiate:

- How capacity penalties are allocated between the project owner and offtaker.
- Whether the offtaker's dispatch decisions trigger indemnity obligations.

## 5.3 Virtual Power Purchase Agreements (VPPAs)

VPPAs are widely used corporate renewable procurement tools:

- Structured as a **Contract for Differences (CfD)**:
  - Buyer pays a fixed strike price.
  - Project sells physical power into the RTO spot market at floating LMP.
  - Parties exchange the difference in cash.
- The buyer typically receives RECs and hedge value, but not physical delivery.

Legal implications:

- Because no physical power is delivered to the buyer, a VPPA is generally a
  **swap** under Dodd-Frank.
- This can trigger **swap data reporting**, potential clearing/margin rules and
  the need to rely on the **End-User Exception** for commercial corporates.
""",
        "order": 5,
        "questions": [
            {
                "type": "mcq",
                "prompt": "Which components make up Locational Marginal Price (LMP) in RTO/ISO markets?",
                "options": [
                    "Energy + Ancillary Services + Taxes",
                    "Energy + Congestion + Marginal Losses",
                    "Capacity + Energy + Emissions Costs",
                    "Transmission Fees + Distribution Fees + Losses",
                ],
                "correct_option_indices": [1],
                "explanation": "LMP is typically decomposed into energy, congestion and marginal losses.",
                "difficulty": "basic",
                "order": 1,
            },
            {
                "type": "mcq",
                "prompt": "Why is a typical VPPA treated as a 'swap' under the Dodd-Frank Act?",
                "options": [
                    "Because it is always physically settled",
                    "Because the buyer receives physical power at the node",
                    "Because it is a fixed-for-floating cash-settled contract with no physical delivery to the buyer",
                    "Because it is traded on a futures exchange",
                ],
                "correct_option_indices": [2],
                "explanation": "A VPPA is a financial contract for differences where the buyer does not take physical delivery, fitting the definition of a swap.",
                "difficulty": "intermediate",
                "order": 2,
            },
            {
                "type": "free_text",
                "prompt": "In a PJM Capacity Performance offtake or tolling agreement, how would you negotiate allocation of Non-Performance Charges between project owner and offtaker?",
                "reference_answer": (
                    "Counsel should analyze who controls dispatch and outage management. "
                    "If the offtaker controls dispatch, it may be appropriate for the "
                    "offtaker to indemnify the owner for Non-Performance Charges caused by "
                    "its dispatch decisions. If the owner controls operations, penalties "
                    "may remain with the owner. The contract should define performance "
                    "obligations, force majeure, curtailment and liquidated damages, and "
                    "specify detailed examples of when each party bears capacity penalties."
                ),
                "explanation": "Applies capacity market rules to contractual risk allocation.",
                "difficulty": "advanced",
                "order": 3,
            },
            {
                "type": "free_text",
                "prompt": "Summarize the documentation steps and representations a corporate buyer must make to rely on the End-User Exception for a VPPA under Dodd-Frank.",
                "reference_answer": (
                    "The corporate buyer must qualify as a 'commercial end user' and "
                    "represent that it is entering into the swap to hedge or mitigate "
                    "commercial risk. This is often documented in an ISDA or related "
                    "representation letter. The buyer must confirm that it is not a "
                    "financial entity required to clear swaps and that its board or "
                    "authorized body has approved hedging policies. The VPPA and related "
                    "documentation should align with these representations to support use "
                    "of the End-User Exception."
                ),
                "explanation": "Connects VPPA structure to Dodd-Frank's end-user framework.",
                "difficulty": "advanced",
                "order": 4,
            },
        ],
    },

    # Module 6 – Master Trading Documentation
    {
        "title": "Master Trading Documentation: ISDA, EEI, NAESB & Attribute Contracts",
        "slug": "master-trading-documentation",
        "short_description": "Core clauses in ISDA, EEI, NAESB and environmental attribute agreements.",
        "long_description": (
            "Addresses the structure and key negotiation points of ISDA Master "
            "Agreements, EEI and NAESB physical contracts, REC annexes, and carbon "
            "trading masters such as IETMA and WSPP."
        ),
        "reading_content": """# Master Trading Documentation

Energy trading relies on standardized **Master Agreements** that govern large
portfolios of transactions.

## 6.1 ISDA Master Agreement

- Global standard for **swaps and options**.
- Consists of:
  - The pre-printed **Master Agreement** (e.g., 2002 ISDA).
  - A negotiated **Schedule** where parties choose elections.

Key negotiation topics include:

- **Cross Default** thresholds and Specified Indebtedness.
- **Additional Termination Events (ATEs)** such as rating downgrades.
- **Set-off** and netting mechanics across products.
- Use of the **2005 ISDA Commodity Definitions** and disruption fallbacks.
- The **US REC Annex**, which standardizes REC trading under ISDA.

## 6.2 EEI Master Power Purchase & Sale Agreement

- Standard for **physical power** in the US.
- Has a highly negotiated **Cover Sheet** and **Collateral Annex**:
  - Collateral Thresholds.
  - Independent Amounts.
  - Performance Assurance mechanics.
- May include a **Mobile-Sierra waiver** to limit FERC's ability to modify rates.

## 6.3 NAESB Base Contract for Natural Gas

- Standard for physical **natural gas** trades.
- Emphasizes:
  - Simple, fast **transaction confirmations**.
  - Use of **book-outs** to net offsetting physical obligations.
- Includes an **RNG Addendum** to address renewable attributes and RINs.

## 6.4 Environmental Attribute Agreements

- **IETMA** – international emissions trading master.
- **WSPP** – widely used in the Western US for power and RECs.
""",
        "order": 6,
        "questions": [
            {
                "type": "mcq",
                "prompt": "Which master agreement is typically used to govern a portfolio of financial swaps, options and VPPAs?",
                "options": [
                    "EEI Master Power Purchase & Sale Agreement",
                    "NAESB Base Contract",
                    "ISDA Master Agreement",
                    "IETMA",
                ],
                "correct_option_indices": [2],
                "explanation": "The ISDA Master Agreement is the core documentation for derivatives, including financial energy swaps and VPPAs.",
                "difficulty": "basic",
                "order": 1,
            },
            {
                "type": "mcq",
                "prompt": "What is the main purpose of the EEI Collateral Annex?",
                "options": [
                    "To define physical delivery procedures",
                    "To set credit thresholds, margin requirements and collateral mechanics",
                    "To specify arbitration rules only",
                    "To define emissions reporting obligations",
                ],
                "correct_option_indices": [1],
                "explanation": "The Collateral Annex plays a role similar to an ISDA CSA, governing credit support and margin.",
                "difficulty": "basic",
                "order": 2,
            },
            {
                "type": "free_text",
                "prompt": "Explain how cross-default clauses in an ISDA Schedule can create unintended contagion across a group of project companies, and how Legal Counsel might limit this risk.",
                "reference_answer": (
                    "If cross-default thresholds are too low or Specified Indebtedness is "
                    "defined broadly, a default at one project company or affiliate (e.g., "
                    "under a loan or PPA) can trigger a cross-default under the ISDA for "
                    "the entire trading portfolio. Counsel can mitigate this by: (1) "
                    "excluding certain subsidiaries or project-level indebtedness from "
                    "Specified Indebtedness, (2) setting higher monetary thresholds, and "
                    "(3) limiting cross-default to payment defaults rather than all events "
                    "of default."
                ),
                "explanation": "Tests your ability to connect group structure, credit events and ISDA drafting.",
                "difficulty": "advanced",
                "order": 3,
            },
            {
                "type": "free_text",
                "prompt": "What commercial and legal issues should you consider when deciding whether to use ISDA with REC Annex vs. EEI/NAESB-based REC or RNG documentation?",
                "reference_answer": (
                    "Consider whether the counterparty relationship is primarily "
                    "derivatives-focused (favoring ISDA with REC Annex for netting and "
                    "collateral efficiency) or physical-delivery-focused (favoring EEI or "
                    "NAESB forms). Legal issues include netting enforceability, "
                    "jurisdiction, the need to align product definitions with registries, "
                    "treatment of invalidation and change-in-law, and how collateral is "
                    "posted across products. Operational teams may also have strong "
                    "preferences based on existing systems."
                ),
                "explanation": "Brings together documentation strategy, credit risk and operational alignment.",
                "difficulty": "advanced",
                "order": 4,
            },
        ],
    },

    # Module 7 – Regulatory & Compliance Framework
    {
        "title": "Regulatory & Compliance: FERC, CFTC & Manipulation Risk",
        "slug": "regulatory-compliance-ferc-cftc",
        "short_description": "FERC anti-manipulation, duty of candor, CFTC swap dealer rules and reporting.",
        "long_description": (
            "Explores the dual regulatory regime: FERC for physical grid and market "
            "behavior, CFTC for derivatives and swaps, including swap dealer "
            "definitions, reporting obligations and case studies of manipulation."
        ),
        "reading_content": """# Regulatory & Compliance Framework

Energy trading is supervised by a **dual regime**:

- **FERC** – regulates interstate transmission and wholesale power/gas sales,
  including anti-manipulation authority.
- **CFTC** – regulates swaps and futures markets.

## 7.1 FERC Anti-Manipulation & Duty of Candor

Modeled on SEC Rule 10b-5, FERC's anti-manipulation rule prohibits:

1. Devices, schemes or artifices to defraud.
2. Untrue statements of material fact or misleading omissions.
3. Any act that operates as a fraud in connection with jurisdictional markets.

Enforcement themes include **cross-market manipulation** (e.g., using uneconomic
physical trades to move an index that settles a large financial position) and
abusive bidding strategies that exploit tariff gaps.

Market participants also owe a **Duty of Candor** in communications with RTOs/
ISOs; inaccurate generator data or schedules can produce large penalties even
without intent to manipulate.

## 7.2 CFTC & Dodd-Frank

Under Dodd-Frank, the CFTC regulates **swaps** and sets out:

- The **Swap Dealer** definition and $8 billion de minimis threshold.
- Business conduct rules and margin for registered dealers.
- **Swap Data Repository (SDR)** reporting (e.g., to DTCC or ICE).

Counsel must implement systems to tag each trade as dealing vs. hedging, track
de minimis calculations, and identify the responsible reporting party.
""",
        "order": 7,
        "questions": [
            {
                "type": "mcq",
                "prompt": "Which of the following best describes 'cross-market manipulation' in FERC enforcement practice?",
                "options": [
                    "Using physical trades solely to balance schedule deviations",
                    "Using physical trades at a loss to move a price index that settles a larger financial position",
                    "Buying renewable credits in multiple markets",
                    "Submitting bids only in day-ahead markets",
                ],
                "correct_option_indices": [1],
                "explanation": "The treatise cites cases where traders took losses in physical markets to influence indices that settled large derivative books.",
                "difficulty": "intermediate",
                "order": 1,
            },
            {
                "type": "mcq",
                "prompt": "Under Dodd-Frank, which of the following swaps generally does NOT count toward the $8 billion Swap Dealer de minimis threshold?",
                "options": [
                    "Swaps entered into with retail consumers",
                    "Swaps entered into for bona fide hedging of physical positions",
                    "Swaps traded on SEFs",
                    "All swaps count equally",
                ],
                "correct_option_indices": [1],
                "explanation": "Hedging swaps may be excluded; counsel must classify trades as dealing vs. hedging.",
                "difficulty": "intermediate",
                "order": 2,
            },
            {
                "type": "free_text",
                "prompt": "Describe how you would design a trade surveillance and pre-clearance process to reduce FERC manipulation risk for a power trading desk.",
                "reference_answer": (
                    "Counsel would collaborate with risk and compliance to implement: "
                    "(1) strategy vetting for any trade that appears uneconomic on the "
                    "physical leg but profitable on a financial leg; (2) periodic reviews "
                    "of P&L attribution to ensure trades have independent economic "
                    "rationales beyond moving an index; (3) documentation of legitimate "
                    "hedging or congestion-management purposes; and (4) training traders "
                    "on FERC enforcement themes, duty of candor, and prohibited conduct. "
                    "Surveillance tools should flag patterns consistent with past "
                    "manipulation cases."
                ),
                "explanation": "Applies the treatise's enforcement case studies to internal controls design.",
                "difficulty": "advanced",
                "order": 3,
            },
            {
                "type": "free_text",
                "prompt": "What trade tagging and documentation systems are needed to manage Swap Dealer status and SDR reporting obligations?",
                "reference_answer": (
                    "The firm needs systems that tag each swap as 'dealing' or 'hedging', "
                    "track gross notional dealing activity over a rolling 12-month period, "
                    "identify whether the counterparty is a dealer or end user, and "
                    "determine who has the primary SDR reporting obligation under CFTC "
                    "hierarchies. Documentation should capture end-user representations, "
                    "hedging purpose where relevant, and any elections around reporting "
                    "responsibility in master agreements."
                ),
                "explanation": "Connects Dodd-Frank concepts to practical infrastructure and documentation.",
                "difficulty": "advanced",
                "order": 4,
            },
        ],
    },

    # Module 8 – Trade Lifecycle & Middle Office
    {
        "title": "Trade Lifecycle, Middle Office & New Product Approval",
        "slug": "trade-lifecycle-middle-office",
        "short_description": "End-to-end trade lifecycle, KYC, confirmations, settlements and NAPA.",
        "long_description": (
            "Walks through the full trade lifecycle from onboarding and KYC, "
            "through execution, confirmation, scheduling, settlement and regulatory "
            "reporting, including middle office risk monitoring and new product approval."
        ),
        "reading_content": """# Trade Lifecycle, Middle Office & Controls

Legal Counsel supports the entire **trade lifecycle**:

1. **Onboarding (KYC/AML)** – perform due diligence and negotiate master agreements.
2. **Execution** – traders execute deals via voice, chat or exchange.
3. **Capture** – trades are booked into the ETRM system.
4. **Confirmation** – written confirms summarize price, volume and delivery; must be
   timely under CFTC rules.
5. **Scheduling/Delivery** – for physical trades, logistics teams schedule flows.
6. **Settlement** – invoices and payments are exchanged.
7. **Reporting** – regulatory filings (e.g., FERC EQR, CFTC Part 43/45).

The **Middle Office** monitors P&L, risk limits and credit exposure, relying on
contract definitions of material adverse change, cross-default and margin
triggers. Legal Counsel also participates in **New Product Approval (NAPA)**:

- Assessing whether a new commodity or contract is a forward or swap.
- Determining applicable law (FERC, CFTC, EPA, CARB, etc.).
- Choosing the right master agreement and annexes.
""",
        "order": 8,
        "questions": [
            {
                "type": "mcq",
                "prompt": "At which stage of the trade lifecycle do CFTC confirmation timing rules primarily apply?",
                "options": [
                    "Onboarding",
                    "Execution",
                    "Confirmation",
                    "Settlement",
                ],
                "correct_option_indices": [2],
                "explanation": "CFTC rules require timely written confirmations after execution.",
                "difficulty": "basic",
                "order": 1,
            },
            {
                "type": "free_text",
                "prompt": "Describe how Legal Counsel and Middle Office should collaborate when a counterparty's credit quality deteriorates and the firm is considering a margin call.",
                "reference_answer": (
                    "Middle Office monitors exposures versus thresholds and flags "
                    "deterioration (rating downgrades, widening CDS, missed payments). "
                    "Legal reviews the master agreement to interpret MAC, cross-default "
                    "and collateral provisions and advises on whether contractual "
                    "conditions for a margin call or additional credit support are met. "
                    "Together they calibrate the size and timing of any margin demand and "
                    "document the rationale in case of dispute."
                ),
                "explanation": "Applies negotiation concepts from earlier modules to live risk management.",
                "difficulty": "intermediate",
                "order": 2,
            },
            {
                "type": "free_text",
                "prompt": "In a New Product Approval (NAPA) process for a hydrogen derivative, what classification and documentation questions should you ask before allowing the desk to trade it?",
                "reference_answer": (
                    "Counsel should determine whether the product is a physical forward, "
                    "a swap or a security; which regulators have jurisdiction; whether "
                    "existing master agreements (e.g., NAESB, ISDA) cover the product or "
                    "require new annexes; how it interacts with emissions or fuel "
                    "programs; and what reporting, margin or position limit rules apply. "
                    "They should also review operational readiness in the ETRM and "
                    "confirm that risk limits and valuation models can handle the product."
                ),
                "explanation": "Tests your ability to extend the treatise's NAPA concept to new commodities.",
                "difficulty": "advanced",
                "order": 3,
            },
        ],
    },

    # Module 9 – Risk Allocation & Negotiation
    {
        "title": "Risk Allocation: Credit, Force Majeure, Change in Law & Indemnity",
        "slug": "risk-allocation-negotiation",
        "short_description": "Core risk categories, force majeure in renewables, change-in-law and invalidation indemnities.",
        "long_description": (
            "Synthesizes risk categories (credit, market, operational), negotiation "
            "around force majeure and curtailment, change-in-law allocations and "
            "long-tail indemnity for credit invalidation."
        ),
        "reading_content": """# Risk Allocation & Negotiation Principles

Energy trading contracts aim to allocate risk to the party best able to manage
it, across:

- **Credit risk** – counterparty insolvency or non-payment.
- **Market/price risk** – handled by traders and hedging strategies.
- **Operational/delivery risk** – physical failures, constraints or outages.

## 9.1 Force Majeure in Renewables

Force Majeure (FM) is contentious in renewables:

- **Intermittency is not FM** – normal variability of wind or solar output is a
  predictable operational risk.
- Contracts distinguish:
  - **Unit Contingent** power – buyer takes volume risk; gets whatever is
    produced.
  - **Firm / Firm LD** power – seller is responsible to cover shortfalls.

Curtailment raises further questions:

- Grid-ordered shutdowns for reliability may qualify as FM.
- Economic curtailment due to negative pricing may be treated as a commercial
  risk to be allocated in the contract.

## 9.2 Change in Law & Invalidation

Environmental credit markets are created by statute. If laws or program rules
change:

- RECs may lose eligibility for an RPS program.
- RINs or LCFS credits may be invalidated years after issuance.

Contracts address this through:

- **Change-in-law clauses** that specify whether the seller must replace credits
  or whether the buyer bears regulatory risk.
- **Broad indemnities** requiring sellers to replace invalidated credits or pay
  damages for long-tail regulatory actions.
""",
        "order": 9,
        "questions": [
            {
                "type": "mcq",
                "prompt": "In a wind PPA, which of the following is generally NOT considered a Force Majeure event?",
                "options": [
                    "A major transmission outage caused by a storm",
                    "Intermittent low wind resource within historical ranges",
                    "Government-ordered curtailment due to system reliability issues",
                    "Natural disaster that destroys transmission infrastructure",
                ],
                "correct_option_indices": [1],
                "explanation": "Normal intermittency of wind is a foreseeable operational risk, not FM.",
                "difficulty": "basic",
                "order": 1,
            },
            {
                "type": "free_text",
                "prompt": "How would you draft a VPPA curtailment clause to distinguish between emergency curtailment (grid reliability) and economic curtailment (negative pricing)?",
                "reference_answer": (
                    "The clause should define 'Emergency Curtailment' as curtailment "
                    "ordered by the RTO/ISO for system reliability or safety, and treat it "
                    "as a buyer-supported FM event where the buyer may continue to pay the "
                    "fixed price or share the impact. 'Economic Curtailment' caused by "
                    "negative prices or congestion should be allocated as a commercial "
                    "risk, often borne by the seller or priced into the deal. The "
                    "provision should specify who decides when to curtail for economic "
                    "reasons and how payments and REC delivery adjust."
                ),
                "explanation": "Connects curtailment concepts in the treatise to specific drafting.",
                "difficulty": "advanced",
                "order": 2,
            },
            {
                "type": "free_text",
                "prompt": "Give an example of a change-in-law scenario affecting RECs and explain two different ways the risk could be allocated between buyer and seller.",
                "reference_answer": (
                    "If a state tightens its RPS eligibility rules so that certain legacy "
                    "RECs no longer qualify, parties might: (1) allocate risk to the "
                    "seller, requiring them to deliver substitute eligible RECs or pay "
                    "damages (a 'Regulatorily Continuing' election), or (2) allocate risk "
                    "to the buyer, who accepts that the RECs were compliant at delivery "
                    "but may later lose value due to law changes. The contract should "
                    "state explicitly which party bears this regulatory risk."
                ),
                "explanation": "Applies the treatise's discussion of change-in-law and EEI REC Annex elections.",
                "difficulty": "intermediate",
                "order": 3,
            },
        ],
    },

    # Module 10 – Emerging Trends
    {
        "title": "Emerging Trends: Storage Tolling, Tokenization & Article 6",
        "slug": "emerging-trends-storage-tokenization-article6",
        "short_description": "Battery tolling agreements, tokenized carbon, Article 6 and greenwashing enforcement.",
        "long_description": (
            "Covers battery storage tolling structures, legal issues in tokenizing "
            "carbon credits, Article 6 corresponding adjustments, and evolving "
            "enforcement around net zero and greenwashing."
        ),
        "reading_content": """# Emerging Trends in Energy Trading Law

## 10.1 Battery Storage Tolling

Battery storage projects often use **tolling agreements**:

- Offtaker pays a fixed capacity fee.
- Offtaker has the right to charge and discharge the battery.
- Offtaker captures arbitrage value between low and high prices.

Key legal issues include:

- **Augmentation obligations** to maintain capacity.
- Guaranteed **round-trip efficiency (RTE)** and related liquidated damages.
- Limits on **cycling** to protect asset life.

## 10.2 Tokenization and Digital Assets

Market participants are experimenting with **tokenized carbon credits**:

- Tokens purport to represent underlying registry credits.
- Legal issues include:
  - Whether a token is a **security**.
  - Whether on-chain 'burning' equates to legal **retirement** in the registry.
  - How to avoid double counting and loss of linkage between token and credit.

## 10.3 Article 6 & International Carbon

Article 6 of the Paris Agreement allows cross-border transfer of emission
reductions. Contracts now reference **Corresponding Adjustments (CAs)**:

- Host countries must adjust their national inventories when exporting credits.
- Buyers want proof of CAs to avoid double-counting of the same reduction by
  both the country and the corporate buyer.

## 10.4 Enforcement on Greenwashing

Regulators including the FTC and SEC are tightening scrutiny of climate claims:

- 'Net Zero' and 'Carbon Neutral' marketing must be backed by robust offsets.
- Poor-quality or double-counted credits may lead to enforcement or litigation.
""",
        "order": 10,
        "questions": [
            {
                "type": "mcq",
                "prompt": "Which of the following is typically NOT a key commercial term in a battery storage tolling agreement?",
                "options": [
                    "Capacity fee and term length",
                    "Round-trip efficiency guarantees",
                    "Cycle limits",
                    "Royalty on tokenized carbon credits",
                ],
                "correct_option_indices": [3],
                "explanation": "Battery tolling focuses on capacity, efficiency and cycling, not token royalties.",
                "difficulty": "basic",
                "order": 1,
            },
            {
                "type": "free_text",
                "prompt": "When advising on a tokenized carbon credit platform, what steps would you take to ensure that on-chain 'burn' events correspond to legally effective retirement of underlying credits?",
                "reference_answer": (
                    "Counsel should confirm that tokens are always backed 1:1 by credits "
                    "held in a recognized registry, that each on-chain burn is linked to a "
                    "retirement action in the registry, and that registry terms permit such "
                    "linkage. Contracts with project developers and custodians must require "
                    "timely retirement and provide audit trails. The platform should "
                    "disclose how it avoids double counting and clarify that tokens do not "
                    "create new credits separate from the registry."
                ),
                "explanation": "Applies the treatise's tokenization discussion to practical platform design.",
                "difficulty": "advanced",
                "order": 2,
            },
            {
                "type": "free_text",
                "prompt": "Explain why Corresponding Adjustments are central to legal risk management in Article 6-based carbon transactions.",
                "reference_answer": (
                    "Without CAs, the same emission reduction could be counted by both the "
                    "host country toward its NDC and by the corporate buyer toward its "
                    "claims, leading to double counting and undermining environmental "
                    "integrity. Buyers therefore require contractual conditions precedent "
                    "that CAs be granted and documented. Failure to obtain CAs may trigger "
                    "termination rights, price adjustments or replacement obligations."
                ),
                "explanation": "Connects Paris Agreement architecture to private contract drafting.",
                "difficulty": "intermediate",
                "order": 3,
            },
        ],
    },

    # Module 11 – Glossary & Integrated Scenarios
    {
        "title": "Glossary & Integrated Scenario Review",
        "slug": "glossary-integrated-scenarios",
        "short_description": "Key terms from the glossary and scenario questions that integrate multiple modules.",
        "long_description": (
            "Reinforces glossary terms such as ACP, basis risk, book-outs, "
            "FTRs, greenwashing and swap dealer, and uses integrated fact "
            "patterns to test cross-topic understanding."
        ),
        "reading_content": """# Glossary & Integrated Scenario Review

The glossary at the end of the treatise defines essential concepts such as:

- **ACP (Alternative Compliance Payment)**.
- **Additionality**, **Basis Risk**, **Book-Out**, **Bundled vs. Unbundled RECs**.
- **Capacity Market**, **CfD**, **FTR**, **Greenwashing**, **Swap Dealer**, etc.

This module focuses on active recall of key definitions and applying them in
short scenarios that combine topics from earlier modules.
""",
        "order": 11,
        "questions": [
            {
                "type": "mcq",
                "prompt": "Which term best describes the risk that the price of a hedging instrument (e.g., Henry Hub futures) does not move in perfect correlation with the underlying exposure (e.g., gas at a citygate)?",
                "options": [
                    "Credit risk",
                    "Basis risk",
                    "Liquidity risk",
                    "Operational risk",
                ],
                "correct_option_indices": [1],
                "explanation": "Basis risk is the mismatch between the hedge instrument price and the underlying exposure.",
                "difficulty": "basic",
                "order": 1,
            },
            {
                "type": "mcq",
                "prompt": "What is a 'Book-Out' in the context of NAESB gas trading?",
                "options": [
                    "A termination of all trades under a master agreement",
                    "A financial settlement of offsetting physical delivery obligations",
                    "A penalty charged by pipelines for imbalances",
                    "A method of bilateral netting for derivatives only",
                ],
                "correct_option_indices": [1],
                "explanation": "Book-outs allow parties with offsetting delivery obligations to settle financially instead of physically delivering gas both ways.",
                "difficulty": "intermediate",
                "order": 2,
            },
            {
                "type": "free_text",
                "prompt": "A corporate buyer enters into a VPPA and claims to be '100% renewable' while the project RECs are simultaneously counted toward a state's RPS. Identify at least two legal risks this creates and which agencies or stakeholders might challenge the claim.",
                "reference_answer": (
                    "The situation creates double counting of environmental attributes: the "
                    "same RECs support both compliance and voluntary claims. Legal risks "
                    "include FTC enforcement for deceptive marketing, SEC scrutiny if "
                    "claims are made in securities filings, and challenges from NGOs or "
                    "customers. The state regulator or program administrator might also "
                    "object if program rules prohibit such double counting."
                ),
                "explanation": "Integrates REC regulatory surplus, VPPA structure and greenwashing concerns.",
                "difficulty": "advanced",
                "order": 3,
            },
            {
                "type": "free_text",
                "prompt": "Design a brief case study where liquidity provision, basis risk, and FERC manipulation concerns intersect, and explain how Legal Counsel would analyze it.",
                "reference_answer": (
                    "Example: The firm acts as a liquidity provider in a thinly traded hub, "
                    "buying power at one node and selling financially at another, creating "
                    "basis exposure. Traders propose a strategy of bidding uneconomically "
                    "in day-ahead markets to move the basis in their favor. Counsel must "
                    "analyze whether the strategy has legitimate economic purpose beyond "
                    "moving an index, assess FERC manipulation risk, evaluate how basis "
                    "risk is being hedged, and ensure documentation and surveillance "
                    "controls are in place. If the only profit driver is index movement, "
                    "counsel should advise against the strategy."
                ),
                "explanation": "Forces you to synthesize liquidity provision, basis risk, and FERC enforcement themes.",
                "difficulty": "advanced",
                "order": 4,
            },
        ],
    },
]


def seed_database():
    """Seed the database with sample modules and questions"""
    with app.app_context():
        # Clear existing data (optional - comment out if you want to preserve data)
        # db.drop_all()
        # db.create_all()
        
        # Create tables if they don't exist
        db.create_all()
        
        # Check if modules already exist
        if Module.query.first():
            print("Database already contains data. Skipping seed.")
            return
        
        print("Seeding database...")
        
        for module_data in SAMPLE_MODULES:
            # Create module
            module = Module(
                title=module_data['title'],
                slug=module_data['slug'],
                short_description=module_data['short_description'],
                long_description=module_data.get('long_description'),
                reading_content=module_data['reading_content'],
                order=module_data['order']
            )
            db.session.add(module)
            db.session.flush()  # Get module.id
            
            # Create questions for this module
            for question_data in module_data['questions']:
                question = Question(
                    module_id=module.id,
                    type=question_data['type'],
                    prompt=question_data['prompt'],
                    options=question_data.get('options'),
                    correct_option_indices=question_data.get('correct_option_indices'),
                    reference_answer=question_data.get('reference_answer'),
                    explanation=question_data.get('explanation'),
                    difficulty=question_data.get('difficulty', 'intermediate'),
                    order=question_data.get('order', 0)
                )
                db.session.add(question)
        
        db.session.commit()
        print(f"Successfully seeded {len(SAMPLE_MODULES)} modules with questions.")


if __name__ == '__main__':
    seed_database()

