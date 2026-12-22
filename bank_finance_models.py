"""Landing-page copy for the five bank finance models added in December 2026."""

BANK_FINANCE = [{'id': 'cost-transformation',
  'slug': 'bank-cost-transformation-model-excel',
  'title': 'Bank Cost Transformation Model in Excel',
  'h1': 'Bank Cost Transformation Programme',
  'meta': 'Cost transformation model in Excel for a bank. Tracks savings, one-off cost, roles and the cost:income '
          'ratio over 36 months, in three scenarios.',
  'keywords': 'cost transformation model excel, cost reduction programme tracker, cost to achieve model, benefits '
              'tracker excel, bank cost income ratio model',
  'hero': "Follows a bank's cost programme from business case to delivered saving, and shows what it does to total "
          'cost, headcount and the cost:income ratio over three years.',
  'problem': ['A programme tracker adds up what initiative owners expect to save. The cost base often falls by less, '
              'because pay, prices, customer volumes and new running costs moved at the same time.',
              'This model starts from base-year cost by department and category and moves it forward as if there '
              'were no programme. Savings come off as they are delivered, so the tracker and the cost:income ratio '
              'use the same numbers.'],
  'who': 'Transformation finance leads and heads of FP&amp;A at banks and building societies. Finance directors who '
         'report programme savings and the cost:income ratio to the board.',
  'tabs': [('INPUTS',
            'Scenario, last closed month, inflation, volumes, income, departments, cost categories and stages.'),
           ('INITIATIVES', 'Up to 30 initiatives with saving, roles, one-off cost, timing, owner and stage.'),
           ('ACTUALS', 'Savings, one-off spend and leavers for closed months.'),
           ('BASELINE',
            'Base-year cost for ten departments and eleven categories, and three years of cost without the '
            'programme.'),
           ('TIMING and PHASING', 'Start month, delivery rate and monthly savings for the plan and three scenarios.'),
           ('COST_TO_ACHIEVE', 'One-off cost by initiative and month, capitalised and expensed.'),
           ('FTE_BRIDGE', 'Roles leaving by month, headcount by year, and a test against expected leavers.'),
           ('BENEFITS_TRACKER', 'Delivery against plan, status, stage and workstream.'),
           ('DEPARTMENTS', "Cost after savings, against each department's savings target."),
           ('COST_INCOME_WALK', 'The cost:income ratio by year, and the steps from the base year.'),
           ('VALUE', 'Net present value, payback and a ranking of initiatives.'),
           ('SCENARIOS', 'Base, Upside and Downside side by side, and a table of delay against delivery.'),
           ('OUTPUTS', 'A one-page summary for printing.'),
           ('CHECKS', '41 integrity checks.')],
  'diffs': [('Delivery so far drives the forecast',
             'Once an initiative has started, open months continue at its own delivery rate. Initiatives still to '
             'start use a likelihood for their stage.'),
            ('Cost out and cost avoided are kept apart',
             'An avoided cost was usually never in the base. It is tracked and ranked, but it does not improve the '
             'cost:income ratio or the programme value.'),
            ('The plan does not move',
             'The approved plan keeps its start month, full delivery and Base inflation. A revised start changes the '
             'forecast and the tracker still shows the shortfall.'),
            ('Roles are tested against turnover',
             'Roles that leave without redundancy are compared with the leavers each department would expect in a '
             'year.')],
  'faqs': [('Can I load a programme that is already running?',
            'Yes. Set the last closed month and enter savings, one-off spend and leavers to date. The forecast '
            'starts from those figures. The programme must begin in the first month of a financial year.'),
           ('How is it different from the Cost Control Model?',
            'Cost Control reports one year of departmental cost against budget. This one follows a change programme '
            'over three years, initiative by initiative.'),
           ('What does it leave out?',
            'It covers one currency, 36 months, 30 initiatives, 10 departments and 11 cost categories. It does not '
            'test for overlap between initiatives, reconcile closed months to the ledger or book restructuring '
            'provisions.'),
           ('Are there macros?', 'No. There is no VBA and no external data link. Every formula is open.'),
           ('What is in the free sample?',
            'The results page and the integrity checks of this model on its demo bank, plus a list of every tab in '
            'the full workbook. The sample holds values. Inputs, calculations and scenarios are in the full model.')],
  'spec': 'Excel (.xlsx) &middot; 18 tabs &middot; 36 months &middot; 30 initiatives &middot; 3 scenarios &middot; '
          '41 integrity checks &middot; no macros &middot; instant download',
  'related': [('Cost Control Model', '/cost-control-model-excel.html'),
              ('Bank Technology &amp; Change Cost', '/bank-technology-cost-model-excel.html'),
              ('Bank AI Business Case &amp; Portfolio', '/bank-ai-business-case-model-excel.html')]},
 {'id': 'board-pack',
  'slug': 'bank-board-pack-excel',
  'title': 'Bank Board Pack and Finance Committee Report in Excel',
  'h1': 'Bank Board &amp; Finance Committee Pack',
  'meta': 'Bank board pack in Excel. Eight printed pages from one set of month-end figures: results, forecast, risk '
          'limits, capital and liquidity.',
  'keywords': 'bank board pack template excel, finance committee report, board reporting excel bank, cfo pack excel, '
              'monthly board report bank',
  'hero': "An eight-page monthly pack for a bank's board or finance committee. Month-end figures go in once, and "
          'every page shows results against budget, the forecast, risk limits, capital and liquidity.',
  'problem': ['A board paper is usually assembled from several files owned by different teams. The profit on page '
              'two, the forecast on page seven and the capital ratio on page six can each come from a different '
              'version.',
              'Here all eight pages read from one set of actuals, one budget and one forecast. Change the month on '
              'INPUTS and the whole pack moves. The checks fail until every flagged variance has a comment.'],
  'who': 'Heads of FP&amp;A and finance directors who write the board or committee paper at a bank, building society '
         'or lender.',
  'tabs': [('INPUTS', 'Reporting month, scenario, forecast drivers, limits and comment thresholds.'),
           ('ACTUALS and BUDGET', 'Month-end figures for last year and this year, and the approved budget by month.'),
           ('COMMENTARY', 'Headlines, comments on flagged lines and measures, decisions and actions.'),
           ('FC_BASE, FC_UPSIDE and FC_DOWNSIDE',
            'Closed months, then a monthly forecast to the end of next year in each scenario.'),
           ('COMPARE', 'Every line for the month, year to date and full year, against budget and last year.'),
           ('KPI_LIMITS',
            'Twelve measures against amber and red limits, now and at the weakest point of the forecast.'),
           ('NII_BRIDGE', 'Volume and rate effects in net interest income.'),
           ('CAPITAL_LIQUIDITY', 'CET1, leverage and liquidity by month against requirements.'),
           ('PACK_ pages 1 to 4', 'Summary, income statement, balance sheet, and costs and headcount.'),
           ('PACK_ pages 5 to 8', 'Credit, capital and liquidity, outlook, and decisions and actions.'),
           ('SCENARIOS', 'Base, Upside and Downside side by side.'),
           ('OUTPUTS', 'A one-page summary for printing.'),
           ('CHECKS', '40 integrity checks.')],
  'diffs': [('The pack prints as it stands',
             'Each PACK_ tab is one landscape A4 page with its charts and comments in place.'),
            ('Limits are tested on the forecast',
             'A measure can be green today and amber within the forecast. The pack shows both, with the room left '
             'before red.'),
            ('The balance sheet drives the ratios',
             'Loans and deposits grow, funding follows your plan, and liquid assets take the difference. A lending '
             'plan without enough funding shows up in the liquidity ratio.'),
            ('Comments are checked',
             'Lines above your thresholds are flagged for the month and the year to date. A flagged line without a '
             'comment fails a check.')],
  'faqs': [('How is it different from the Management Accounts Pack?',
            'The Management Accounts Pack is for the finance team: ledger by division, with full detail. This one is '
            'for the board, with a forecast of the balance sheet, capital and liquidity to the end of next year.'),
           ('Are the capital and liquidity ratios regulatory figures?',
            'Closed months are the figures you enter from your own returns. Forecast months are estimates that move '
            'with balances, and do not replace a regulatory calculation.'),
           ('What does it leave out?',
            'It covers one legal entity in one currency, with four loan products, five deposit products and eight '
            'cost lines. Impairment is a cost of risk and is not a staging calculation. Tier 2 capital and market '
            'risk are outside the model. Comments and headlines are typed, so read them again when the month '
            'changes.'),
           ('Are there macros?', 'No. There is no VBA and no external data link. Every formula is open.'),
           ('What is in the free sample?',
            'The results page and the integrity checks of this model on its demo bank, plus a list of every tab in '
            'the full workbook. The sample holds values. Inputs, calculations and scenarios are in the full model.')],
  'spec': 'Excel (.xlsx) &middot; 27 tabs &middot; 8 board pages &middot; 36 months &middot; 3 scenarios &middot; 40 '
          'integrity checks &middot; no macros &middot; instant download',
  'related': [('Management Accounts Pack', '/management-accounts-pack-excel.html'),
              ('Rolling Forecast Model', '/rolling-forecast-model-excel.html'),
              ('Bank Segment Profitability &amp; Cost Allocation', '/bank-segment-profitability-model-excel.html')]},
 {'id': 'segment-profitability',
  'slug': 'bank-segment-profitability-model-excel',
  'title': 'Bank Segment Profitability and Cost Allocation in Excel',
  'h1': 'Bank Segment Profitability &amp; Cost Allocation',
  'meta': 'Bank segment profitability model in Excel. Funding cost, impairment, activity-based cost and equity '
          'charged to each segment, with five ways to share cost.',
  'keywords': 'segment profitability model excel, bank cost allocation model, activity based costing bank, rote by '
              'segment, step down allocation excel',
  'hero': 'Shows what each segment of a bank earns once funding, impairment, shared cost and equity are charged to '
          'it, and how far the answer depends on the way cost is shared.',
  'problem': ['Segment results are argued over because the shared cost is. If it is spread by income or by balances, '
              'a segment can look strong or weak without anything in the business changing.',
              'This model charges each service by the activity that causes it, then repeats the result under four '
              'simpler methods. If a segment passes or fails in all five, the allocation is not what decides it.'],
  'who': 'Finance business partners, heads of FP&amp;A and strategy teams at banks and building societies. Finance '
         'directors preparing a decision on pricing, growth or exit.',
  'tabs': [('INPUTS', 'Scenario, years, tax, equity, up to six segments, and the accounts for year 1.'),
           ('PRODUCTS', 'Balances, rates, funding rate and impairment for up to 12 products.'),
           ('COST_POOLS and DRIVERS',
            'Up to 26 cost pools, how each is charged, and 16 activity drivers with effort weights.'),
           ('SEGMENT_NII', 'Margin after funding cost by product, and income by segment.'),
           ('SUPPORT_COSTS and ALLOCATION',
            'Support departments passed down step by step, then the share of each pool charged to each segment.'),
           ('ECL_CAPITAL', 'Impairment, risk-weighted assets and equity by segment.'),
           ('SEGMENT_PL and COST_MAP',
            'Income statement by segment for three years, and which pool charges which segment.'),
           ('ROTE_BRIDGE', 'What makes up each return and what changed.'),
           ('METHODS', 'Return by segment under five ways of sharing cost.'),
           ('BREAK_EVEN', 'The pricing, cost or growth needed to earn the required return.'),
           ('EXIT_TEST', 'The bank without each segment, and the cost that stays behind.'),
           ('SCENARIOS', 'Base, Upside and Downside side by side.'),
           ('OUTPUTS', 'A one-page summary for printing.'),
           ('CHECKS', '34 integrity checks.')],
  'diffs': [('The method is tested',
             'Activity drivers, income, balances, risk-weighted assets and direct cost are compared on one page. The '
             'model says which results depend on the choice.'),
            ('Segments add to your accounts',
             'Year 1 is checked against the reported income, impairment, cost and profit you enter.'),
            ('Exit cost is realistic',
             'Each pool has a share that would stop if a segment closed. The rest is left with the other segments.'),
            ('Return after equity',
             'Each segment carries equity for its own risk-weighted assets, and is measured on return and on profit '
             'after the required return.')],
  'faqs': [('Do I need activity volumes?',
            'Yes, for the pools you want to charge by activity. Any pool can use a simpler driver until you have the '
            'data.'),
           ('Does it set the funding rates?',
            'No. You enter a funding rate for each product. The Funds Transfer Pricing Model builds those rates.'),
           ('What does it leave out?',
            'It uses annual averages for one legal entity in one currency. Total equity, operational risk assets and '
            'driver volumes do not change with the scenario. Impairment is a rate on balances. The exit test leaves '
            'out closure cost and the effect on other customers.'),
           ('Are there macros?', 'No. There is no VBA and no external data link. Every formula is open.'),
           ('What is in the free sample?',
            'The results page and the integrity checks of this model on its demo bank, plus a list of every tab in '
            'the full workbook. The sample holds values. Inputs, calculations and scenarios are in the full model.')],
  'spec': 'Excel (.xlsx) &middot; 21 tabs &middot; 6 segments &middot; 12 products &middot; 26 cost pools &middot; 3 '
          'scenarios &middot; 34 integrity checks &middot; no macros &middot; instant download',
  'related': [('Funds Transfer Pricing Model', '/funds-transfer-pricing-model-excel.html'),
              ('Cost Control Model', '/cost-control-model-excel.html'),
              ('Bank Board &amp; Finance Committee Pack', '/bank-board-pack-excel.html')]},
 {'id': 'ai-business-case',
  'slug': 'bank-ai-business-case-model-excel',
  'title': 'AI Business Case Model in Excel for Banks',
  'h1': 'Bank AI Business Case &amp; Portfolio',
  'meta': 'AI business case model in Excel for banks. Time saved after human review, split into cash and non-cash '
          'benefit, with usage, control and build cost.',
  'keywords': 'ai business case excel, ai roi model bank, ai use case portfolio, generative ai cost model, '
              'automation business case excel',
  'hero': 'Tests a portfolio of AI use cases over five years. Time saved is counted after human review, then split '
          'into cost that leaves the bank, hires avoided and time that stays with the team.',
  'problem': ['Most AI cases are approved on hours saved. Hours become cash only when roles go or a budgeted hire is '
              'cancelled, and the time that people spend checking the output is often missing.',
              'This model asks where the time goes, case by case. It adds usage charges, licences, validation, '
              'monitoring and the shared platform, and then shows which cases pay back in cash.'],
  'who': 'Finance leads for AI and automation programmes at banks and lenders. Heads of FP&amp;A, chief operating '
         'officers and investment committees who approve the spending.',
  'tabs': [('INPUTS',
            'Scenario, benefits counted, discount rate, decision rules, usage prices and control cost by risk '
            'level.'),
           ('USE_CASES', 'Up to 14 cases: timing, volume, minutes, adoption, review, technology and money.'),
           ('SHARED_COSTS', 'Platform, central team, training and the change budget by year.'),
           ('ADOPTION and BENEFITS',
            'Roll-out by quarter, time saved less human review, and what the time turns into.'),
           ('RUN_COSTS and CONTROL_COSTS', 'Usage charges, licences, validation, annual review and monitoring.'),
           ('ONE_OFF', 'Build cost, delivery people and redundancy.'),
           ('CASE_CASH and CASE_VALUE', 'Cash flow and present value for each case, by component.'),
           ('PORTFOLIO', 'Value, payback, break-even adoption and a verdict for each case.'),
           ('PLAN_BY_YEAR and CAPACITY',
            'Five-year plan, and delivery people and build cost against what is available.'),
           ('SENSITIVITY', 'What the portfolio is worth if one assumption changes.'),
           ('SCENARIOS', 'Base, Upside and Downside side by side.'),
           ('OUTPUTS', 'A one-page summary for printing.'),
           ('CHECKS', '25 integrity checks.')],
  'diffs': [('Cash is separated from time',
             'One switch counts cash only, adds hires avoided, or adds all time freed. In the demo the portfolio '
             'loses £0.4m on the first basis and gains £5.1m on the last.'),
            ('Checking time is a cost',
             'Each case has a share of items that a person reviews and the minutes it takes. Those hours come off '
             'the saving.'),
            ('Controls are priced',
             'The risk level of a case sets the cost of validation before launch, annual review and monitoring.'),
            ('Break-even adoption',
             'The model shows how much of the planned adoption a case needs before it covers its cost.')],
  'faqs': [('Does it include real AI prices?',
            'No. The usage prices in the demo are invented. Enter the prices in your own contracts, for each million '
            'input and output tokens.'),
           ('Does the workbook use AI?',
            'No. It is a finance model in Excel formulas, and nothing is sent to an outside service.'),
           ('What does it leave out?',
            'It covers up to 14 cases, each with one peak adoption and one model. Nothing is counted after quarter '
            '20. Errors, bias, outages and supplier failure are not priced. The verdict is a starting point for a '
            'decision.'),
           ('Are there macros?', 'No. There is no VBA and no external data link. Every formula is open.'),
           ('What is in the free sample?',
            'The results page and the integrity checks of this model on its demo bank, plus a list of every tab in '
            'the full workbook. The sample holds values. Inputs, calculations and scenarios are in the full model.')],
  'spec': 'Excel (.xlsx) &middot; 21 tabs &middot; 14 use cases &middot; 20 quarters &middot; 3 scenarios &middot; '
          '25 integrity checks &middot; no macros &middot; instant download',
  'related': [('Bank Cost Transformation Programme', '/bank-cost-transformation-model-excel.html'),
              ('Bank Technology &amp; Change Cost', '/bank-technology-cost-model-excel.html'),
              ('Capital Expenditure Model', '/capex-model-excel.html')]},
 {'id': 'technology-cost',
  'slug': 'bank-technology-cost-model-excel',
  'title': 'Bank Technology Cost and IT Budget Model in Excel',
  'h1': 'Bank Technology &amp; Change Cost',
  'meta': 'Technology cost model in Excel for a bank. Teams, contracts, cloud and projects over five years, with '
          'capitalisation, amortisation and renewals.',
  'keywords': 'technology cost model excel, it budget model bank, run vs change cost, software capitalisation '
              'amortisation model, contract renewal tracker excel',
  'hero': "Forecasts the whole cost of a bank's technology department for five years. Contracts go through renewal, "
          'project spending is split between capital and expense, and each project shows the cost it leaves behind.',
  'problem': ['A technology budget often looks under control because project spending is capitalised. The '
              'amortisation and the new running cost arrive after go-live, when the project team has gone.',
              'This model carries every project through to the charge that follows. It puts that beside teams, '
              'contracts and cloud, so the total for year five is visible when the project is approved.'],
  'who': 'Finance business partners to a chief information officer, technology finance managers and heads of '
         'FP&amp;A at banks, building societies and lenders.',
  'tabs': [('INPUTS', 'Scenario, growth rates, capitalisation threshold and asset lives.'),
           ('TEAMS', 'People and contractors by team, and the time free for projects.'),
           ('CONTRACTS', 'Up to 24 contracts: cost, index, renewal, notice, plan and licences paid for and used.'),
           ('CLOUD', 'Units, price, growth, commitment discount and waste for up to 10 services.'),
           ('CHANGE_PORTFOLIO',
            'Up to 26 projects: timing, cost, capitalised share, and run cost added and removed.'),
           ('ASSETS and OTHER_COSTS',
            'Book value and life of current assets, other costs, bank income, change limit and cost target.'),
           ('RUN_COSTS and CHANGE_COSTS', 'The quarterly forecast by team, contract, service and project.'),
           ('CAPITALISATION and AMORTISATION',
            'What goes on the balance sheet, and the charge on current assets and new projects.'),
           ('COST_OUTLOOK', 'Total cost by year against the target, and change spending against its limit.'),
           ('COST_BRIDGE', 'Why cost moves from year 1 to the year you choose.'),
           ('RENEWALS', 'Contracts in order of decision date, with the cost of unused licences.'),
           ('PROJECT_VIEW', 'Spending, and the yearly cost each project leaves behind.'),
           ('SCENARIOS', 'Base, Upside and Downside side by side.'),
           ('OUTPUTS', 'A one-page summary for printing.'),
           ('CHECKS', '32 integrity checks.')],
  'diffs': [('Every project has an afterlife',
             'Amortisation starts at go-live, together with the run cost added and removed. PROJECT_VIEW shows the '
             'yearly total for each project.'),
            ('Renewals are dated by decision',
             'Contracts are listed by the last quarter in which notice can be given, with the cost if nothing is '
             'done and the cost on plan.'),
            ('Own staff are counted once',
             'Time spent on projects moves out of running cost and into change. It is compared with the time each '
             'team has free.'),
            ('Replaced assets are written down in time',
             'If a project replaces a system, the old asset reaches zero before go-live. A delay in the scenario '
             'moves the date.')],
  'faqs': [('Does it decide what can be capitalised?',
            'No. You enter one capitalised share for each project from your own accounting policy. Projects below '
            'the threshold are expensed.'),
           ('How is it different from the Capital Expenditure Model?',
            'The Capital Expenditure Model appraises individual projects. This one forecasts the cost of the whole '
            'department, including teams, contracts and cloud.'),
           ('What does it leave out?',
            'Project spending is even over the build. Leases, tax and VAT are not modelled separately, and benefits '
            'in other departments are left out. Limits are 10 teams, 24 contracts, 10 cloud services, 26 projects '
            'and 12 assets.'),
           ('Are there macros?', 'No. There is no VBA and no external data link. Every formula is open.'),
           ('What is in the free sample?',
            'The results page and the integrity checks of this model on its demo bank, plus a list of every tab in '
            'the full workbook. The sample holds values. Inputs, calculations and scenarios are in the full model.')],
  'spec': 'Excel (.xlsx) &middot; 23 tabs &middot; 20 quarters &middot; 24 contracts &middot; 26 projects &middot; 3 '
          'scenarios &middot; 32 integrity checks &middot; no macros &middot; instant download',
  'related': [('Bank Cost Transformation Programme', '/bank-cost-transformation-model-excel.html'),
              ('Capital Expenditure Model', '/capex-model-excel.html'),
              ('IAS 38 Capitalisation Model', '/ias-38-capitalisation-model-excel.html')]}]
