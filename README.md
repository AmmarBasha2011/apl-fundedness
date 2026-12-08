# مكتبة fundedness للغة APL

مكتبة fundedness للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fundedness`.

## التثبيت

```
عمار مكتبة تحميل fundedness
```

أو من داخل مشروعك:

```apl
استورد fundedness
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fundedness`، فلازم تكون متسطبة:

```
pip install fundedness
```

## الكلمات اللي بتضيفها

**204 عنصراً عربياً** (الدوال: 173، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فونديدنيس_الوكاتيون_أساس_الوكاتيون_بوليسي` | `fundedness.allocation.base.AllocationPolicy` | دالة |
| `فونديدنيس_الوكاتيون_أساس_الوكاتيون_بوليسي_جلب_الوكاتيون` | `fundedness.allocation.base.AllocationPolicy.get_allocation` | دالة |
| `فونديدنيس_الوكاتيون_جليديباث_V_شابيد_جليديباث_بوليسي` | `fundedness.allocation.glidepath.VShapedGlidepathPolicy` | دالة |
| `فونديدنيس_الوكاتيون_جليديباث_V_شابيد_جليديباث_بوليسي_جلب_الوكاتيون` | `fundedness.allocation.glidepath.VShapedGlidepathPolicy.get_allocation` | دالة |
| `فونديدنيس_الوكاتيون_جليديباث_اج_باسيد_جليديباث_بوليسي` | `fundedness.allocation.glidepath.AgeBasedGlidepathPolicy` | دالة |
| `فونديدنيس_الوكاتيون_جليديباث_اج_باسيد_جليديباث_بوليسي_جلب_الوكاتيون` | `fundedness.allocation.glidepath.AgeBasedGlidepathPolicy.get_allocation` | دالة |
| `فونديدنيس_الوكاتيون_جليديباث_ريسينج_يكويتي_جليديباث_بوليسي` | `fundedness.allocation.glidepath.RisingEquityGlidepathPolicy` | دالة |
| `فونديدنيس_الوكاتيون_جليديباث_ريسينج_يكويتي_جليديباث_بوليسي_جلب_الوكاتيون` | `fundedness.allocation.glidepath.RisingEquityGlidepathPolicy.get_allocation` | دالة |
| `فونديدنيس_الوكاتيون_كونستانت_كونستانت_الوكاتيون_بوليسي` | `fundedness.allocation.constant.ConstantAllocationPolicy` | دالة |
| `فونديدنيس_الوكاتيون_كونستانت_كونستانت_الوكاتيون_بوليسي_جلب_الوكاتيون` | `fundedness.allocation.constant.ConstantAllocationPolicy.get_allocation` | دالة |
| `فونديدنيس_الوكاتيون_ميرتون_وبتيمال_فلور_بروتيكتيون_الوكاتيون_بوليسي` | `fundedness.allocation.merton_optimal.FloorProtectionAllocationPolicy` | دالة |
| `فونديدنيس_الوكاتيون_ميرتون_وبتيمال_فلور_بروتيكتيون_الوكاتيون_بوليسي_جلب_الوكاتيون` | `fundedness.allocation.merton_optimal.FloorProtectionAllocationPolicy.get_allocation` | دالة |
| `فونديدنيس_الوكاتيون_ميرتون_وبتيمال_فلور_بروتيكتيون_الوكاتيون_بوليسي_جلب_فلور_ريسيرف` | `fundedness.allocation.merton_optimal.FloorProtectionAllocationPolicy.get_floor_reserve` | دالة |
| `فونديدنيس_الوكاتيون_ميرتون_وبتيمال_ميرتون_وبتيمال_الوكاتيون_بوليسي` | `fundedness.allocation.merton_optimal.MertonOptimalAllocationPolicy` | دالة |
| `فونديدنيس_الوكاتيون_ميرتون_وبتيمال_ميرتون_وبتيمال_الوكاتيون_بوليسي_جلب_الوكاتيون` | `fundedness.allocation.merton_optimal.MertonOptimalAllocationPolicy.get_allocation` | دالة |
| `فونديدنيس_الوكاتيون_ميرتون_وبتيمال_ميرتون_وبتيمال_الوكاتيون_بوليسي_جلب_ونكونسترينيد_الوكاتيون` | `fundedness.allocation.merton_optimal.MertonOptimalAllocationPolicy.get_unconstrained_allocation` | دالة |
| `فونديدنيس_الوكاتيون_ميرتون_وبتيمال_ويلث_باسيد_الوكاتيون_بوليسي` | `fundedness.allocation.merton_optimal.WealthBasedAllocationPolicy` | دالة |
| `فونديدنيس_الوكاتيون_ميرتون_وبتيمال_ويلث_باسيد_الوكاتيون_بوليسي_جلب_الوكاتيون` | `fundedness.allocation.merton_optimal.WealthBasedAllocationPolicy.get_allocation` | دالة |
| `فونديدنيس_بوليسيس_اج_باسيد_جليديباث` | `fundedness.policies.AgeBasedGlidepath` | دالة |
| `فونديدنيس_بوليسيس_اج_باسيد_جليديباث_جلب_الوكاتيون` | `fundedness.policies.AgeBasedGlidepath.get_allocation` | دالة |
| `فونديدنيس_بوليسيس_بيرسينت_من_بورتفوليو` | `fundedness.policies.PercentOfPortfolio` | دالة |
| `فونديدنيس_بوليسيس_بيرسينت_من_بورتفوليو_جلب_سبيندينج` | `fundedness.policies.PercentOfPortfolio.get_spending` | دالة |
| `فونديدنيس_بوليسيس_ثابت_ريل_سبيندينج` | `fundedness.policies.FixedRealSpending` | دالة |
| `فونديدنيس_بوليسيس_ثابت_ريل_سبيندينج_جلب_سبيندينج` | `fundedness.policies.FixedRealSpending.get_spending` | دالة |
| `فونديدنيس_بوليسيس_ريسينج_يكويتي_جليديباث` | `fundedness.policies.RisingEquityGlidepath` | دالة |
| `فونديدنيس_بوليسيس_ريسينج_يكويتي_جليديباث_جلب_الوكاتيون` | `fundedness.policies.RisingEquityGlidepath.get_allocation` | دالة |
| `فونديدنيس_بوليسيس_فلور_سيلينج_سبيندينج` | `fundedness.policies.FloorCeilingSpending` | دالة |
| `فونديدنيس_بوليسيس_فلور_سيلينج_سبيندينج_جلب_سبيندينج` | `fundedness.policies.FloorCeilingSpending.get_spending` | دالة |
| `فونديدنيس_بوليسيس_فونديدنيس_باسيد_الوكاتيون` | `fundedness.policies.FundednessBasedAllocation` | دالة |
| `فونديدنيس_بوليسيس_فونديدنيس_باسيد_الوكاتيون_جلب_الوكاتيون` | `fundedness.policies.FundednessBasedAllocation.get_allocation` | دالة |
| `فونديدنيس_بوليسيس_كونستانت_الوكاتيون` | `fundedness.policies.ConstantAllocation` | دالة |
| `فونديدنيس_بوليسيس_كونستانت_الوكاتيون_جلب_الوكاتيون` | `fundedness.policies.ConstantAllocation.get_allocation` | دالة |
| `فونديدنيس_ريسك_جلب_ريليابيليتي_عامل` | `fundedness.risk.get_reliability_factor` | دالة |
| `فونديدنيس_ريسك_جلب_كل_ريليابيليتي_فاكتورس` | `fundedness.risk.get_all_reliability_factors` | دالة |
| `فونديدنيس_سيفر_CEFR_نتيجة` | `fundedness.cefr.CEFRResult` | دالة |
| `فونديدنيس_سيفر_CEFR_نتيجة_جلب_ينتيربريتاتيون` | `fundedness.cefr.CEFRResult.get_interpretation` | دالة |
| `فونديدنيس_سيفر_اسيت_هيركوت_ديتيل` | `fundedness.cefr.AssetHaircutDetail` | دالة |
| `فونديدنيس_سيفر_كومبوت_اسيت_هيركوتس` | `fundedness.cefr.compute_asset_haircuts` | دالة |
| `فونديدنيس_سيفر_كومبوت_سيفر` | `fundedness.cefr.compute_cefr` | دالة |
| `فونديدنيس_سيمولات_الوكاتيون_بوليسي` | `fundedness.simulate.AllocationPolicy` | دالة |
| `فونديدنيس_سيمولات_الوكاتيون_بوليسي_جلب_الوكاتيون` | `fundedness.simulate.AllocationPolicy.get_allocation` | دالة |
| `فونديدنيس_سيمولات_جينيرات_ريتورنس` | `fundedness.simulate.generate_returns` | دالة |
| `فونديدنيس_سيمولات_سبيندينج_بوليسي` | `fundedness.simulate.SpendingPolicy` | دالة |
| `فونديدنيس_سيمولات_سبيندينج_بوليسي_جلب_سبيندينج` | `fundedness.simulate.SpendingPolicy.get_spending` | دالة |
| `فونديدنيس_سيمولات_سيمولاتيون_نتيجة` | `fundedness.simulate.SimulationResult` | دالة |
| `فونديدنيس_سيمولات_سيمولاتيون_نتيجة_جلب_بيرسينتيل` | `fundedness.simulate.SimulationResult.get_percentile` | دالة |
| `فونديدنيس_سيمولات_سيمولاتيون_نتيجة_جلب_سورفيفال_بروبابيليتي` | `fundedness.simulate.SimulationResult.get_survival_probability` | دالة |
| `فونديدنيس_سيمولات_سيمولاتيون_نتيجة_جلب_فلور_سورفيفال_بروبابيليتي` | `fundedness.simulate.SimulationResult.get_floor_survival_probability` | دالة |
| `فونديدنيس_سيمولات_شغّل_سيمولاتيون` | `fundedness.simulate.run_simulation` | دالة |
| `فونديدنيس_سيمولات_شغّل_سيمولاتيون_ويث_بوليسي` | `fundedness.simulate.run_simulation_with_policy` | دالة |
| `فونديدنيس_سيمولات_شغّل_سيمولاتيون_ويث_وتيليتي` | `fundedness.simulate.run_simulation_with_utility` | دالة |
| `فونديدنيس_فيز_تورنادو_إنشاء_تورنادو_تشارت` | `fundedness.viz.tornado.create_tornado_chart` | دالة |
| `فونديدنيس_فيز_تورنادو_إنشاء_سيناريو_كومباريسون_تشارت` | `fundedness.viz.tornado.create_scenario_comparison_chart` | دالة |
| `فونديدنيس_فيز_سورفيفال_إنشاء_دوال_سورفيفال_تشارت` | `fundedness.viz.survival.create_dual_survival_chart` | دالة |
| `فونديدنيس_فيز_سورفيفال_إنشاء_سورفيفال_كورف` | `fundedness.viz.survival.create_survival_curve` | دالة |
| `فونديدنيس_فيز_فان_تشارت_إنشاء_سبيندينج_فان_تشارت` | `fundedness.viz.fan_chart.create_spending_fan_chart` | دالة |
| `فونديدنيس_فيز_فان_تشارت_إنشاء_فان_تشارت` | `fundedness.viz.fan_chart.create_fan_chart` | دالة |
| `فونديدنيس_فيز_كولورس_جلب_بلوتلي_لياوت_ديفاولتس` | `fundedness.viz.colors.get_plotly_layout_defaults` | دالة |
| `فونديدنيس_فيز_كومباريسون_إنشاء_ستراتيجي_كومباريسون_تشارت` | `fundedness.viz.comparison.create_strategy_comparison_chart` | دالة |
| `فونديدنيس_فيز_كومباريسون_إنشاء_ستراتيجي_ميتريكس_تابل` | `fundedness.viz.comparison.create_strategy_metrics_table` | دالة |
| `فونديدنيس_فيز_كومباريسون_إنشاء_مولتي_متري_كومباريسون` | `fundedness.viz.comparison.create_multi_metric_comparison` | دالة |
| `فونديدنيس_فيز_هيستوجرام_إنشاء_اوتكوم_ديستريبوتيون_هيستوجرام` | `fundedness.viz.histogram.create_outcome_distribution_histogram` | دالة |
| `فونديدنيس_فيز_هيستوجرام_إنشاء_وقت_ديستريبوتيون_هيستوجرام` | `fundedness.viz.histogram.create_time_distribution_histogram` | دالة |
| `فونديدنيس_فيز_واتيرفال_إنشاء_سيفر_واتيرفال` | `fundedness.viz.waterfall.create_cefr_waterfall` | دالة |
| `فونديدنيس_فيز_واتيرفال_إنشاء_هيركوت_بريكدون_بار` | `fundedness.viz.waterfall.create_haircut_breakdown_bar` | دالة |
| `فونديدنيس_فيز_وبتيمال_إنشاء_سبيندينج_كومباريسون_حسب_اج` | `fundedness.viz.optimal.create_spending_comparison_by_age` | دالة |
| `فونديدنيس_فيز_وبتيمال_إنشاء_سينسيتيفيتي_هيتماب` | `fundedness.viz.optimal.create_sensitivity_heatmap` | دالة |
| `فونديدنيس_فيز_وبتيمال_إنشاء_وبتيمال_الوكاتيون_كورف` | `fundedness.viz.optimal.create_optimal_allocation_curve` | دالة |
| `فونديدنيس_فيز_وبتيمال_إنشاء_وبتيمال_بوليسي_سوماري` | `fundedness.viz.optimal.create_optimal_policy_summary` | دالة |
| `فونديدنيس_فيز_وبتيمال_إنشاء_وبتيمال_سبيندينج_كورف` | `fundedness.viz.optimal.create_optimal_spending_curve` | دالة |
| `فونديدنيس_فيز_وبتيمال_إنشاء_وتيليتي_كومباريسون_تشارت` | `fundedness.viz.optimal.create_utility_comparison_chart` | دالة |
| `فونديدنيس_ليابيليتيس_جينيرات_ليابيليتي_ستشيدول` | `fundedness.liabilities.generate_liability_schedule` | دالة |
| `فونديدنيس_ليابيليتيس_كالكولات_إجمالي_ليابيليتي_بف` | `fundedness.liabilities.calculate_total_liability_pv` | دالة |
| `فونديدنيس_ليابيليتيس_كالكولات_انويتي_بف` | `fundedness.liabilities.calculate_annuity_pv` | دالة |
| `فونديدنيس_ليابيليتيس_كالكولات_ليابيليتي_بف` | `fundedness.liabilities.calculate_liability_pv` | دالة |
| `فونديدنيس_ليابيليتيس_كالكولات_يسينتيال_ليابيليتي_بف` | `fundedness.liabilities.calculate_essential_liability_pv` | دالة |
| `فونديدنيس_ليابيليتيس_ليابيليتي_PV` | `fundedness.liabilities.LiabilityPV` | دالة |
| `فونديدنيس_ليكويديتي_جلب_كل_ليكويديتي_فاكتورس` | `fundedness.liquidity.get_all_liquidity_factors` | دالة |
| `فونديدنيس_ليكويديتي_جلب_ليكويديتي_عامل` | `fundedness.liquidity.get_liquidity_factor` | دالة |
| `فونديدنيس_موديلس_اسيتس_اسيت` | `fundedness.models.assets.Asset` | دالة |
| `فونديدنيس_موديلس_اسيتس_اسيت_فاليدات_كوست_باسيس` | `fundedness.models.assets.Asset.validate_cost_basis` | دالة |
| `فونديدنيس_موديلس_اسيتس_اسيت_كلاس` | `fundedness.models.assets.AssetClass` | دالة |
| `فونديدنيس_موديلس_اسيتس_اكاونت_نوع` | `fundedness.models.assets.AccountType` | دالة |
| `فونديدنيس_موديلس_اسيتس_بالانك_شيت` | `fundedness.models.assets.BalanceSheet` | دالة |
| `فونديدنيس_موديلس_اسيتس_بالانك_شيت_جلب_بوند_الوكاتيون` | `fundedness.models.assets.BalanceSheet.get_bond_allocation` | دالة |
| `فونديدنيس_موديلس_اسيتس_بالانك_شيت_جلب_ستوك_الوكاتيون` | `fundedness.models.assets.BalanceSheet.get_stock_allocation` | دالة |
| `فونديدنيس_موديلس_اسيتس_كونسينتراتيون_ليفيل` | `fundedness.models.assets.ConcentrationLevel` | دالة |
| `فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس` | `fundedness.models.assets.LiquidityClass` | دالة |
| `فونديدنيس_موديلس_تاكس_تاكس_موديل` | `fundedness.models.tax.TaxModel` | دالة |
| `فونديدنيس_موديلس_تاكس_تاكس_موديل_جلب_هيركوت_حسب_اكاونت_نوع` | `fundedness.models.tax.TaxModel.get_haircut_by_account_type` | دالة |
| `فونديدنيس_موديلس_تاكس_تاكس_موديل_جلب_يفيكتيف_تاكس_معدل` | `fundedness.models.tax.TaxModel.get_effective_tax_rate` | دالة |
| `فونديدنيس_موديلس_سيمولاتيون_سيمولاتيون_إعداد` | `fundedness.models.simulation.SimulationConfig` | دالة |
| `فونديدنيس_موديلس_سيمولاتيون_سيمولاتيون_إعداد_جلب_بيرسينتيل_لابيلس` | `fundedness.models.simulation.SimulationConfig.get_percentile_labels` | دالة |
| `فونديدنيس_موديلس_ليابيليتيس_ليابيليتي` | `fundedness.models.liabilities.Liability` | دالة |
| `فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_جلب_ينفلاتيون_معدل` | `fundedness.models.liabilities.Liability.get_inflation_rate` | دالة |
| `فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع` | `fundedness.models.liabilities.LiabilityType` | دالة |
| `فونديدنيس_موديلس_ليابيليتيس_ينفلاتيون_لينكاج` | `fundedness.models.liabilities.InflationLinkage` | دالة |
| `فونديدنيس_موديلس_ماركيت_ماركيت_موديل` | `fundedness.models.market.MarketModel` | دالة |
| `فونديدنيس_موديلس_ماركيت_ماركيت_موديل_بورتفوليو_فولاتيليتي` | `fundedness.models.market.MarketModel.portfolio_volatility` | دالة |
| `فونديدنيس_موديلس_ماركيت_ماركيت_موديل_جلب_تشوليسكي_ديكومبوسيتيون` | `fundedness.models.market.MarketModel.get_cholesky_decomposition` | دالة |
| `فونديدنيس_موديلس_ماركيت_ماركيت_موديل_جلب_كوريلاتيون_ماتريكس` | `fundedness.models.market.MarketModel.get_correlation_matrix` | دالة |
| `فونديدنيس_موديلس_ماركيت_ماركيت_موديل_جلب_كوفاريانك_ماتريكس` | `fundedness.models.market.MarketModel.get_covariance_matrix` | دالة |
| `فونديدنيس_موديلس_ماركيت_ماركيت_موديل_فاليدات_دوف` | `fundedness.models.market.MarketModel.validate_dof` | دالة |
| `فونديدنيس_موديلس_ماركيت_ماركيت_موديل_يكسبيكتيد_بورتفوليو_ريتورن` | `fundedness.models.market.MarketModel.expected_portfolio_return` | دالة |
| `فونديدنيس_موديلس_هاوسيهولد_بيرسون` | `fundedness.models.household.Person` | دالة |
| `فونديدنيس_موديلس_هاوسيهولد_بيرسون_فاليدات_اجيس` | `fundedness.models.household.Person.validate_ages` | دالة |
| `فونديدنيس_موديلس_هاوسيهولد_هاوسيهولد` | `fundedness.models.household.Household` | دالة |
| `فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل` | `fundedness.models.utility.UtilityModel` | دالة |
| `فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل_ريسك_توليرانك` | `fundedness.models.utility.UtilityModel.risk_tolerance` | دالة |
| `فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل_سيرتينتي_يكويفالينت` | `fundedness.models.utility.UtilityModel.certainty_equivalent` | دالة |
| `فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل_ليفيتيم_وتيليتي` | `fundedness.models.utility.UtilityModel.lifetime_utility` | دالة |
| `فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل_مارجينال_وتيليتي` | `fundedness.models.utility.UtilityModel.marginal_utility` | دالة |
| `فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل_وتيليتي` | `fundedness.models.utility.UtilityModel.utility` | دالة |
| `فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل_ينفيرس_مارجينال_وتيليتي` | `fundedness.models.utility.UtilityModel.inverse_marginal_utility` | دالة |
| `فونديدنيس_ميرتون_سيرتينتي_يكويفالينت_ريتورن` | `fundedness.merton.certainty_equivalent_return` | دالة |
| `فونديدنيس_ميرتون_كالكولات_ميرتون_وبتيمال` | `fundedness.merton.calculate_merton_optimal` | دالة |
| `فونديدنيس_ميرتون_ميرتون_وبتيمال_الوكاتيون` | `fundedness.merton.merton_optimal_allocation` | دالة |
| `فونديدنيس_ميرتون_ميرتون_وبتيمال_سبيندينج_معدل` | `fundedness.merton.merton_optimal_spending_rate` | دالة |
| `فونديدنيس_ميرتون_ميرتون_وبتيمال_نتيجة` | `fundedness.merton.MertonOptimalResult` | دالة |
| `فونديدنيس_ميرتون_وبتيمال_الوكاتيون_حسب_ويلث` | `fundedness.merton.optimal_allocation_by_wealth` | دالة |
| `فونديدنيس_ميرتون_وبتيمال_سبيندينج_حسب_اج` | `fundedness.merton.optimal_spending_by_age` | دالة |
| `فونديدنيس_ميرتون_ويلث_ادجوستيد_وبتيمال_الوكاتيون` | `fundedness.merton.wealth_adjusted_optimal_allocation` | دالة |
| `فونديدنيس_وبتيميز_إنشاء_بوليسي_ويث_بارامس` | `fundedness.optimize.create_policy_with_params` | دالة |
| `فونديدنيس_وبتيميز_بوليسي_باراميتير_سبيك` | `fundedness.optimize.PolicyParameterSpec` | دالة |
| `فونديدنيس_وبتيميز_بوليسي_باراميتير_سبيك_جلب_ينيتيال` | `fundedness.optimize.PolicyParameterSpec.get_initial` | دالة |
| `فونديدنيس_وبتيميز_بوليسي_باراميتير_سبيك_كليب` | `fundedness.optimize.PolicyParameterSpec.clip` | دالة |
| `فونديدنيس_وبتيميز_جريد_سيرتش_بوليسي` | `fundedness.optimize.grid_search_policy` | دالة |
| `فونديدنيس_وبتيميز_وبتيميز_الوكاتيون_بوليسي` | `fundedness.optimize.optimize_allocation_policy` | دالة |
| `فونديدنيس_وبتيميز_وبتيميز_سبيندينج_بوليسي` | `fundedness.optimize.optimize_spending_policy` | دالة |
| `فونديدنيس_وبتيميز_وبتيميز_كومبينيد_بوليسي` | `fundedness.optimize.optimize_combined_policy` | دالة |
| `فونديدنيس_وبتيميز_وبتيميزاتيون_نتيجة` | `fundedness.optimize.OptimizationResult` | دالة |
| `فونديدنيس_ويثدراوالس_أساس_أساس_ويثدراوال_بوليسي` | `fundedness.withdrawals.base.BaseWithdrawalPolicy` | دالة |
| `فونديدنيس_ويثدراوالس_أساس_أساس_ويثدراوال_بوليسي_ابلي_جواردريلس` | `fundedness.withdrawals.base.BaseWithdrawalPolicy.apply_guardrails` | دالة |
| `فونديدنيس_ويثدراوالس_أساس_ويثدراوال_بوليسي` | `fundedness.withdrawals.base.WithdrawalPolicy` | دالة |
| `فونديدنيس_ويثدراوالس_أساس_ويثدراوال_بوليسي_جلب_ينيتيال_ويثدراوال` | `fundedness.withdrawals.base.WithdrawalPolicy.get_initial_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_أساس_ويثدراوال_بوليسي_كالكولات_ويثدراوال` | `fundedness.withdrawals.base.WithdrawalPolicy.calculate_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_أساس_ويثدراوال_ديسيسيون` | `fundedness.withdrawals.base.WithdrawalDecision` | دالة |
| `فونديدنيس_ويثدراوالس_أساس_ويثدراوال_كونتيكست` | `fundedness.withdrawals.base.WithdrawalContext` | دالة |
| `فونديدنيس_ويثدراوالس_ثابت_سور_بيرسينت_من_بورتفوليو_بوليسي` | `fundedness.withdrawals.fixed_swr.PercentOfPortfolioPolicy` | دالة |
| `فونديدنيس_ويثدراوالس_ثابت_سور_بيرسينت_من_بورتفوليو_بوليسي_جلب_سبيندينج` | `fundedness.withdrawals.fixed_swr.PercentOfPortfolioPolicy.get_spending` | دالة |
| `فونديدنيس_ويثدراوالس_ثابت_سور_بيرسينت_من_بورتفوليو_بوليسي_جلب_ينيتيال_ويثدراوال` | `fundedness.withdrawals.fixed_swr.PercentOfPortfolioPolicy.get_initial_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_ثابت_سور_بيرسينت_من_بورتفوليو_بوليسي_كالكولات_ويثدراوال` | `fundedness.withdrawals.fixed_swr.PercentOfPortfolioPolicy.calculate_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_ثابت_سور_ثابت_ريل_SWR_بوليسي` | `fundedness.withdrawals.fixed_swr.FixedRealSWRPolicy` | دالة |
| `فونديدنيس_ويثدراوالس_ثابت_سور_ثابت_ريل_SWR_بوليسي_جلب_سبيندينج` | `fundedness.withdrawals.fixed_swr.FixedRealSWRPolicy.get_spending` | دالة |
| `فونديدنيس_ويثدراوالس_ثابت_سور_ثابت_ريل_SWR_بوليسي_جلب_ينيتيال_ويثدراوال` | `fundedness.withdrawals.fixed_swr.FixedRealSWRPolicy.get_initial_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_ثابت_سور_ثابت_ريل_SWR_بوليسي_كالكولات_ويثدراوال` | `fundedness.withdrawals.fixed_swr.FixedRealSWRPolicy.calculate_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_جواردريلس_جواردريلس_بوليسي` | `fundedness.withdrawals.guardrails.GuardrailsPolicy` | دالة |
| `فونديدنيس_ويثدراوالس_جواردريلس_جواردريلس_بوليسي_جلب_ينيتيال_ويثدراوال` | `fundedness.withdrawals.guardrails.GuardrailsPolicy.get_initial_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_جواردريلس_جواردريلس_بوليسي_كالكولات_ويثدراوال` | `fundedness.withdrawals.guardrails.GuardrailsPolicy.calculate_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_رمد_ستيل_RMD_ستيل_بوليسي` | `fundedness.withdrawals.rmd_style.RMDStylePolicy` | دالة |
| `فونديدنيس_ويثدراوالس_رمد_ستيل_RMD_ستيل_بوليسي_جلب_ينيتيال_ويثدراوال` | `fundedness.withdrawals.rmd_style.RMDStylePolicy.get_initial_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_رمد_ستيل_RMD_ستيل_بوليسي_كالكولات_ويثدراوال` | `fundedness.withdrawals.rmd_style.RMDStylePolicy.calculate_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_رمد_ستيل_امورتيزاتيون_بوليسي` | `fundedness.withdrawals.rmd_style.AmortizationPolicy` | دالة |
| `فونديدنيس_ويثدراوالس_رمد_ستيل_امورتيزاتيون_بوليسي_جلب_ينيتيال_ويثدراوال` | `fundedness.withdrawals.rmd_style.AmortizationPolicy.get_initial_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_رمد_ستيل_امورتيزاتيون_بوليسي_كالكولات_ويثدراوال` | `fundedness.withdrawals.rmd_style.AmortizationPolicy.calculate_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_رمد_ستيل_جلب_رمد_ديفيسور` | `fundedness.withdrawals.rmd_style.get_rmd_divisor` | دالة |
| `فونديدنيس_ويثدراوالس_فبو_VPW_بوليسي` | `fundedness.withdrawals.vpw.VPWPolicy` | دالة |
| `فونديدنيس_ويثدراوالس_فبو_VPW_بوليسي_جلب_ينيتيال_ويثدراوال` | `fundedness.withdrawals.vpw.VPWPolicy.get_initial_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_فبو_VPW_بوليسي_كالكولات_ويثدراوال` | `fundedness.withdrawals.vpw.VPWPolicy.calculate_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_فبو_جلب_فبو_معدل` | `fundedness.withdrawals.vpw.get_vpw_rate` | دالة |
| `فونديدنيس_ويثدراوالس_كومباريسون_ستراتيجي_كومباريسون_نتيجة` | `fundedness.withdrawals.comparison.StrategyComparisonResult` | دالة |
| `فونديدنيس_ويثدراوالس_كومباريسون_ستراتيجي_كومباريسون_نتيجة_جلب_سوماري_تابل` | `fundedness.withdrawals.comparison.StrategyComparisonResult.get_summary_table` | دالة |
| `فونديدنيس_ويثدراوالس_كومباريسون_شغّل_ستراتيجي_سيمولاتيون` | `fundedness.withdrawals.comparison.run_strategy_simulation` | دالة |
| `فونديدنيس_ويثدراوالس_كومباريسون_كومبار_ستراتيجيس` | `fundedness.withdrawals.comparison.compare_strategies` | دالة |
| `فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_سموثيد_ميرتون_بوليسي` | `fundedness.withdrawals.merton_optimal.SmoothedMertonPolicy` | دالة |
| `فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_سموثيد_ميرتون_بوليسي_جلب_سبيندينج` | `fundedness.withdrawals.merton_optimal.SmoothedMertonPolicy.get_spending` | دالة |
| `فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_فلور_ادجوستيد_ميرتون_بوليسي` | `fundedness.withdrawals.merton_optimal.FloorAdjustedMertonPolicy` | دالة |
| `فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_فلور_ادجوستيد_ميرتون_بوليسي_جلب_سبيندينج` | `fundedness.withdrawals.merton_optimal.FloorAdjustedMertonPolicy.get_spending` | دالة |
| `فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_ميرتون_وبتيمال_سبيندينج_بوليسي` | `fundedness.withdrawals.merton_optimal.MertonOptimalSpendingPolicy` | دالة |
| `فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_ميرتون_وبتيمال_سبيندينج_بوليسي_جلب_سبيندينج` | `fundedness.withdrawals.merton_optimal.MertonOptimalSpendingPolicy.get_spending` | دالة |
| `فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_ميرتون_وبتيمال_سبيندينج_بوليسي_جلب_وبتيمال_معدل` | `fundedness.withdrawals.merton_optimal.MertonOptimalSpendingPolicy.get_optimal_rate` | دالة |
| `فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_ميرتون_وبتيمال_سبيندينج_بوليسي_جلب_ينيتيال_ويثدراوال` | `fundedness.withdrawals.merton_optimal.MertonOptimalSpendingPolicy.get_initial_withdrawal` | دالة |
| `فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_ميرتون_وبتيمال_سبيندينج_بوليسي_كالكولات_ويثدراوال` | `fundedness.withdrawals.merton_optimal.MertonOptimalSpendingPolicy.calculate_withdrawal` | دالة |
| `فونديدنيس_موديلس_اسيتس_اسيت_كلاس_BONDS` | `fundedness.models.assets.AssetClass.BONDS` | ثابت |
| `فونديدنيس_موديلس_اسيتس_اسيت_كلاس_CASH` | `fundedness.models.assets.AssetClass.CASH` | ثابت |
| `فونديدنيس_موديلس_اسيتس_اسيت_كلاس_REAL_يستات` | `fundedness.models.assets.AssetClass.REAL_ESTATE` | ثابت |
| `فونديدنيس_موديلس_اسيتس_اسيت_كلاس_التيرناتيفيس` | `fundedness.models.assets.AssetClass.ALTERNATIVES` | ثابت |
| `فونديدنيس_موديلس_اسيتس_اسيت_كلاس_ستوكس` | `fundedness.models.assets.AssetClass.STOCKS` | ثابت |
| `فونديدنيس_موديلس_اسيتس_اكاونت_نوع_HSA` | `fundedness.models.assets.AccountType.HSA` | ثابت |
| `فونديدنيس_موديلس_اسيتس_اكاونت_نوع_TAX_ديفيريد` | `fundedness.models.assets.AccountType.TAX_DEFERRED` | ثابت |
| `فونديدنيس_موديلس_اسيتس_اكاونت_نوع_TAX_يكسيمبت` | `fundedness.models.assets.AccountType.TAX_EXEMPT` | ثابت |
| `فونديدنيس_موديلس_اسيتس_اكاونت_نوع_تاكسابل` | `fundedness.models.assets.AccountType.TAXABLE` | ثابت |
| `فونديدنيس_موديلس_اسيتس_كونسينتراتيون_ليفيل_ديفيرسيفيد` | `fundedness.models.assets.ConcentrationLevel.DIVERSIFIED` | ثابت |
| `فونديدنيس_موديلس_اسيتس_كونسينتراتيون_ليفيل_ستارتوب` | `fundedness.models.assets.ConcentrationLevel.STARTUP` | ثابت |
| `فونديدنيس_موديلس_اسيتس_كونسينتراتيون_ليفيل_سيكتور` | `fundedness.models.assets.ConcentrationLevel.SECTOR` | ثابت |
| `فونديدنيس_موديلس_اسيتس_كونسينتراتيون_ليفيل_سينجل_STOCK` | `fundedness.models.assets.ConcentrationLevel.SINGLE_STOCK` | ثابت |
| `فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس_CASH` | `fundedness.models.assets.LiquidityClass.CASH` | ثابت |
| `فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس_HOME_يكويتي` | `fundedness.models.assets.LiquidityClass.HOME_EQUITY` | ثابت |
| `فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس_بريفات_بوسينيس` | `fundedness.models.assets.LiquidityClass.PRIVATE_BUSINESS` | ثابت |
| `فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس_تاكسابل_INDEX` | `fundedness.models.assets.LiquidityClass.TAXABLE_INDEX` | ثابت |
| `فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس_ريتيريمينت` | `fundedness.models.assets.LiquidityClass.RETIREMENT` | ثابت |
| `فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس_ريستريكتيد` | `fundedness.models.assets.LiquidityClass.RESTRICTED` | ثابت |
| `فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_DEBT` | `fundedness.models.liabilities.LiabilityType.DEBT` | ثابت |
| `فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_TAXES` | `fundedness.models.liabilities.LiabilityType.TAXES` | ثابت |
| `فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_ديسكريتيوناري_سبيندينج` | `fundedness.models.liabilities.LiabilityType.DISCRETIONARY_SPENDING` | ثابت |
| `فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_ليجاسي_GOAL` | `fundedness.models.liabilities.LiabilityType.LEGACY_GOAL` | ثابت |
| `فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_مورتجاج` | `fundedness.models.liabilities.LiabilityType.MORTGAGE` | ثابت |
| `فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_هيلثكار` | `fundedness.models.liabilities.LiabilityType.HEALTHCARE` | ثابت |
| `فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_يسينتيال_سبيندينج` | `fundedness.models.liabilities.LiabilityType.ESSENTIAL_SPENDING` | ثابت |
| `فونديدنيس_موديلس_ليابيليتيس_ينفلاتيون_لينكاج_CPI` | `fundedness.models.liabilities.InflationLinkage.CPI` | ثابت |
| `فونديدنيس_موديلس_ليابيليتيس_ينفلاتيون_لينكاج_NONE` | `fundedness.models.liabilities.InflationLinkage.NONE` | ثابت |
| `فونديدنيس_موديلس_ليابيليتيس_ينفلاتيون_لينكاج_WAGE` | `fundedness.models.liabilities.InflationLinkage.WAGE` | ثابت |
| `فونديدنيس_موديلس_ليابيليتيس_ينفلاتيون_لينكاج_كوستوم` | `fundedness.models.liabilities.InflationLinkage.CUSTOM` | ثابت |
| `فونديدنيس_موديلس_ليابيليتيس_ينفلاتيون_لينكاج_هيلثكار` | `fundedness.models.liabilities.InflationLinkage.HEALTHCARE` | ثابت |
