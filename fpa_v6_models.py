"""Landing-page copy for the five FP&A models rebuilt in December 2026 (v6)."""

FPA_V6 = [{'id': 'rolling-forecast',
  'slug': 'rolling-forecast-model-excel',
  'title': 'Rolling Forecast Model in Excel for Banks and Lenders',
  'h1': 'Rolling Forecast Model',
  'meta': 'Rolling forecast model in Excel for a bank or lender. 36 months, actuals to the last close, three '
          'scenarios, budget bridge and forecast accuracy.',
  'keywords': 'rolling forecast model excel, bank rolling forecast, 12 month rolling forecast, forecast accuracy '
              'excel, fpa reforecast model',
  'hero': 'A 36-month rolling forecast for a bank or lender. Closed months hold actual results and every later month '
          'is forecast again from the latest balances, customer rates and cost run-rate.',
  'problem': ["Most rolling forecasts are last month's file with one more column of actuals. The months ahead still "
              'carry the assumptions set at budget, so the outlook lags what the balance sheet is already showing.',
              'In this model the first forecast month starts from the last closed month. Move the close date on '
              'INPUTS and the forecast, the year-to-date figures, the next-twelve-month view and the budget bridge '
              'all follow.'],
  'who': 'FP&amp;A and planning teams at banks, building societies and lenders. Finance directors who report a '
         'full-year outlook and a next-twelve-month view every month.',
  'tabs': [('INPUTS',
            'Scenario, last closed month, Bank Rate path, growth, margins, cost of risk, run-rate weights and dated '
            'overlays.'),
           ('BUDGET and ACTUALS', 'The approved budget by month, and a column for each month as it closes.'),
           ('RUNRATE', 'Recent months against budget, and how much of each difference is carried forward.'),
           ('ENGINE',
            'The monthly forecast for Base, Upside and Downside side by side: balances, customer rates, interest, '
            'fees, costs, impairment and tax.'),
           ('FORECAST', 'Actuals to the last close, then the selected scenario.'),
           ('VARIANCE', 'Month, year to date and full-year outlook against budget.'),
           ('WINDOW and QUARTERLY',
            'The next twelve months, moving forward with each close, and twelve quarters against budget.'),
           ('BRIDGE',
            'Full-year profit from budget to outlook, split by volume, rate, other income, cost and impairment.'),
           ('SNAPSHOTS and ACCURACY',
            "Each month's forecast is kept, then measured against the result one, three and six months later, with "
            'bias.'),
           ('SCENARIOS', 'Full year and next twelve months under all three scenarios.'),
           ('OUTPUTS', 'A one-page summary for printing.'),
           ('CHECKS', '34 integrity checks.')],
  'diffs': [('The forecast restarts from actuals',
             'Balances and customer rates in the first forecast month come from the last closed month, so a change '
             'in the book reaches the outlook at the next close.'),
            ('Interest follows the Bank Rate path',
             'Each product has a target rate and a share that reprices each month. Customer rates move towards the '
             'target over time.'),
            ('Accuracy is measured',
             'Stored forecasts are compared with results at three horizons. The report shows average error and '
             'whether the forecast runs high or low.'),
            ('The cost run-rate is adjustable',
             "You set how much of a recent cost variance continues. The budget's monthly pattern is kept, so an "
             'annual levy stays in its month.')],
  'faqs': [('What does it leave out?',
            'It covers one legal entity in one currency. New lending and repayments are combined in a net growth '
            'rate, expected credit loss is a cost of risk, and capital and liquidity ratios are outside the model.'),
           ('Can I use it outside banking?',
            'The engine is built on loans, deposits and interest margins. For a business without a balance sheet of '
            'that kind the 3-Statement Integrated Model is a better fit.'),
           ('How is it different from the Budget vs Forecast Model?',
            'That model builds the annual budget by department and forecasts to year end. This one starts from an '
            'approved budget and runs 36 months for the bank as a whole.'),
           ('Are there macros?', 'No. There is no VBA and no external data link. Every formula is open.'),
           ('What is in the free sample?',
            'The results page and the integrity checks of this model on its demo bank, plus a list of every tab in '
            'the full workbook. The sample holds values. Inputs, calculations and scenarios are in the full model.')],
  'spec': 'Excel (.xlsx) &middot; 19 tabs &middot; 36 months &middot; 3 scenarios &middot; 34 integrity checks '
          '&middot; no macros &middot; instant download',
  'related': [('Budget vs Forecast Model', '/budget-vs-forecast-model-excel.html'),
              ('Budget vs Actual Variance Model', '/budget-vs-actual-variance-model-excel.html'),
              ('3-Statement Integrated Model', '/three-statement-model-excel.html')]},
 {'id': 'budget-variance',
  'slug': 'budget-vs-actual-variance-model-excel',
  'title': 'Budget vs Actual Variance Model in Excel',
  'h1': 'Budget vs Actual Variance Model',
  'meta': 'Budget vs actual variance model in Excel for a bank. Ten departments, forty lines, volume and rate '
          'effects, ranked exceptions and a full-year outlook.',
  'keywords': 'budget vs actual excel, variance analysis model excel, volume rate variance, flexed budget excel, '
              'monthly variance report',
  'hero': 'Monthly variance reporting for ten departments and forty lines. It separates volume from rate, ranks the '
          'lines that need an explanation and carries each variance into a full-year outlook according to its cause.',
  'problem': ['A variance table says how far a line is from budget. It does not say whether the business was larger '
              'than planned, whether the price was different, or whether the gap will still be there in December.',
              'This model flexes the budget for actual loans, deposits and headcount, so each variance splits into a '
              'volume part and a rate part. The cause you record against a line decides how it is treated for the '
              'rest of the year.'],
  'who': 'FP&amp;A analysts and finance business partners who write the monthly variance report. Heads of finance '
         'who need one list of exceptions with owners and dates.',
  'tabs': [('INPUTS',
            'Scenario, close month, reporting limits, departments, lines, carry-forward shares, risks and '
            'opportunities.'),
           ('BUDGET, ACTUALS and PRIOR_YEAR', 'The same layout for all three: department, line and month.'),
           ('VOLUMES', 'Loans, deposits and headcount, budget and actual.'),
           ('VARIANCE',
            'Every line for the month, the year to date and against last year, with volume and rate effects.'),
           ('EXCEPTIONS and COMMENTARY',
            'Lines above the reporting limits, largest first, with reason, cause, action, owner and due date.'),
           ('DEPT_REPORT and DEPARTMENTS',
            'One department or the whole bank on a page, and all departments with status.'),
           ('CONSOLIDATED', 'The bank P&amp;L by month: actual, budget, variance and last year.'),
           ('PRICE_VOLUME',
            'Balance, mix and margin effects for loans and deposits, and headcount and pay effects for staff cost.'),
           ('OUTLOOK and BRIDGE',
            'Full-year outlook line by line, and the steps from budget profit to actual and from year to date to '
            'full year.'),
           ('SCENARIOS', 'Three outlooks side by side and a two-way sensitivity.'),
           ('OUTPUTS', 'A one-page summary for printing.'),
           ('CHECKS', '47 integrity checks.')],
  'diffs': [('Volume and rate for every line',
             'Each line is linked to loans, deposits, headcount or nothing. The two effects add back to the full '
             'variance.'),
            ('The cause drives the outlook',
             'Permanent variances continue, timing variances reverse and one-off items do neither. Lines with no '
             'comment continue at a reduced share.'),
            ('Exceptions are ranked for you',
             'Two limits, an amount and a percentage, decide which lines are reported. The model counts the lines '
             'still waiting for a comment.'),
            ('Loan and deposit margin explained',
             'Balance, mix and margin effects are calculated from average balances for each business.')],
  'faqs': [('Can I change the departments and lines?',
            'Yes. Names are set on INPUTS and every tab follows. A line can move to another group. The first two '
            'lines must stay as the interest margin on loans and on deposits.'),
           ('Does it import from a general ledger?',
            'No. You paste budget and actual figures in the layout of the data tabs.'),
           ('What does it leave out?',
            'It covers one financial year in one currency. The run-rate is a simple average, so a seasonal line '
            'needs a timing cause or a risk entry.'),
           ('Are there macros?', 'No. There is no VBA and no external data link. Every formula is open.'),
           ('What is in the free sample?',
            'The results page and the integrity checks of this model on its demo bank, plus a list of every tab in '
            'the full workbook. The sample holds values. Inputs, calculations and scenarios are in the full model.')],
  'spec': 'Excel (.xlsx) &middot; 21 tabs &middot; 10 departments &middot; 40 lines &middot; 3 scenarios &middot; 47 '
          'integrity checks &middot; no macros &middot; instant download',
  'related': [('Budget vs Forecast Model', '/budget-vs-forecast-model-excel.html'),
              ('Management Accounts Pack', '/management-accounts-pack-excel.html'),
              ('Cost Control Model', '/cost-control-model-excel.html')]},
 {'id': 'budget-forecast',
  'slug': 'budget-vs-forecast-model-excel',
  'title': 'Budget vs Forecast Model in Excel for a Bank',
  'h1': 'Budget vs Forecast Model',
  'meta': 'Budget and forecast model in Excel for a bank. Driver-based budget by department, monthly actuals, '
          'full-year forecast and a bridge between the two.',
  'keywords': 'budget vs forecast excel, bank budget model excel, driver based budget, full year forecast model, '
              'headcount budget excel',
  'hero': "Builds the annual budget from balances, margins, hiring, last year's costs and capital expenditure. Once "
          'months close, it forecasts the rest of the year from the latest actuals and explains the difference from '
          'budget.',
  'problem': ['The budget and the forecast usually live in different files built by different people. When profit '
              'moves, nobody can say how much came from balances, how much from margin and how much from hiring.',
              'Here both use the same drivers. The bridge from budget profit to forecast profit is calculated from '
              'those drivers, by balance, margin, headcount, pay per head, dated changes, cost and impairment.'],
  'who': 'FP&amp;A teams running the annual budget and the monthly reforecast at a bank, building society or lender. '
         "Finance business partners who own a department's numbers.",
  'tabs': [('INPUTS', 'Scenario, close month, budget drivers, forecast drivers, departments and dated changes.'),
           ('INCOME_BUDGET', 'Budget balances, margins, fees and impairment by month.'),
           ('HEADCOUNT_BUDGET and COST_BUDGET',
            "Hires, leavers and pay by department, and last year's cost plus inflation and approved changes, line by "
            'line.'),
           ('CAPEX', 'Capital expenditure and depreciation, budget and forecast.'),
           ('BUDGET and ACTUALS',
            'The approved budget by department, line and month, and actuals for closed months.'),
           ('INCOME_FORECAST, HEADCOUNT_FORECAST and COST_FORECAST',
            'The rest of the year run forward from the latest actuals in three scenarios.'),
           ('FORECAST and PL',
            'Actuals for closed months and forecast for the rest, and the monthly P&amp;L against budget and last '
            'year.'),
           ('VARIANCE and DEPARTMENTS',
            'Month, year to date and full year with the ten largest differences, and departments side by side.'),
           ('BRIDGE', 'Budget profit to forecast profit by cause.'),
           ('CASH', 'Cash flow and liquid assets, budget and forecast.'),
           ('SCENARIOS', 'Base, Upside and Downside side by side and a two-way sensitivity.'),
           ('CHECKS', '41 integrity checks.')],
  'diffs': [('One set of drivers for both views',
             'Balances, margins, headcount and pay build the budget and the forecast, so the two can be compared '
             'driver by driver.'),
            ('Hiring reaches the P&amp;L',
             'Monthly hires and leavers drive average headcount, pay, social security, pension and benefits. A pay '
             'award that is still to come is added from its month.'),
            ('Cost patterns are kept',
             "Recent cost variances continue at the share you choose, on the budget's own monthly pattern."),
            ('Liquid assets are forecast',
             'Profit, lending, deposits and funding move the liquid asset balance, which is tested against a limit '
             'you set.')],
  'faqs': [('Do margins respond to Bank Rate?',
            'No. Margins are entered as assumptions. If you need customer rates to follow a Bank Rate path, use the '
            'Rolling Forecast Model.'),
           ('Can I use it for the budget only?',
            'Yes. Set the last closed month to 0 and the forecast runs from the opening position. Keep a dated copy '
            'of the file once the budget is approved.'),
           ('What does it leave out?',
            'It covers one financial year in one currency, with ten departments, sixteen lines and five balances. '
            'The liquid asset ratio is a planning measure and does not replace the liquidity coverage ratio.'),
           ('Are there macros?', 'No. There is no VBA and no external data link. Every formula is open.'),
           ('What is in the free sample?',
            'The results page and the integrity checks of this model on its demo bank, plus a list of every tab in '
            'the full workbook. The sample holds values. Inputs, calculations and scenarios are in the full model.')],
  'spec': 'Excel (.xlsx) &middot; 26 tabs &middot; 10 departments &middot; 16 lines &middot; 3 scenarios &middot; 41 '
          'integrity checks &middot; no macros &middot; instant download',
  'related': [('Rolling Forecast Model', '/rolling-forecast-model-excel.html'),
              ('Budget vs Actual Variance Model', '/budget-vs-actual-variance-model-excel.html'),
              ('Cost Control Model', '/cost-control-model-excel.html')]},
 {'id': 'cost-control',
  'slug': 'cost-control-model-excel',
  'title': 'Cost Control Model in Excel: Forecast and Allocation',
  'h1': 'Cost Control Model',
  'meta': 'Cost control model in Excel for a bank. Ten departments, twelve categories, run-rate forecast, step-down '
          'allocation, unit cost and savings tracking.',
  'keywords': 'cost control model excel, cost allocation model excel, step down allocation, cost per account, '
              'savings tracker excel, bank cost model',
  'hero': 'Tracks cost by department and category against budget and last year, forecasts the rest of the year and '
          'allocates support costs to the departments that serve customers.',
  'problem': ["Department cost reports stop at the budget holder's own spend. The questions that follow are about "
              'full-year landing, how much of technology belongs to mortgages, what an account costs to run and '
              'whether the savings are arriving.',
              'This model answers them from one set of monthly figures. The same actuals feed the variance report, '
              'the full-year forecast, the step-down allocation, cost per account and the savings plan.'],
  'who': 'Cost and FP&amp;A teams at banks, building societies and lenders. Finance business partners who report to '
         'budget holders. Chief operating officers with a savings target.',
  'tabs': [('INPUTS',
            'Scenario, close month, cost categories, departments, allocation order, savings and dated changes.'),
           ('BUDGET, ACTUALS and PRIOR_YEAR', 'Cost by department, category and month in one layout.'),
           ('VOLUMES and HEADCOUNT',
            'Income, customer accounts and full-time equivalents, with the staff cost variance split into headcount '
            'and cost per head.'),
           ('RUNRATE, CHANGES and FORECAST',
            'Recent variance by line, dated changes and savings, and the full-year forecast.'),
           ('VARIANCE',
            'Month, year to date and full year by department and category, with the ten largest variances.'),
           ('DEPT_VIEW and TREND', 'One department on a page, and 24 months with rolling totals and growth.'),
           ('ALLOCATION', 'Support departments passed down to customer departments in the order you set.'),
           ('FIXED_VARIABLE', 'Contribution, break-even income and margin of safety.'),
           ('UNIT_COST and ACTIVITY', 'Direct, fully loaded and marginal cost per account, and activity-based cost.'),
           ('EFFICIENCY and SAVINGS',
            'Eight cost ratios against your targets, and the savings plan with delivered, still to come and '
            'payback.'),
           ('SCENARIOS', 'Base, Upside and Downside side by side and a two-way sensitivity.'),
           ('CHECKS', '36 integrity checks.')],
  'diffs': [('Full-year cost by line',
             'The forecast takes the budget for each open month and adjusts it for run-rate, volume, price, dated '
             'changes and savings still to start.'),
            ('Allocation without a circular reference',
             'Each support department passes on its own cost and what it has received, only to departments later in '
             'the order.'),
            ('Savings are counted once',
             'A saving that has started is already in the actuals. Only savings still to start are deducted from the '
             'forecast.'),
            ('Cost per account on three bases',
             'Direct, fully loaded and marginal cost are shown together, because each answers a different '
             'question.')],
  'faqs': [('Can I change the departments and categories?',
            'Yes. Names, order and allocation drivers are set on INPUTS, for up to ten departments and twelve '
            'categories.'),
           ('Does the headcount forecast drive staff cost?',
            'No. Headcount explains the staff cost variance and the unit costs. Enter a hiring plan as a dated '
            'change.'),
           ('What does it leave out?',
            'It covers one financial year in one currency. Allocation uses full-year figures. Impairment, tax and '
            'capital are outside the model.'),
           ('Are there macros?', 'No. There is no VBA and no external data link. Every formula is open.'),
           ('What is in the free sample?',
            'The results page and the integrity checks of this model on its demo bank, plus a list of every tab in '
            'the full workbook. The sample holds values. Inputs, calculations and scenarios are in the full model.')],
  'spec': 'Excel (.xlsx) &middot; 24 tabs &middot; 10 departments &middot; 12 categories &middot; 3 scenarios '
          '&middot; 36 integrity checks &middot; no macros &middot; instant download',
  'related': [('Budget vs Actual Variance Model', '/budget-vs-actual-variance-model-excel.html'),
              ('Budget vs Forecast Model', '/budget-vs-forecast-model-excel.html'),
              ('Management Accounts Pack', '/management-accounts-pack-excel.html')]},
 {'id': 'management-accounts',
  'slug': 'management-accounts-pack-excel',
  'title': 'Management Accounts Pack in Excel for a Bank',
  'h1': 'Management Accounts Pack',
  'meta': 'Bank management accounts pack in Excel. P&L, balance sheet, cash flow, margin analysis, 20 KPIs, profit '
          'bridge and full-year forecast from one month.',
  'keywords': 'management accounts template excel, bank management accounts, monthly reporting pack excel, kpi '
              'scorecard excel, bank board pack',
  'hero': 'Turns monthly ledger balances into a management accounts pack for a bank with six divisions: P&amp;L, '
          'balance sheet, cash flow, net interest analysis, twenty KPIs, profit bridges and a full-year forecast. '
          'One reporting month drives every page.',
  'problem': ['The monthly pack is the same job every month: load the ledger, line it up against budget and last '
              'year, refresh the KPIs, explain the movements and get it out on time. Most errors come from pages '
              'that were updated separately.',
              'In this pack every page is calculated from the same ledger tabs. Change the reporting month on INPUTS '
              'and the month, the year to date, the comparison month, the KPIs and the forecast all move together. '
              'An earlier month can be printed again the same way.'],
  'who': 'Financial controllers and management accountants producing the monthly pack at a bank, building society or '
         'lender. Finance directors who want the same structure every month.',
  'tabs': [('INPUTS',
            'Reporting month, scenario, comment limits, divisions, lines, KPI targets and forecast changes.'),
           ('PL_ACTUAL, PL_BUDGET and PL_PRIOR', 'P&amp;L by division, line and month in one layout.'),
           ('BALANCES, INTEREST and KPI_DATA',
            'Month-end balance sheet, interest by product, and capital, liquidity, headcount and customer figures.'),
           ('LEDGER_CHECK', 'Control totals from the general ledger, agreed to the pack for every reported month.'),
           ('COMMENTARY', 'Which lines are above the limits and which still need a comment.'),
           ('PL_MONTH, PL_YTD and DIVISIONAL',
            'Month and year to date against budget, last year and last month, and a divisional P&amp;L for any '
            'period and measure.'),
           ('BALANCE_SHEET and CASHFLOW',
            'Balance sheet against budget, last month and last year, and a cash flow that closes to the cash '
            'balance.'),
           ('NII_ANALYSIS', 'Average balances, rates, and volume and rate effects by product.'),
           ('KPI_SCORECARD and KPI_TREND', 'Twenty KPIs with target, status and movement, and the monthly workings.'),
           ('BRIDGE', 'Budget profit to actual profit, and last year to this year.'),
           ('FORECAST, FULL_YEAR and SENSITIVITY',
            'Full-year forecast by division and line, three scenarios, and the effect of income, cost and impairment '
            'changes.'),
           ('OUTPUTS', 'A one-page summary for printing.'),
           ('CHECKS', '54 integrity checks.')],
  'diffs': [('Agreed to the ledger',
             'Enter nine control totals a month. The pack compares them with its own figures and marks each month as '
             'agreed or different.'),
            ('The cash flow is calculated',
             'It is worked out from the P&amp;L and the movement in each balance, and must close to cash on the '
             'balance sheet.'),
            ('KPIs come from the same figures',
             'Margin, cost:income ratio, return on tangible equity, CET1 and liquidity coverage are calculated from '
             'the ledger and data tabs, with your targets and amber limits.'),
            ('Missing comments are counted',
             'Lines above the limits are flagged, and the pack shows how many still have no comment.')],
  'faqs': [('Is it set up for a bank?',
            'Yes. The P&amp;L, balance sheet and KPIs are those of a bank with six divisions. Names can be changed '
            'on INPUTS.'),
           ('How is the full-year forecast made?',
            'Reported months are actual. Open months are the budget changed by a percentage for each group of lines, '
            'plus known items in a single month. The balance sheet is not forecast.'),
           ('Are the capital and liquidity ratios regulatory figures?',
            'No. They are simplified management measures and do not replace regulatory returns.'),
           ('How is it different from the Budget vs Actual Variance Model?',
            'That model explains forty lines in ten departments in detail. This one is the monthly pack, with '
            'balance sheet, cash flow and KPIs.'),
           ('Are there macros?', 'No. There is no VBA and no external data link. Every formula is open.'),
           ('What is in the free sample?',
            'The results page and the integrity checks of this model on its demo bank, plus a list of every tab in '
            'the full workbook. The sample holds values. Inputs, calculations and scenarios are in the full model.')],
  'spec': 'Excel (.xlsx) &middot; 27 tabs &middot; 6 divisions &middot; 20 KPIs &middot; 3 forecast scenarios '
          '&middot; 54 integrity checks &middot; no macros &middot; instant download',
  'related': [('Budget vs Actual Variance Model', '/budget-vs-actual-variance-model-excel.html'),
              ('Rolling Forecast Model', '/rolling-forecast-model-excel.html'),
              ('3-Statement Integrated Model', '/three-statement-model-excel.html')]}]
