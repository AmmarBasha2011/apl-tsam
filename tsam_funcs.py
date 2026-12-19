"""مولّد تلقائياً — مكتبة tsam لـ APL.

مكتبة tsam للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tsam، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TSAM_FUNCS = {
    "تسام_إعداد_K_ميدويدس": "tsam.config.KMedoids",
    "تسام_إعداد_K_ميدويدس_إلى_قاموس": "tsam.config.KMedoids.to_dict",
    "تسام_إعداد_K_ميدويدس_فروم_قاموس": "tsam.config.KMedoids.from_dict",
    "تسام_إعداد_K_مينس": "tsam.config.KMeans",
    "تسام_إعداد_K_مينس_إلى_قاموس": "tsam.config.KMeans.to_dict",
    "تسام_إعداد_K_مينس_فروم_قاموس": "tsam.config.KMeans.from_dict",
    "تسام_إعداد_أدنى_أقصى_متوسط": "tsam.config.MinMaxMean",
    "تسام_إعداد_أدنى_أقصى_متوسط_إلى_قاموس": "tsam.config.MinMaxMean.to_dict",
    "تسام_إعداد_أدنى_أقصى_متوسط_فروم_قاموس": "tsam.config.MinMaxMean.from_dict",
    "تسام_إعداد_ديستريبوتيون": "tsam.config.Distribution",
    "تسام_إعداد_ديستريبوتيون_إلى_قاموس": "tsam.config.Distribution.to_dict",
    "تسام_إعداد_ديستريبوتيون_فروم_قاموس": "tsam.config.Distribution.from_dict",
    "تسام_إعداد_ريبريسينتاتيون_إلى_قاموس": "tsam.config.representation_to_dict",
    "تسام_إعداد_ريبريسينتاتيون_فروم_قاموس": "tsam.config.representation_from_dict",
    "تسام_إعداد_سيجمينت_إعداد": "tsam.config.SegmentConfig",
    "تسام_إعداد_سيجمينت_إعداد_إلى_قاموس": "tsam.config.SegmentConfig.to_dict",
    "تسام_إعداد_سيجمينت_إعداد_فروم_قاموس": "tsam.config.SegmentConfig.from_dict",
    "تسام_إعداد_كلوستير_إعداد": "tsam.config.ClusterConfig",
    "تسام_إعداد_كلوستير_إعداد_إلى_قاموس": "tsam.config.ClusterConfig.to_dict",
    "تسام_إعداد_كلوستير_إعداد_جلب_ريبريسينتاتيون": "tsam.config.ClusterConfig.get_representation",
    "تسام_إعداد_كلوستير_إعداد_فروم_قاموس": "tsam.config.ClusterConfig.from_dict",
    "تسام_إعداد_ميثود_إلى_قاموس": "tsam.config.method_to_dict",
    "تسام_إعداد_ميثود_اسم": "tsam.config.method_name",
    "تسام_إعداد_ميثود_فروم_قاموس": "tsam.config.method_from_dict",
    "تسام_إعداد_يكستريم_إعداد": "tsam.config.ExtremeConfig",
    "تسام_إعداد_يكستريم_إعداد_إلى_قاموس": "tsam.config.ExtremeConfig.to_dict",
    "تسام_إعداد_يكستريم_إعداد_فروم_قاموس": "tsam.config.ExtremeConfig.from_dict",
    "تسام_إعداد_يكستريم_إعداد_يملك_يكستريميس": "tsam.config.ExtremeConfig.has_extremes",
    "تسام_ابي_اجريجات": "tsam.api.aggregate",
    "تسام_ابي_ونستاك_إلى_بيريودس": "tsam.api.unstack_to_periods",
    "تسام_الجوريثمس_دوراتيون_ريبريسينتاتيون_دوراتيون_ريبريسينتاتيون": "tsam.algorithms.duration_representation.duration_representation",
    "تسام_الجوريثمس_ريبريسينتاتيونس_ريبريسينتاتيونس": "tsam.algorithms.representations.representations",
    "تسام_الجوريثمس_ريبريسينتاتيونس_ماكسويد_ريبريسينتاتيون": "tsam.algorithms.representations.maxoid_representation",
    "تسام_الجوريثمس_ريبريسينتاتيونس_متوسط_ريبريسينتاتيون": "tsam.algorithms.representations.mean_representation",
    "تسام_الجوريثمس_ريبريسينتاتيونس_ميدويد_ريبريسينتاتيون": "tsam.algorithms.representations.medoid_representation",
    "تسام_الجوريثمس_ريبريسينتاتيونس_مينماكس_متوسط_ريبريسينتاتيون": "tsam.algorithms.representations.minmax_mean_representation",
    "تسام_الجوريثمس_سيجمينتاتيون_سيجمينتاتيون": "tsam.algorithms.segmentation.segmentation",
    "تسام_الجوريثمس_سيليكتيون_ديتيرمينيستيك_ارجماكس": "tsam.algorithms.selection.deterministic_argmax",
    "تسام_الجوريثمس_سيليكتيون_ديتيرمينيستيك_ارجمين": "tsam.algorithms.selection.deterministic_argmin",
    "تسام_الجوريثمس_ك_ماكسويدس_K_ماكسويدس": "tsam.algorithms.k_maxoids.KMaxoids",
    "تسام_الجوريثمس_ك_ماكسويدس_K_ماكسويدس_فيت": "tsam.algorithms.k_maxoids.KMaxoids.fit",
    "تسام_الجوريثمس_ك_ماكسويدس_K_ماكسويدس_ك_ماكسويدس": "tsam.algorithms.k_maxoids.KMaxoids.k_maxoids",
    "تسام_الجوريثمس_ك_ميدويدس_يكساكت_يكساكت_K_ميدويدس": "tsam.algorithms.k_medoids_exact.ExactKMedoids",
    "تسام_الجوريثمس_ك_ميدويدس_يكساكت_يكساكت_K_ميدويدس_فيت": "tsam.algorithms.k_medoids_exact.ExactKMedoids.fit",
    "تسام_الجوريثمس_كلوستيرينج_اسيجن_كلوستيرس": "tsam.algorithms.clustering.assign_clusters",
    "تسام_الجوريثمس_كلوستيرينج_دينسيفي_لابيلس": "tsam.algorithms.clustering.densify_labels",
    "تسام_الجوريثمس_كلوستيرينج_كلوستير_اند_ريبريسينت": "tsam.algorithms.clustering.cluster_and_represent",
    "تسام_الجوريثمس_كونكورينسي_كومبوت_ورديرينج": "tsam.algorithms.concurrency.compute_ordering",
    "تسام_بلوت_اتريبوت_سباك": "tsam.plot.AttributeSpace",
    "تسام_بلوت_اتريبوت_سباك_أضف_مسار": "tsam.plot.AttributeSpace.add_path",
    "تسام_بلوت_اتريبوت_سباك_شو": "tsam.plot.AttributeSpace.show",
    "تسام_بلوت_كومبار_بارتيتيونس": "tsam.plot.compare_partitions",
    "تسام_بلوت_نتيجة_بلوت_اكسيسور": "tsam.plot.ResultPlotAccessor",
    "تسام_بلوت_نتيجة_بلوت_اكسيسور_اكوراسي": "tsam.plot.ResultPlotAccessor.accuracy",
    "تسام_بلوت_نتيجة_بلوت_اكسيسور_ريسيدوالس": "tsam.plot.ResultPlotAccessor.residuals",
    "تسام_بلوت_نتيجة_بلوت_اكسيسور_سيجمينت_دوراتيونس": "tsam.plot.ResultPlotAccessor.segment_durations",
    "تسام_بلوت_نتيجة_بلوت_اكسيسور_فيتور_سباك": "tsam.plot.ResultPlotAccessor.feature_space",
    "تسام_بلوت_نتيجة_بلوت_اكسيسور_كلوستير_ريبريسينتاتيفيس": "tsam.plot.ResultPlotAccessor.cluster_representatives",
    "تسام_بلوت_نتيجة_بلوت_اكسيسور_كلوستير_كاونتس": "tsam.plot.ResultPlotAccessor.cluster_counts",
    "تسام_بلوت_نتيجة_بلوت_اكسيسور_كلوستير_ميمبيرس": "tsam.plot.ResultPlotAccessor.cluster_members",
    "تسام_بلوت_نتيجة_بلوت_اكسيسور_كلوستير_ويغتس": "tsam.plot.ResultPlotAccessor.cluster_weights",
    "تسام_بلوت_نتيجة_بلوت_اكسيسور_كلوستيرس_وفير_وقت": "tsam.plot.ResultPlotAccessor.clusters_over_time",
    "تسام_بلوت_نتيجة_بلوت_اكسيسور_كومبار": "tsam.plot.ResultPlotAccessor.compare",
    "تسام_بيبيلين_أنواع_بريباريد_بيانات": "tsam.pipeline.types.PreparedData",
    "تسام_بيبيلين_أنواع_بريديف_بارامس": "tsam.pipeline.types.PredefParams",
    "تسام_بيبيلين_أنواع_بيبيلين_إعداد": "tsam.pipeline.types.PipelineConfig",
    "تسام_بيبيلين_أنواع_بيبيلين_نتيجة": "tsam.pipeline.types.PipelineResult",
    "تسام_بيبيلين_أنواع_بيبيلين_نتيجة_اكوراسي_ينديكاتورس": "tsam.pipeline.types.PipelineResult.accuracy_indicators",
    "تسام_بيبيلين_أنواع_بيريود_بروفيليس": "tsam.pipeline.types.PeriodProfiles",
    "تسام_بيبيلين_أنواع_ريفينيد_ريبريسينتاتيفيس": "tsam.pipeline.types.RefinedRepresentatives",
    "تسام_بيبيلين_أنواع_كلوستير_اسيجنمينت": "tsam.pipeline.types.ClusterAssignment",
    "تسام_بيبيلين_أنواع_نورماليزيد_بيانات": "tsam.pipeline.types.NormalizedData",
    "تسام_بيبيلين_أنواع_يكستريم_بيريود": "tsam.pipeline.types.ExtremePeriod",
    "تسام_بيبيلين_اكوراسي_ريكونستروكت": "tsam.pipeline.accuracy.reconstruct",
    "تسام_بيبيلين_اكوراسي_كومبوت_اكوراسي": "tsam.pipeline.accuracy.compute_accuracy",
    "تسام_بيبيلين_اكوراسي_كومبوت_كونكورينسي": "tsam.pipeline.accuracy.compute_concurrency",
    "تسام_بيبيلين_بيريودس_أضف_بيريود_مجموع_فيتوريس": "tsam.pipeline.periods.add_period_sum_features",
    "تسام_بيبيلين_بيريودس_ونستاك_إلى_بيريودس": "tsam.pipeline.periods.unstack_to_periods",
    "تسام_بيبيلين_ريسكال_ريسكال_ريبريسينتاتيفيس": "tsam.pipeline.rescale.rescale_representatives",
    "تسام_بيبيلين_سيجمينتاتيون_سيجمينت_تيبيكال_بيريودس": "tsam.pipeline.segmentation.segment_typical_periods",
    "تسام_بيبيلين_كلوستيرينج_كلوستير_بيريودس": "tsam.pipeline.clustering.cluster_periods",
    "تسام_بيبيلين_كلوستيرينج_كلوستير_مرتب_بيريودس": "tsam.pipeline.clustering.cluster_sorted_periods",
    "تسام_بيبيلين_كلوستيرينج_وس_بريديفينيد_اسيجنمينتس": "tsam.pipeline.clustering.use_predefined_assignments",
    "تسام_بيبيلين_نورماليز_دينورماليز": "tsam.pipeline.normalize.denormalize",
    "تسام_بيبيلين_نورماليز_نورماليز": "tsam.pipeline.normalize.normalize",
    "تسام_بيبيلين_ورتشيستراتور_بريبار_بيانات": "tsam.pipeline.orchestrator.prepare_data",
    "تسام_بيبيلين_ورتشيستراتور_بويلد_نتيجة": "tsam.pipeline.orchestrator.build_result",
    "تسام_بيبيلين_ورتشيستراتور_ريفين_ريبريسينتاتيفيس": "tsam.pipeline.orchestrator.refine_representatives",
    "تسام_بيبيلين_ورتشيستراتور_شغّل_بيبيلين": "tsam.pipeline.orchestrator.run_pipeline",
    "تسام_بيبيلين_ورتشيستراتور_كلوستير_كانديداتيس": "tsam.pipeline.orchestrator.cluster_candidates",
    "تسام_بيبيلين_يكستريميس_أضف_يكستريم_بيريودس": "tsam.pipeline.extremes.add_extreme_periods",
    "تسام_تونينج_تونينج_نتيجة": "tsam.tuning.TuningResult",
    "تسام_تونينج_تونينج_نتيجة_بلوت": "tsam.tuning.TuningResult.plot",
    "تسام_تونينج_تونينج_نتيجة_جد_حسب_تيميستيبس": "tsam.tuning.TuningResult.find_by_timesteps",
    "تسام_تونينج_تونينج_نتيجة_جد_حسب_رمس": "tsam.tuning.TuningResult.find_by_rmse",
    "تسام_تونينج_جد_باريتو_فرونت": "tsam.tuning.find_pareto_front",
    "تسام_تونينج_جد_سيجمينتس_فور_ريدوكتيون": "tsam.tuning.find_segments_for_reduction",
    "تسام_تونينج_جد_كلوستيرس_فور_ريدوكتيون": "tsam.tuning.find_clusters_for_reduction",
    "تسام_تونينج_جد_وبتيمال_كومبيناتيون": "tsam.tuning.find_optimal_combination",
    "تسام_كومونس_بارس_دوراتيون_ساعات": "tsam.commons.parse_duration_hours",
    "تسام_كومونس_باونديد_واتير_فيل": "tsam.commons.bounded_water_fill",
    "تسام_كومونس_وقت_فهرس_إلى_قاموس": "tsam.commons.time_index_to_dict",
    "تسام_كومونس_وقت_فهرس_فروم_قاموس": "tsam.commons.time_index_from_dict",
    "تسام_كومونس_ويغتيد_رمس": "tsam.commons.weighted_rms",
    "تسام_كومونس_ويغتيد_متوسط": "tsam.commons.weighted_mean",
    "تسام_كومونس_ينفير_ريسولوتيون": "tsam.commons.infer_resolution",
    "تسام_نتيجة_اجريجاتيون_نتيجة": "tsam.result.AggregationResult",
    "تسام_نتيجة_اجريجاتيون_نتيجة_إلى_قاموس": "tsam.result.AggregationResult.to_dict",
    "تسام_نتيجة_اجريجاتيون_نتيجة_اسيجنمينتس": "tsam.result.AggregationResult.assignments",
    "تسام_نتيجة_اجريجاتيون_نتيجة_اكوراسي": "tsam.result.AggregationResult.accuracy",
    "تسام_نتيجة_اجريجاتيون_نتيجة_بلوت": "tsam.result.AggregationResult.plot",
    "تسام_نتيجة_اجريجاتيون_نتيجة_ديساجريجات": "tsam.result.AggregationResult.disaggregate",
    "تسام_نتيجة_اجريجاتيون_نتيجة_ريسيدوالس": "tsam.result.AggregationResult.residuals",
    "تسام_نتيجة_اجريجاتيون_نتيجة_ريكونستروكتيد": "tsam.result.AggregationResult.reconstructed",
    "تسام_نتيجة_اجريجاتيون_نتيجة_كلوستير_اسيجنمينتس": "tsam.result.AggregationResult.cluster_assignments",
    "تسام_نتيجة_اجريجاتيون_نتيجة_كونكورينسي": "tsam.result.AggregationResult.concurrency",
    "تسام_نتيجة_اجريجاتيون_نتيجة_ن_سيجمينتس": "tsam.result.AggregationResult.n_segments",
    "تسام_نتيجة_اجريجاتيون_نتيجة_ن_كلوستيرس": "tsam.result.AggregationResult.n_clusters",
    "تسام_نتيجة_اجريجاتيون_نتيجة_وريجينال": "tsam.result.AggregationResult.original",
    "تسام_نتيجة_اكوراسي_ميتريكس": "tsam.result.AccuracyMetrics",
    "تسام_نتيجة_كلوستيرينج_نتيجة": "tsam.result.ClusteringResult",
    "تسام_نتيجة_كلوستيرينج_نتيجة_إلى_جسون": "tsam.result.ClusteringResult.to_json",
    "تسام_نتيجة_كلوستيرينج_نتيجة_إلى_داتافرام": "tsam.result.ClusteringResult.to_dataframe",
    "تسام_نتيجة_كلوستيرينج_نتيجة_إلى_قاموس": "tsam.result.ClusteringResult.to_dict",
    "تسام_نتيجة_كلوستيرينج_نتيجة_ابلي": "tsam.result.ClusteringResult.apply",
    "تسام_نتيجة_كلوستيرينج_نتيجة_ديساجريجات": "tsam.result.ClusteringResult.disaggregate",
    "تسام_نتيجة_كلوستيرينج_نتيجة_سيجمينت_داتافرام": "tsam.result.ClusteringResult.segment_dataframe",
    "تسام_نتيجة_كلوستيرينج_نتيجة_فروم_بيبيلين": "tsam.result.ClusteringResult.from_pipeline",
    "تسام_نتيجة_كلوستيرينج_نتيجة_فروم_جسون": "tsam.result.ClusteringResult.from_json",
    "تسام_نتيجة_كلوستيرينج_نتيجة_فروم_قاموس": "tsam.result.ClusteringResult.from_dict",
    "تسام_نتيجة_كونكورينسي_ميتريكس": "tsam.result.ConcurrencyMetrics",
    "تسام_ويغتس_فاليدات_ويغتس": "tsam.weights.validate_weights",
}

TSAM_CONSTS = {
    "تسام_ابي_TYPE_تشيكينج": "tsam.api.TYPE_CHECKING",
    "تسام_الجوريثمس_سيجمينتاتيون_TYPE_تشيكينج": "tsam.algorithms.segmentation.TYPE_CHECKING",
    "تسام_الجوريثمس_ك_ماكسويدس_TYPE_تشيكينج": "tsam.algorithms.k_maxoids.TYPE_CHECKING",
    "تسام_الجوريثمس_ك_ميدويدس_يكساكت_TYPE_تشيكينج": "tsam.algorithms.k_medoids_exact.TYPE_CHECKING",
    "تسام_الجوريثمس_كلوستيرينج_TYPE_تشيكينج": "tsam.algorithms.clustering.TYPE_CHECKING",
    "تسام_بلوت_TYPE_تشيكينج": "tsam.plot.TYPE_CHECKING",
    "تسام_بيبيلين_أنواع_TYPE_تشيكينج": "tsam.pipeline.types.TYPE_CHECKING",
    "تسام_بيبيلين_اكوراسي_TYPE_تشيكينج": "tsam.pipeline.accuracy.TYPE_CHECKING",
    "تسام_بيبيلين_ريسكال_TYPE_تشيكينج": "tsam.pipeline.rescale.TYPE_CHECKING",
    "تسام_بيبيلين_سيجمينتاتيون_TYPE_تشيكينج": "tsam.pipeline.segmentation.TYPE_CHECKING",
    "تسام_بيبيلين_كلوستيرينج_TYPE_تشيكينج": "tsam.pipeline.clustering.TYPE_CHECKING",
    "تسام_بيبيلين_يكستريميس_TYPE_تشيكينج": "tsam.pipeline.extremes.TYPE_CHECKING",
    "تسام_تونينج_TYPE_تشيكينج": "tsam.tuning.TYPE_CHECKING",
    "تسام_نتيجة_TYPE_تشيكينج": "tsam.result.TYPE_CHECKING",
    "تسام_ويغتس_TYPE_تشيكينج": "tsam.weights.TYPE_CHECKING",
}

IMPORT_MODULES = ['tsam', 'tsam.algorithms.clustering', 'tsam.algorithms.concurrency', 'tsam.algorithms.duration_representation', 'tsam.algorithms.k_maxoids', 'tsam.algorithms.k_medoids_exact', 'tsam.algorithms.representations', 'tsam.algorithms.segmentation', 'tsam.algorithms.selection', 'tsam.api', 'tsam.commons', 'tsam.config', 'tsam.options', 'tsam.pipeline.accuracy', 'tsam.pipeline.clustering', 'tsam.pipeline.extremes', 'tsam.pipeline.normalize', 'tsam.pipeline.orchestrator', 'tsam.pipeline.periods', 'tsam.pipeline.rescale', 'tsam.pipeline.segmentation', 'tsam.pipeline.types', 'tsam.plot', 'tsam.result', 'tsam.tuning', 'tsam.weights']
IMPORT_CHECK = r"(?<![\w.])(?:tsam)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TSAM_HELP = [
    "# tsam - مكتبة tsam للغة APL",
]

_TSAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tsam_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TSAM_CONSTS:
        return TSAM_CONSTS[word]
    if word in TSAM_FUNCS:
        return TSAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TSAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TSAM_TOKEN.sub(_tsam_replace, text)
