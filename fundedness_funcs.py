"""مولّد تلقائياً — مكتبة fundedness لـ APL.

مكتبة fundedness للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fundedness، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FUNDEDNESS_FUNCS = {
    "فونديدنيس_الوكاتيون_أساس_الوكاتيون_بوليسي": "fundedness.allocation.base.AllocationPolicy",
    "فونديدنيس_الوكاتيون_أساس_الوكاتيون_بوليسي_جلب_الوكاتيون": "fundedness.allocation.base.AllocationPolicy.get_allocation",
    "فونديدنيس_الوكاتيون_جليديباث_V_شابيد_جليديباث_بوليسي": "fundedness.allocation.glidepath.VShapedGlidepathPolicy",
    "فونديدنيس_الوكاتيون_جليديباث_V_شابيد_جليديباث_بوليسي_جلب_الوكاتيون": "fundedness.allocation.glidepath.VShapedGlidepathPolicy.get_allocation",
    "فونديدنيس_الوكاتيون_جليديباث_اج_باسيد_جليديباث_بوليسي": "fundedness.allocation.glidepath.AgeBasedGlidepathPolicy",
    "فونديدنيس_الوكاتيون_جليديباث_اج_باسيد_جليديباث_بوليسي_جلب_الوكاتيون": "fundedness.allocation.glidepath.AgeBasedGlidepathPolicy.get_allocation",
    "فونديدنيس_الوكاتيون_جليديباث_ريسينج_يكويتي_جليديباث_بوليسي": "fundedness.allocation.glidepath.RisingEquityGlidepathPolicy",
    "فونديدنيس_الوكاتيون_جليديباث_ريسينج_يكويتي_جليديباث_بوليسي_جلب_الوكاتيون": "fundedness.allocation.glidepath.RisingEquityGlidepathPolicy.get_allocation",
    "فونديدنيس_الوكاتيون_كونستانت_كونستانت_الوكاتيون_بوليسي": "fundedness.allocation.constant.ConstantAllocationPolicy",
    "فونديدنيس_الوكاتيون_كونستانت_كونستانت_الوكاتيون_بوليسي_جلب_الوكاتيون": "fundedness.allocation.constant.ConstantAllocationPolicy.get_allocation",
    "فونديدنيس_الوكاتيون_ميرتون_وبتيمال_فلور_بروتيكتيون_الوكاتيون_بوليسي": "fundedness.allocation.merton_optimal.FloorProtectionAllocationPolicy",
    "فونديدنيس_الوكاتيون_ميرتون_وبتيمال_فلور_بروتيكتيون_الوكاتيون_بوليسي_جلب_الوكاتيون": "fundedness.allocation.merton_optimal.FloorProtectionAllocationPolicy.get_allocation",
    "فونديدنيس_الوكاتيون_ميرتون_وبتيمال_فلور_بروتيكتيون_الوكاتيون_بوليسي_جلب_فلور_ريسيرف": "fundedness.allocation.merton_optimal.FloorProtectionAllocationPolicy.get_floor_reserve",
    "فونديدنيس_الوكاتيون_ميرتون_وبتيمال_ميرتون_وبتيمال_الوكاتيون_بوليسي": "fundedness.allocation.merton_optimal.MertonOptimalAllocationPolicy",
    "فونديدنيس_الوكاتيون_ميرتون_وبتيمال_ميرتون_وبتيمال_الوكاتيون_بوليسي_جلب_الوكاتيون": "fundedness.allocation.merton_optimal.MertonOptimalAllocationPolicy.get_allocation",
    "فونديدنيس_الوكاتيون_ميرتون_وبتيمال_ميرتون_وبتيمال_الوكاتيون_بوليسي_جلب_ونكونسترينيد_الوكاتيون": "fundedness.allocation.merton_optimal.MertonOptimalAllocationPolicy.get_unconstrained_allocation",
    "فونديدنيس_الوكاتيون_ميرتون_وبتيمال_ويلث_باسيد_الوكاتيون_بوليسي": "fundedness.allocation.merton_optimal.WealthBasedAllocationPolicy",
    "فونديدنيس_الوكاتيون_ميرتون_وبتيمال_ويلث_باسيد_الوكاتيون_بوليسي_جلب_الوكاتيون": "fundedness.allocation.merton_optimal.WealthBasedAllocationPolicy.get_allocation",
    "فونديدنيس_بوليسيس_اج_باسيد_جليديباث": "fundedness.policies.AgeBasedGlidepath",
    "فونديدنيس_بوليسيس_اج_باسيد_جليديباث_جلب_الوكاتيون": "fundedness.policies.AgeBasedGlidepath.get_allocation",
    "فونديدنيس_بوليسيس_بيرسينت_من_بورتفوليو": "fundedness.policies.PercentOfPortfolio",
    "فونديدنيس_بوليسيس_بيرسينت_من_بورتفوليو_جلب_سبيندينج": "fundedness.policies.PercentOfPortfolio.get_spending",
    "فونديدنيس_بوليسيس_ثابت_ريل_سبيندينج": "fundedness.policies.FixedRealSpending",
    "فونديدنيس_بوليسيس_ثابت_ريل_سبيندينج_جلب_سبيندينج": "fundedness.policies.FixedRealSpending.get_spending",
    "فونديدنيس_بوليسيس_ريسينج_يكويتي_جليديباث": "fundedness.policies.RisingEquityGlidepath",
    "فونديدنيس_بوليسيس_ريسينج_يكويتي_جليديباث_جلب_الوكاتيون": "fundedness.policies.RisingEquityGlidepath.get_allocation",
    "فونديدنيس_بوليسيس_فلور_سيلينج_سبيندينج": "fundedness.policies.FloorCeilingSpending",
    "فونديدنيس_بوليسيس_فلور_سيلينج_سبيندينج_جلب_سبيندينج": "fundedness.policies.FloorCeilingSpending.get_spending",
    "فونديدنيس_بوليسيس_فونديدنيس_باسيد_الوكاتيون": "fundedness.policies.FundednessBasedAllocation",
    "فونديدنيس_بوليسيس_فونديدنيس_باسيد_الوكاتيون_جلب_الوكاتيون": "fundedness.policies.FundednessBasedAllocation.get_allocation",
    "فونديدنيس_بوليسيس_كونستانت_الوكاتيون": "fundedness.policies.ConstantAllocation",
    "فونديدنيس_بوليسيس_كونستانت_الوكاتيون_جلب_الوكاتيون": "fundedness.policies.ConstantAllocation.get_allocation",
    "فونديدنيس_ريسك_جلب_ريليابيليتي_عامل": "fundedness.risk.get_reliability_factor",
    "فونديدنيس_ريسك_جلب_كل_ريليابيليتي_فاكتورس": "fundedness.risk.get_all_reliability_factors",
    "فونديدنيس_سيفر_CEFR_نتيجة": "fundedness.cefr.CEFRResult",
    "فونديدنيس_سيفر_CEFR_نتيجة_جلب_ينتيربريتاتيون": "fundedness.cefr.CEFRResult.get_interpretation",
    "فونديدنيس_سيفر_اسيت_هيركوت_ديتيل": "fundedness.cefr.AssetHaircutDetail",
    "فونديدنيس_سيفر_كومبوت_اسيت_هيركوتس": "fundedness.cefr.compute_asset_haircuts",
    "فونديدنيس_سيفر_كومبوت_سيفر": "fundedness.cefr.compute_cefr",
    "فونديدنيس_سيمولات_الوكاتيون_بوليسي": "fundedness.simulate.AllocationPolicy",
    "فونديدنيس_سيمولات_الوكاتيون_بوليسي_جلب_الوكاتيون": "fundedness.simulate.AllocationPolicy.get_allocation",
    "فونديدنيس_سيمولات_جينيرات_ريتورنس": "fundedness.simulate.generate_returns",
    "فونديدنيس_سيمولات_سبيندينج_بوليسي": "fundedness.simulate.SpendingPolicy",
    "فونديدنيس_سيمولات_سبيندينج_بوليسي_جلب_سبيندينج": "fundedness.simulate.SpendingPolicy.get_spending",
    "فونديدنيس_سيمولات_سيمولاتيون_نتيجة": "fundedness.simulate.SimulationResult",
    "فونديدنيس_سيمولات_سيمولاتيون_نتيجة_جلب_بيرسينتيل": "fundedness.simulate.SimulationResult.get_percentile",
    "فونديدنيس_سيمولات_سيمولاتيون_نتيجة_جلب_سورفيفال_بروبابيليتي": "fundedness.simulate.SimulationResult.get_survival_probability",
    "فونديدنيس_سيمولات_سيمولاتيون_نتيجة_جلب_فلور_سورفيفال_بروبابيليتي": "fundedness.simulate.SimulationResult.get_floor_survival_probability",
    "فونديدنيس_سيمولات_شغّل_سيمولاتيون": "fundedness.simulate.run_simulation",
    "فونديدنيس_سيمولات_شغّل_سيمولاتيون_ويث_بوليسي": "fundedness.simulate.run_simulation_with_policy",
    "فونديدنيس_سيمولات_شغّل_سيمولاتيون_ويث_وتيليتي": "fundedness.simulate.run_simulation_with_utility",
    "فونديدنيس_فيز_تورنادو_إنشاء_تورنادو_تشارت": "fundedness.viz.tornado.create_tornado_chart",
    "فونديدنيس_فيز_تورنادو_إنشاء_سيناريو_كومباريسون_تشارت": "fundedness.viz.tornado.create_scenario_comparison_chart",
    "فونديدنيس_فيز_سورفيفال_إنشاء_دوال_سورفيفال_تشارت": "fundedness.viz.survival.create_dual_survival_chart",
    "فونديدنيس_فيز_سورفيفال_إنشاء_سورفيفال_كورف": "fundedness.viz.survival.create_survival_curve",
    "فونديدنيس_فيز_فان_تشارت_إنشاء_سبيندينج_فان_تشارت": "fundedness.viz.fan_chart.create_spending_fan_chart",
    "فونديدنيس_فيز_فان_تشارت_إنشاء_فان_تشارت": "fundedness.viz.fan_chart.create_fan_chart",
    "فونديدنيس_فيز_كولورس_جلب_بلوتلي_لياوت_ديفاولتس": "fundedness.viz.colors.get_plotly_layout_defaults",
    "فونديدنيس_فيز_كومباريسون_إنشاء_ستراتيجي_كومباريسون_تشارت": "fundedness.viz.comparison.create_strategy_comparison_chart",
    "فونديدنيس_فيز_كومباريسون_إنشاء_ستراتيجي_ميتريكس_تابل": "fundedness.viz.comparison.create_strategy_metrics_table",
    "فونديدنيس_فيز_كومباريسون_إنشاء_مولتي_متري_كومباريسون": "fundedness.viz.comparison.create_multi_metric_comparison",
    "فونديدنيس_فيز_هيستوجرام_إنشاء_اوتكوم_ديستريبوتيون_هيستوجرام": "fundedness.viz.histogram.create_outcome_distribution_histogram",
    "فونديدنيس_فيز_هيستوجرام_إنشاء_وقت_ديستريبوتيون_هيستوجرام": "fundedness.viz.histogram.create_time_distribution_histogram",
    "فونديدنيس_فيز_واتيرفال_إنشاء_سيفر_واتيرفال": "fundedness.viz.waterfall.create_cefr_waterfall",
    "فونديدنيس_فيز_واتيرفال_إنشاء_هيركوت_بريكدون_بار": "fundedness.viz.waterfall.create_haircut_breakdown_bar",
    "فونديدنيس_فيز_وبتيمال_إنشاء_سبيندينج_كومباريسون_حسب_اج": "fundedness.viz.optimal.create_spending_comparison_by_age",
    "فونديدنيس_فيز_وبتيمال_إنشاء_سينسيتيفيتي_هيتماب": "fundedness.viz.optimal.create_sensitivity_heatmap",
    "فونديدنيس_فيز_وبتيمال_إنشاء_وبتيمال_الوكاتيون_كورف": "fundedness.viz.optimal.create_optimal_allocation_curve",
    "فونديدنيس_فيز_وبتيمال_إنشاء_وبتيمال_بوليسي_سوماري": "fundedness.viz.optimal.create_optimal_policy_summary",
    "فونديدنيس_فيز_وبتيمال_إنشاء_وبتيمال_سبيندينج_كورف": "fundedness.viz.optimal.create_optimal_spending_curve",
    "فونديدنيس_فيز_وبتيمال_إنشاء_وتيليتي_كومباريسون_تشارت": "fundedness.viz.optimal.create_utility_comparison_chart",
    "فونديدنيس_ليابيليتيس_جينيرات_ليابيليتي_ستشيدول": "fundedness.liabilities.generate_liability_schedule",
    "فونديدنيس_ليابيليتيس_كالكولات_إجمالي_ليابيليتي_بف": "fundedness.liabilities.calculate_total_liability_pv",
    "فونديدنيس_ليابيليتيس_كالكولات_انويتي_بف": "fundedness.liabilities.calculate_annuity_pv",
    "فونديدنيس_ليابيليتيس_كالكولات_ليابيليتي_بف": "fundedness.liabilities.calculate_liability_pv",
    "فونديدنيس_ليابيليتيس_كالكولات_يسينتيال_ليابيليتي_بف": "fundedness.liabilities.calculate_essential_liability_pv",
    "فونديدنيس_ليابيليتيس_ليابيليتي_PV": "fundedness.liabilities.LiabilityPV",
    "فونديدنيس_ليكويديتي_جلب_كل_ليكويديتي_فاكتورس": "fundedness.liquidity.get_all_liquidity_factors",
    "فونديدنيس_ليكويديتي_جلب_ليكويديتي_عامل": "fundedness.liquidity.get_liquidity_factor",
    "فونديدنيس_موديلس_اسيتس_اسيت": "fundedness.models.assets.Asset",
    "فونديدنيس_موديلس_اسيتس_اسيت_فاليدات_كوست_باسيس": "fundedness.models.assets.Asset.validate_cost_basis",
    "فونديدنيس_موديلس_اسيتس_اسيت_كلاس": "fundedness.models.assets.AssetClass",
    "فونديدنيس_موديلس_اسيتس_اكاونت_نوع": "fundedness.models.assets.AccountType",
    "فونديدنيس_موديلس_اسيتس_بالانك_شيت": "fundedness.models.assets.BalanceSheet",
    "فونديدنيس_موديلس_اسيتس_بالانك_شيت_جلب_بوند_الوكاتيون": "fundedness.models.assets.BalanceSheet.get_bond_allocation",
    "فونديدنيس_موديلس_اسيتس_بالانك_شيت_جلب_ستوك_الوكاتيون": "fundedness.models.assets.BalanceSheet.get_stock_allocation",
    "فونديدنيس_موديلس_اسيتس_كونسينتراتيون_ليفيل": "fundedness.models.assets.ConcentrationLevel",
    "فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس": "fundedness.models.assets.LiquidityClass",
    "فونديدنيس_موديلس_تاكس_تاكس_موديل": "fundedness.models.tax.TaxModel",
    "فونديدنيس_موديلس_تاكس_تاكس_موديل_جلب_هيركوت_حسب_اكاونت_نوع": "fundedness.models.tax.TaxModel.get_haircut_by_account_type",
    "فونديدنيس_موديلس_تاكس_تاكس_موديل_جلب_يفيكتيف_تاكس_معدل": "fundedness.models.tax.TaxModel.get_effective_tax_rate",
    "فونديدنيس_موديلس_سيمولاتيون_سيمولاتيون_إعداد": "fundedness.models.simulation.SimulationConfig",
    "فونديدنيس_موديلس_سيمولاتيون_سيمولاتيون_إعداد_جلب_بيرسينتيل_لابيلس": "fundedness.models.simulation.SimulationConfig.get_percentile_labels",
    "فونديدنيس_موديلس_ليابيليتيس_ليابيليتي": "fundedness.models.liabilities.Liability",
    "فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_جلب_ينفلاتيون_معدل": "fundedness.models.liabilities.Liability.get_inflation_rate",
    "فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع": "fundedness.models.liabilities.LiabilityType",
    "فونديدنيس_موديلس_ليابيليتيس_ينفلاتيون_لينكاج": "fundedness.models.liabilities.InflationLinkage",
    "فونديدنيس_موديلس_ماركيت_ماركيت_موديل": "fundedness.models.market.MarketModel",
    "فونديدنيس_موديلس_ماركيت_ماركيت_موديل_بورتفوليو_فولاتيليتي": "fundedness.models.market.MarketModel.portfolio_volatility",
    "فونديدنيس_موديلس_ماركيت_ماركيت_موديل_جلب_تشوليسكي_ديكومبوسيتيون": "fundedness.models.market.MarketModel.get_cholesky_decomposition",
    "فونديدنيس_موديلس_ماركيت_ماركيت_موديل_جلب_كوريلاتيون_ماتريكس": "fundedness.models.market.MarketModel.get_correlation_matrix",
    "فونديدنيس_موديلس_ماركيت_ماركيت_موديل_جلب_كوفاريانك_ماتريكس": "fundedness.models.market.MarketModel.get_covariance_matrix",
    "فونديدنيس_موديلس_ماركيت_ماركيت_موديل_فاليدات_دوف": "fundedness.models.market.MarketModel.validate_dof",
    "فونديدنيس_موديلس_ماركيت_ماركيت_موديل_يكسبيكتيد_بورتفوليو_ريتورن": "fundedness.models.market.MarketModel.expected_portfolio_return",
    "فونديدنيس_موديلس_هاوسيهولد_بيرسون": "fundedness.models.household.Person",
    "فونديدنيس_موديلس_هاوسيهولد_بيرسون_فاليدات_اجيس": "fundedness.models.household.Person.validate_ages",
    "فونديدنيس_موديلس_هاوسيهولد_هاوسيهولد": "fundedness.models.household.Household",
    "فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل": "fundedness.models.utility.UtilityModel",
    "فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل_ريسك_توليرانك": "fundedness.models.utility.UtilityModel.risk_tolerance",
    "فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل_سيرتينتي_يكويفالينت": "fundedness.models.utility.UtilityModel.certainty_equivalent",
    "فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل_ليفيتيم_وتيليتي": "fundedness.models.utility.UtilityModel.lifetime_utility",
    "فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل_مارجينال_وتيليتي": "fundedness.models.utility.UtilityModel.marginal_utility",
    "فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل_وتيليتي": "fundedness.models.utility.UtilityModel.utility",
    "فونديدنيس_موديلس_وتيليتي_وتيليتي_موديل_ينفيرس_مارجينال_وتيليتي": "fundedness.models.utility.UtilityModel.inverse_marginal_utility",
    "فونديدنيس_ميرتون_سيرتينتي_يكويفالينت_ريتورن": "fundedness.merton.certainty_equivalent_return",
    "فونديدنيس_ميرتون_كالكولات_ميرتون_وبتيمال": "fundedness.merton.calculate_merton_optimal",
    "فونديدنيس_ميرتون_ميرتون_وبتيمال_الوكاتيون": "fundedness.merton.merton_optimal_allocation",
    "فونديدنيس_ميرتون_ميرتون_وبتيمال_سبيندينج_معدل": "fundedness.merton.merton_optimal_spending_rate",
    "فونديدنيس_ميرتون_ميرتون_وبتيمال_نتيجة": "fundedness.merton.MertonOptimalResult",
    "فونديدنيس_ميرتون_وبتيمال_الوكاتيون_حسب_ويلث": "fundedness.merton.optimal_allocation_by_wealth",
    "فونديدنيس_ميرتون_وبتيمال_سبيندينج_حسب_اج": "fundedness.merton.optimal_spending_by_age",
    "فونديدنيس_ميرتون_ويلث_ادجوستيد_وبتيمال_الوكاتيون": "fundedness.merton.wealth_adjusted_optimal_allocation",
    "فونديدنيس_وبتيميز_إنشاء_بوليسي_ويث_بارامس": "fundedness.optimize.create_policy_with_params",
    "فونديدنيس_وبتيميز_بوليسي_باراميتير_سبيك": "fundedness.optimize.PolicyParameterSpec",
    "فونديدنيس_وبتيميز_بوليسي_باراميتير_سبيك_جلب_ينيتيال": "fundedness.optimize.PolicyParameterSpec.get_initial",
    "فونديدنيس_وبتيميز_بوليسي_باراميتير_سبيك_كليب": "fundedness.optimize.PolicyParameterSpec.clip",
    "فونديدنيس_وبتيميز_جريد_سيرتش_بوليسي": "fundedness.optimize.grid_search_policy",
    "فونديدنيس_وبتيميز_وبتيميز_الوكاتيون_بوليسي": "fundedness.optimize.optimize_allocation_policy",
    "فونديدنيس_وبتيميز_وبتيميز_سبيندينج_بوليسي": "fundedness.optimize.optimize_spending_policy",
    "فونديدنيس_وبتيميز_وبتيميز_كومبينيد_بوليسي": "fundedness.optimize.optimize_combined_policy",
    "فونديدنيس_وبتيميز_وبتيميزاتيون_نتيجة": "fundedness.optimize.OptimizationResult",
    "فونديدنيس_ويثدراوالس_أساس_أساس_ويثدراوال_بوليسي": "fundedness.withdrawals.base.BaseWithdrawalPolicy",
    "فونديدنيس_ويثدراوالس_أساس_أساس_ويثدراوال_بوليسي_ابلي_جواردريلس": "fundedness.withdrawals.base.BaseWithdrawalPolicy.apply_guardrails",
    "فونديدنيس_ويثدراوالس_أساس_ويثدراوال_بوليسي": "fundedness.withdrawals.base.WithdrawalPolicy",
    "فونديدنيس_ويثدراوالس_أساس_ويثدراوال_بوليسي_جلب_ينيتيال_ويثدراوال": "fundedness.withdrawals.base.WithdrawalPolicy.get_initial_withdrawal",
    "فونديدنيس_ويثدراوالس_أساس_ويثدراوال_بوليسي_كالكولات_ويثدراوال": "fundedness.withdrawals.base.WithdrawalPolicy.calculate_withdrawal",
    "فونديدنيس_ويثدراوالس_أساس_ويثدراوال_ديسيسيون": "fundedness.withdrawals.base.WithdrawalDecision",
    "فونديدنيس_ويثدراوالس_أساس_ويثدراوال_كونتيكست": "fundedness.withdrawals.base.WithdrawalContext",
    "فونديدنيس_ويثدراوالس_ثابت_سور_بيرسينت_من_بورتفوليو_بوليسي": "fundedness.withdrawals.fixed_swr.PercentOfPortfolioPolicy",
    "فونديدنيس_ويثدراوالس_ثابت_سور_بيرسينت_من_بورتفوليو_بوليسي_جلب_سبيندينج": "fundedness.withdrawals.fixed_swr.PercentOfPortfolioPolicy.get_spending",
    "فونديدنيس_ويثدراوالس_ثابت_سور_بيرسينت_من_بورتفوليو_بوليسي_جلب_ينيتيال_ويثدراوال": "fundedness.withdrawals.fixed_swr.PercentOfPortfolioPolicy.get_initial_withdrawal",
    "فونديدنيس_ويثدراوالس_ثابت_سور_بيرسينت_من_بورتفوليو_بوليسي_كالكولات_ويثدراوال": "fundedness.withdrawals.fixed_swr.PercentOfPortfolioPolicy.calculate_withdrawal",
    "فونديدنيس_ويثدراوالس_ثابت_سور_ثابت_ريل_SWR_بوليسي": "fundedness.withdrawals.fixed_swr.FixedRealSWRPolicy",
    "فونديدنيس_ويثدراوالس_ثابت_سور_ثابت_ريل_SWR_بوليسي_جلب_سبيندينج": "fundedness.withdrawals.fixed_swr.FixedRealSWRPolicy.get_spending",
    "فونديدنيس_ويثدراوالس_ثابت_سور_ثابت_ريل_SWR_بوليسي_جلب_ينيتيال_ويثدراوال": "fundedness.withdrawals.fixed_swr.FixedRealSWRPolicy.get_initial_withdrawal",
    "فونديدنيس_ويثدراوالس_ثابت_سور_ثابت_ريل_SWR_بوليسي_كالكولات_ويثدراوال": "fundedness.withdrawals.fixed_swr.FixedRealSWRPolicy.calculate_withdrawal",
    "فونديدنيس_ويثدراوالس_جواردريلس_جواردريلس_بوليسي": "fundedness.withdrawals.guardrails.GuardrailsPolicy",
    "فونديدنيس_ويثدراوالس_جواردريلس_جواردريلس_بوليسي_جلب_ينيتيال_ويثدراوال": "fundedness.withdrawals.guardrails.GuardrailsPolicy.get_initial_withdrawal",
    "فونديدنيس_ويثدراوالس_جواردريلس_جواردريلس_بوليسي_كالكولات_ويثدراوال": "fundedness.withdrawals.guardrails.GuardrailsPolicy.calculate_withdrawal",
    "فونديدنيس_ويثدراوالس_رمد_ستيل_RMD_ستيل_بوليسي": "fundedness.withdrawals.rmd_style.RMDStylePolicy",
    "فونديدنيس_ويثدراوالس_رمد_ستيل_RMD_ستيل_بوليسي_جلب_ينيتيال_ويثدراوال": "fundedness.withdrawals.rmd_style.RMDStylePolicy.get_initial_withdrawal",
    "فونديدنيس_ويثدراوالس_رمد_ستيل_RMD_ستيل_بوليسي_كالكولات_ويثدراوال": "fundedness.withdrawals.rmd_style.RMDStylePolicy.calculate_withdrawal",
    "فونديدنيس_ويثدراوالس_رمد_ستيل_امورتيزاتيون_بوليسي": "fundedness.withdrawals.rmd_style.AmortizationPolicy",
    "فونديدنيس_ويثدراوالس_رمد_ستيل_امورتيزاتيون_بوليسي_جلب_ينيتيال_ويثدراوال": "fundedness.withdrawals.rmd_style.AmortizationPolicy.get_initial_withdrawal",
    "فونديدنيس_ويثدراوالس_رمد_ستيل_امورتيزاتيون_بوليسي_كالكولات_ويثدراوال": "fundedness.withdrawals.rmd_style.AmortizationPolicy.calculate_withdrawal",
    "فونديدنيس_ويثدراوالس_رمد_ستيل_جلب_رمد_ديفيسور": "fundedness.withdrawals.rmd_style.get_rmd_divisor",
    "فونديدنيس_ويثدراوالس_فبو_VPW_بوليسي": "fundedness.withdrawals.vpw.VPWPolicy",
    "فونديدنيس_ويثدراوالس_فبو_VPW_بوليسي_جلب_ينيتيال_ويثدراوال": "fundedness.withdrawals.vpw.VPWPolicy.get_initial_withdrawal",
    "فونديدنيس_ويثدراوالس_فبو_VPW_بوليسي_كالكولات_ويثدراوال": "fundedness.withdrawals.vpw.VPWPolicy.calculate_withdrawal",
    "فونديدنيس_ويثدراوالس_فبو_جلب_فبو_معدل": "fundedness.withdrawals.vpw.get_vpw_rate",
    "فونديدنيس_ويثدراوالس_كومباريسون_ستراتيجي_كومباريسون_نتيجة": "fundedness.withdrawals.comparison.StrategyComparisonResult",
    "فونديدنيس_ويثدراوالس_كومباريسون_ستراتيجي_كومباريسون_نتيجة_جلب_سوماري_تابل": "fundedness.withdrawals.comparison.StrategyComparisonResult.get_summary_table",
    "فونديدنيس_ويثدراوالس_كومباريسون_شغّل_ستراتيجي_سيمولاتيون": "fundedness.withdrawals.comparison.run_strategy_simulation",
    "فونديدنيس_ويثدراوالس_كومباريسون_كومبار_ستراتيجيس": "fundedness.withdrawals.comparison.compare_strategies",
    "فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_سموثيد_ميرتون_بوليسي": "fundedness.withdrawals.merton_optimal.SmoothedMertonPolicy",
    "فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_سموثيد_ميرتون_بوليسي_جلب_سبيندينج": "fundedness.withdrawals.merton_optimal.SmoothedMertonPolicy.get_spending",
    "فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_فلور_ادجوستيد_ميرتون_بوليسي": "fundedness.withdrawals.merton_optimal.FloorAdjustedMertonPolicy",
    "فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_فلور_ادجوستيد_ميرتون_بوليسي_جلب_سبيندينج": "fundedness.withdrawals.merton_optimal.FloorAdjustedMertonPolicy.get_spending",
    "فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_ميرتون_وبتيمال_سبيندينج_بوليسي": "fundedness.withdrawals.merton_optimal.MertonOptimalSpendingPolicy",
    "فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_ميرتون_وبتيمال_سبيندينج_بوليسي_جلب_سبيندينج": "fundedness.withdrawals.merton_optimal.MertonOptimalSpendingPolicy.get_spending",
    "فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_ميرتون_وبتيمال_سبيندينج_بوليسي_جلب_وبتيمال_معدل": "fundedness.withdrawals.merton_optimal.MertonOptimalSpendingPolicy.get_optimal_rate",
    "فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_ميرتون_وبتيمال_سبيندينج_بوليسي_جلب_ينيتيال_ويثدراوال": "fundedness.withdrawals.merton_optimal.MertonOptimalSpendingPolicy.get_initial_withdrawal",
    "فونديدنيس_ويثدراوالس_ميرتون_وبتيمال_ميرتون_وبتيمال_سبيندينج_بوليسي_كالكولات_ويثدراوال": "fundedness.withdrawals.merton_optimal.MertonOptimalSpendingPolicy.calculate_withdrawal",
}

FUNDEDNESS_CONSTS = {
    "فونديدنيس_موديلس_اسيتس_اسيت_كلاس_BONDS": "fundedness.models.assets.AssetClass.BONDS",
    "فونديدنيس_موديلس_اسيتس_اسيت_كلاس_CASH": "fundedness.models.assets.AssetClass.CASH",
    "فونديدنيس_موديلس_اسيتس_اسيت_كلاس_REAL_يستات": "fundedness.models.assets.AssetClass.REAL_ESTATE",
    "فونديدنيس_موديلس_اسيتس_اسيت_كلاس_التيرناتيفيس": "fundedness.models.assets.AssetClass.ALTERNATIVES",
    "فونديدنيس_موديلس_اسيتس_اسيت_كلاس_ستوكس": "fundedness.models.assets.AssetClass.STOCKS",
    "فونديدنيس_موديلس_اسيتس_اكاونت_نوع_HSA": "fundedness.models.assets.AccountType.HSA",
    "فونديدنيس_موديلس_اسيتس_اكاونت_نوع_TAX_ديفيريد": "fundedness.models.assets.AccountType.TAX_DEFERRED",
    "فونديدنيس_موديلس_اسيتس_اكاونت_نوع_TAX_يكسيمبت": "fundedness.models.assets.AccountType.TAX_EXEMPT",
    "فونديدنيس_موديلس_اسيتس_اكاونت_نوع_تاكسابل": "fundedness.models.assets.AccountType.TAXABLE",
    "فونديدنيس_موديلس_اسيتس_كونسينتراتيون_ليفيل_ديفيرسيفيد": "fundedness.models.assets.ConcentrationLevel.DIVERSIFIED",
    "فونديدنيس_موديلس_اسيتس_كونسينتراتيون_ليفيل_ستارتوب": "fundedness.models.assets.ConcentrationLevel.STARTUP",
    "فونديدنيس_موديلس_اسيتس_كونسينتراتيون_ليفيل_سيكتور": "fundedness.models.assets.ConcentrationLevel.SECTOR",
    "فونديدنيس_موديلس_اسيتس_كونسينتراتيون_ليفيل_سينجل_STOCK": "fundedness.models.assets.ConcentrationLevel.SINGLE_STOCK",
    "فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس_CASH": "fundedness.models.assets.LiquidityClass.CASH",
    "فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس_HOME_يكويتي": "fundedness.models.assets.LiquidityClass.HOME_EQUITY",
    "فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس_بريفات_بوسينيس": "fundedness.models.assets.LiquidityClass.PRIVATE_BUSINESS",
    "فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس_تاكسابل_INDEX": "fundedness.models.assets.LiquidityClass.TAXABLE_INDEX",
    "فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس_ريتيريمينت": "fundedness.models.assets.LiquidityClass.RETIREMENT",
    "فونديدنيس_موديلس_اسيتس_ليكويديتي_كلاس_ريستريكتيد": "fundedness.models.assets.LiquidityClass.RESTRICTED",
    "فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_DEBT": "fundedness.models.liabilities.LiabilityType.DEBT",
    "فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_TAXES": "fundedness.models.liabilities.LiabilityType.TAXES",
    "فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_ديسكريتيوناري_سبيندينج": "fundedness.models.liabilities.LiabilityType.DISCRETIONARY_SPENDING",
    "فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_ليجاسي_GOAL": "fundedness.models.liabilities.LiabilityType.LEGACY_GOAL",
    "فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_مورتجاج": "fundedness.models.liabilities.LiabilityType.MORTGAGE",
    "فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_هيلثكار": "fundedness.models.liabilities.LiabilityType.HEALTHCARE",
    "فونديدنيس_موديلس_ليابيليتيس_ليابيليتي_نوع_يسينتيال_سبيندينج": "fundedness.models.liabilities.LiabilityType.ESSENTIAL_SPENDING",
    "فونديدنيس_موديلس_ليابيليتيس_ينفلاتيون_لينكاج_CPI": "fundedness.models.liabilities.InflationLinkage.CPI",
    "فونديدنيس_موديلس_ليابيليتيس_ينفلاتيون_لينكاج_NONE": "fundedness.models.liabilities.InflationLinkage.NONE",
    "فونديدنيس_موديلس_ليابيليتيس_ينفلاتيون_لينكاج_WAGE": "fundedness.models.liabilities.InflationLinkage.WAGE",
    "فونديدنيس_موديلس_ليابيليتيس_ينفلاتيون_لينكاج_كوستوم": "fundedness.models.liabilities.InflationLinkage.CUSTOM",
    "فونديدنيس_موديلس_ليابيليتيس_ينفلاتيون_لينكاج_هيلثكار": "fundedness.models.liabilities.InflationLinkage.HEALTHCARE",
}

IMPORT_MODULES = ['fundedness', 'fundedness.allocation.base', 'fundedness.allocation.constant', 'fundedness.allocation.glidepath', 'fundedness.allocation.merton_optimal', 'fundedness.cefr', 'fundedness.liabilities', 'fundedness.liquidity', 'fundedness.merton', 'fundedness.models.assets', 'fundedness.models.household', 'fundedness.models.liabilities', 'fundedness.models.market', 'fundedness.models.simulation', 'fundedness.models.tax', 'fundedness.models.utility', 'fundedness.optimize', 'fundedness.policies', 'fundedness.risk', 'fundedness.simulate', 'fundedness.viz.colors', 'fundedness.viz.comparison', 'fundedness.viz.fan_chart', 'fundedness.viz.histogram', 'fundedness.viz.optimal', 'fundedness.viz.survival', 'fundedness.viz.tornado', 'fundedness.viz.waterfall', 'fundedness.withdrawals.base', 'fundedness.withdrawals.comparison', 'fundedness.withdrawals.fixed_swr', 'fundedness.withdrawals.guardrails', 'fundedness.withdrawals.merton_optimal', 'fundedness.withdrawals.rmd_style', 'fundedness.withdrawals.vpw']
IMPORT_CHECK = r"(?<![\w.])(?:fundedness)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FUNDEDNESS_HELP = [
    "# fundedness - مكتبة fundedness للغة APL",
]

_FUNDEDNESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fundedness_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FUNDEDNESS_CONSTS:
        return FUNDEDNESS_CONSTS[word]
    if word in FUNDEDNESS_FUNCS:
        return FUNDEDNESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FUNDEDNESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FUNDEDNESS_TOKEN.sub(_fundedness_replace, text)
