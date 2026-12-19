# مكتبة tsam للغة APL

مكتبة tsam للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tsam`.

## التثبيت

```
عمار مكتبة تحميل tsam
```

أو من داخل مشروعك:

```apl
استورد tsam
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tsam`، فلازم تكون متسطبة:

```
pip install tsam
```

## الكلمات اللي بتضيفها

**147 عنصراً عربياً** (الدوال: 132، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تسام_إعداد_K_ميدويدس` | `tsam.config.KMedoids` | دالة |
| `تسام_إعداد_K_ميدويدس_إلى_قاموس` | `tsam.config.KMedoids.to_dict` | دالة |
| `تسام_إعداد_K_ميدويدس_فروم_قاموس` | `tsam.config.KMedoids.from_dict` | دالة |
| `تسام_إعداد_K_مينس` | `tsam.config.KMeans` | دالة |
| `تسام_إعداد_K_مينس_إلى_قاموس` | `tsam.config.KMeans.to_dict` | دالة |
| `تسام_إعداد_K_مينس_فروم_قاموس` | `tsam.config.KMeans.from_dict` | دالة |
| `تسام_إعداد_أدنى_أقصى_متوسط` | `tsam.config.MinMaxMean` | دالة |
| `تسام_إعداد_أدنى_أقصى_متوسط_إلى_قاموس` | `tsam.config.MinMaxMean.to_dict` | دالة |
| `تسام_إعداد_أدنى_أقصى_متوسط_فروم_قاموس` | `tsam.config.MinMaxMean.from_dict` | دالة |
| `تسام_إعداد_ديستريبوتيون` | `tsam.config.Distribution` | دالة |
| `تسام_إعداد_ديستريبوتيون_إلى_قاموس` | `tsam.config.Distribution.to_dict` | دالة |
| `تسام_إعداد_ديستريبوتيون_فروم_قاموس` | `tsam.config.Distribution.from_dict` | دالة |
| `تسام_إعداد_ريبريسينتاتيون_إلى_قاموس` | `tsam.config.representation_to_dict` | دالة |
| `تسام_إعداد_ريبريسينتاتيون_فروم_قاموس` | `tsam.config.representation_from_dict` | دالة |
| `تسام_إعداد_سيجمينت_إعداد` | `tsam.config.SegmentConfig` | دالة |
| `تسام_إعداد_سيجمينت_إعداد_إلى_قاموس` | `tsam.config.SegmentConfig.to_dict` | دالة |
| `تسام_إعداد_سيجمينت_إعداد_فروم_قاموس` | `tsam.config.SegmentConfig.from_dict` | دالة |
| `تسام_إعداد_كلوستير_إعداد` | `tsam.config.ClusterConfig` | دالة |
| `تسام_إعداد_كلوستير_إعداد_إلى_قاموس` | `tsam.config.ClusterConfig.to_dict` | دالة |
| `تسام_إعداد_كلوستير_إعداد_جلب_ريبريسينتاتيون` | `tsam.config.ClusterConfig.get_representation` | دالة |
| `تسام_إعداد_كلوستير_إعداد_فروم_قاموس` | `tsam.config.ClusterConfig.from_dict` | دالة |
| `تسام_إعداد_ميثود_إلى_قاموس` | `tsam.config.method_to_dict` | دالة |
| `تسام_إعداد_ميثود_اسم` | `tsam.config.method_name` | دالة |
| `تسام_إعداد_ميثود_فروم_قاموس` | `tsam.config.method_from_dict` | دالة |
| `تسام_إعداد_يكستريم_إعداد` | `tsam.config.ExtremeConfig` | دالة |
| `تسام_إعداد_يكستريم_إعداد_إلى_قاموس` | `tsam.config.ExtremeConfig.to_dict` | دالة |
| `تسام_إعداد_يكستريم_إعداد_فروم_قاموس` | `tsam.config.ExtremeConfig.from_dict` | دالة |
| `تسام_إعداد_يكستريم_إعداد_يملك_يكستريميس` | `tsam.config.ExtremeConfig.has_extremes` | دالة |
| `تسام_ابي_اجريجات` | `tsam.api.aggregate` | دالة |
| `تسام_ابي_ونستاك_إلى_بيريودس` | `tsam.api.unstack_to_periods` | دالة |
| `تسام_الجوريثمس_دوراتيون_ريبريسينتاتيون_دوراتيون_ريبريسينتاتيون` | `tsam.algorithms.duration_representation.duration_representation` | دالة |
| `تسام_الجوريثمس_ريبريسينتاتيونس_ريبريسينتاتيونس` | `tsam.algorithms.representations.representations` | دالة |
| `تسام_الجوريثمس_ريبريسينتاتيونس_ماكسويد_ريبريسينتاتيون` | `tsam.algorithms.representations.maxoid_representation` | دالة |
| `تسام_الجوريثمس_ريبريسينتاتيونس_متوسط_ريبريسينتاتيون` | `tsam.algorithms.representations.mean_representation` | دالة |
| `تسام_الجوريثمس_ريبريسينتاتيونس_ميدويد_ريبريسينتاتيون` | `tsam.algorithms.representations.medoid_representation` | دالة |
| `تسام_الجوريثمس_ريبريسينتاتيونس_مينماكس_متوسط_ريبريسينتاتيون` | `tsam.algorithms.representations.minmax_mean_representation` | دالة |
| `تسام_الجوريثمس_سيجمينتاتيون_سيجمينتاتيون` | `tsam.algorithms.segmentation.segmentation` | دالة |
| `تسام_الجوريثمس_سيليكتيون_ديتيرمينيستيك_ارجماكس` | `tsam.algorithms.selection.deterministic_argmax` | دالة |
| `تسام_الجوريثمس_سيليكتيون_ديتيرمينيستيك_ارجمين` | `tsam.algorithms.selection.deterministic_argmin` | دالة |
| `تسام_الجوريثمس_ك_ماكسويدس_K_ماكسويدس` | `tsam.algorithms.k_maxoids.KMaxoids` | دالة |
| `تسام_الجوريثمس_ك_ماكسويدس_K_ماكسويدس_فيت` | `tsam.algorithms.k_maxoids.KMaxoids.fit` | دالة |
| `تسام_الجوريثمس_ك_ماكسويدس_K_ماكسويدس_ك_ماكسويدس` | `tsam.algorithms.k_maxoids.KMaxoids.k_maxoids` | دالة |
| `تسام_الجوريثمس_ك_ميدويدس_يكساكت_يكساكت_K_ميدويدس` | `tsam.algorithms.k_medoids_exact.ExactKMedoids` | دالة |
| `تسام_الجوريثمس_ك_ميدويدس_يكساكت_يكساكت_K_ميدويدس_فيت` | `tsam.algorithms.k_medoids_exact.ExactKMedoids.fit` | دالة |
| `تسام_الجوريثمس_كلوستيرينج_اسيجن_كلوستيرس` | `tsam.algorithms.clustering.assign_clusters` | دالة |
| `تسام_الجوريثمس_كلوستيرينج_دينسيفي_لابيلس` | `tsam.algorithms.clustering.densify_labels` | دالة |
| `تسام_الجوريثمس_كلوستيرينج_كلوستير_اند_ريبريسينت` | `tsam.algorithms.clustering.cluster_and_represent` | دالة |
| `تسام_الجوريثمس_كونكورينسي_كومبوت_ورديرينج` | `tsam.algorithms.concurrency.compute_ordering` | دالة |
| `تسام_بلوت_اتريبوت_سباك` | `tsam.plot.AttributeSpace` | دالة |
| `تسام_بلوت_اتريبوت_سباك_أضف_مسار` | `tsam.plot.AttributeSpace.add_path` | دالة |
| `تسام_بلوت_اتريبوت_سباك_شو` | `tsam.plot.AttributeSpace.show` | دالة |
| `تسام_بلوت_كومبار_بارتيتيونس` | `tsam.plot.compare_partitions` | دالة |
| `تسام_بلوت_نتيجة_بلوت_اكسيسور` | `tsam.plot.ResultPlotAccessor` | دالة |
| `تسام_بلوت_نتيجة_بلوت_اكسيسور_اكوراسي` | `tsam.plot.ResultPlotAccessor.accuracy` | دالة |
| `تسام_بلوت_نتيجة_بلوت_اكسيسور_ريسيدوالس` | `tsam.plot.ResultPlotAccessor.residuals` | دالة |
| `تسام_بلوت_نتيجة_بلوت_اكسيسور_سيجمينت_دوراتيونس` | `tsam.plot.ResultPlotAccessor.segment_durations` | دالة |
| `تسام_بلوت_نتيجة_بلوت_اكسيسور_فيتور_سباك` | `tsam.plot.ResultPlotAccessor.feature_space` | دالة |
| `تسام_بلوت_نتيجة_بلوت_اكسيسور_كلوستير_ريبريسينتاتيفيس` | `tsam.plot.ResultPlotAccessor.cluster_representatives` | دالة |
| `تسام_بلوت_نتيجة_بلوت_اكسيسور_كلوستير_كاونتس` | `tsam.plot.ResultPlotAccessor.cluster_counts` | دالة |
| `تسام_بلوت_نتيجة_بلوت_اكسيسور_كلوستير_ميمبيرس` | `tsam.plot.ResultPlotAccessor.cluster_members` | دالة |
| `تسام_بلوت_نتيجة_بلوت_اكسيسور_كلوستير_ويغتس` | `tsam.plot.ResultPlotAccessor.cluster_weights` | دالة |
| `تسام_بلوت_نتيجة_بلوت_اكسيسور_كلوستيرس_وفير_وقت` | `tsam.plot.ResultPlotAccessor.clusters_over_time` | دالة |
| `تسام_بلوت_نتيجة_بلوت_اكسيسور_كومبار` | `tsam.plot.ResultPlotAccessor.compare` | دالة |
| `تسام_بيبيلين_أنواع_بريباريد_بيانات` | `tsam.pipeline.types.PreparedData` | دالة |
| `تسام_بيبيلين_أنواع_بريديف_بارامس` | `tsam.pipeline.types.PredefParams` | دالة |
| `تسام_بيبيلين_أنواع_بيبيلين_إعداد` | `tsam.pipeline.types.PipelineConfig` | دالة |
| `تسام_بيبيلين_أنواع_بيبيلين_نتيجة` | `tsam.pipeline.types.PipelineResult` | دالة |
| `تسام_بيبيلين_أنواع_بيبيلين_نتيجة_اكوراسي_ينديكاتورس` | `tsam.pipeline.types.PipelineResult.accuracy_indicators` | دالة |
| `تسام_بيبيلين_أنواع_بيريود_بروفيليس` | `tsam.pipeline.types.PeriodProfiles` | دالة |
| `تسام_بيبيلين_أنواع_ريفينيد_ريبريسينتاتيفيس` | `tsam.pipeline.types.RefinedRepresentatives` | دالة |
| `تسام_بيبيلين_أنواع_كلوستير_اسيجنمينت` | `tsam.pipeline.types.ClusterAssignment` | دالة |
| `تسام_بيبيلين_أنواع_نورماليزيد_بيانات` | `tsam.pipeline.types.NormalizedData` | دالة |
| `تسام_بيبيلين_أنواع_يكستريم_بيريود` | `tsam.pipeline.types.ExtremePeriod` | دالة |
| `تسام_بيبيلين_اكوراسي_ريكونستروكت` | `tsam.pipeline.accuracy.reconstruct` | دالة |
| `تسام_بيبيلين_اكوراسي_كومبوت_اكوراسي` | `tsam.pipeline.accuracy.compute_accuracy` | دالة |
| `تسام_بيبيلين_اكوراسي_كومبوت_كونكورينسي` | `tsam.pipeline.accuracy.compute_concurrency` | دالة |
| `تسام_بيبيلين_بيريودس_أضف_بيريود_مجموع_فيتوريس` | `tsam.pipeline.periods.add_period_sum_features` | دالة |
| `تسام_بيبيلين_بيريودس_ونستاك_إلى_بيريودس` | `tsam.pipeline.periods.unstack_to_periods` | دالة |
| `تسام_بيبيلين_ريسكال_ريسكال_ريبريسينتاتيفيس` | `tsam.pipeline.rescale.rescale_representatives` | دالة |
| `تسام_بيبيلين_سيجمينتاتيون_سيجمينت_تيبيكال_بيريودس` | `tsam.pipeline.segmentation.segment_typical_periods` | دالة |
| `تسام_بيبيلين_كلوستيرينج_كلوستير_بيريودس` | `tsam.pipeline.clustering.cluster_periods` | دالة |
| `تسام_بيبيلين_كلوستيرينج_كلوستير_مرتب_بيريودس` | `tsam.pipeline.clustering.cluster_sorted_periods` | دالة |
| `تسام_بيبيلين_كلوستيرينج_وس_بريديفينيد_اسيجنمينتس` | `tsam.pipeline.clustering.use_predefined_assignments` | دالة |
| `تسام_بيبيلين_نورماليز_دينورماليز` | `tsam.pipeline.normalize.denormalize` | دالة |
| `تسام_بيبيلين_نورماليز_نورماليز` | `tsam.pipeline.normalize.normalize` | دالة |
| `تسام_بيبيلين_ورتشيستراتور_بريبار_بيانات` | `tsam.pipeline.orchestrator.prepare_data` | دالة |
| `تسام_بيبيلين_ورتشيستراتور_بويلد_نتيجة` | `tsam.pipeline.orchestrator.build_result` | دالة |
| `تسام_بيبيلين_ورتشيستراتور_ريفين_ريبريسينتاتيفيس` | `tsam.pipeline.orchestrator.refine_representatives` | دالة |
| `تسام_بيبيلين_ورتشيستراتور_شغّل_بيبيلين` | `tsam.pipeline.orchestrator.run_pipeline` | دالة |
| `تسام_بيبيلين_ورتشيستراتور_كلوستير_كانديداتيس` | `tsam.pipeline.orchestrator.cluster_candidates` | دالة |
| `تسام_بيبيلين_يكستريميس_أضف_يكستريم_بيريودس` | `tsam.pipeline.extremes.add_extreme_periods` | دالة |
| `تسام_تونينج_تونينج_نتيجة` | `tsam.tuning.TuningResult` | دالة |
| `تسام_تونينج_تونينج_نتيجة_بلوت` | `tsam.tuning.TuningResult.plot` | دالة |
| `تسام_تونينج_تونينج_نتيجة_جد_حسب_تيميستيبس` | `tsam.tuning.TuningResult.find_by_timesteps` | دالة |
| `تسام_تونينج_تونينج_نتيجة_جد_حسب_رمس` | `tsam.tuning.TuningResult.find_by_rmse` | دالة |
| `تسام_تونينج_جد_باريتو_فرونت` | `tsam.tuning.find_pareto_front` | دالة |
| `تسام_تونينج_جد_سيجمينتس_فور_ريدوكتيون` | `tsam.tuning.find_segments_for_reduction` | دالة |
| `تسام_تونينج_جد_كلوستيرس_فور_ريدوكتيون` | `tsam.tuning.find_clusters_for_reduction` | دالة |
| `تسام_تونينج_جد_وبتيمال_كومبيناتيون` | `tsam.tuning.find_optimal_combination` | دالة |
| `تسام_كومونس_بارس_دوراتيون_ساعات` | `tsam.commons.parse_duration_hours` | دالة |
| `تسام_كومونس_باونديد_واتير_فيل` | `tsam.commons.bounded_water_fill` | دالة |
| `تسام_كومونس_وقت_فهرس_إلى_قاموس` | `tsam.commons.time_index_to_dict` | دالة |
| `تسام_كومونس_وقت_فهرس_فروم_قاموس` | `tsam.commons.time_index_from_dict` | دالة |
| `تسام_كومونس_ويغتيد_رمس` | `tsam.commons.weighted_rms` | دالة |
| `تسام_كومونس_ويغتيد_متوسط` | `tsam.commons.weighted_mean` | دالة |
| `تسام_كومونس_ينفير_ريسولوتيون` | `tsam.commons.infer_resolution` | دالة |
| `تسام_نتيجة_اجريجاتيون_نتيجة` | `tsam.result.AggregationResult` | دالة |
| `تسام_نتيجة_اجريجاتيون_نتيجة_إلى_قاموس` | `tsam.result.AggregationResult.to_dict` | دالة |
| `تسام_نتيجة_اجريجاتيون_نتيجة_اسيجنمينتس` | `tsam.result.AggregationResult.assignments` | دالة |
| `تسام_نتيجة_اجريجاتيون_نتيجة_اكوراسي` | `tsam.result.AggregationResult.accuracy` | دالة |
| `تسام_نتيجة_اجريجاتيون_نتيجة_بلوت` | `tsam.result.AggregationResult.plot` | دالة |
| `تسام_نتيجة_اجريجاتيون_نتيجة_ديساجريجات` | `tsam.result.AggregationResult.disaggregate` | دالة |
| `تسام_نتيجة_اجريجاتيون_نتيجة_ريسيدوالس` | `tsam.result.AggregationResult.residuals` | دالة |
| `تسام_نتيجة_اجريجاتيون_نتيجة_ريكونستروكتيد` | `tsam.result.AggregationResult.reconstructed` | دالة |
| `تسام_نتيجة_اجريجاتيون_نتيجة_كلوستير_اسيجنمينتس` | `tsam.result.AggregationResult.cluster_assignments` | دالة |
| `تسام_نتيجة_اجريجاتيون_نتيجة_كونكورينسي` | `tsam.result.AggregationResult.concurrency` | دالة |
| `تسام_نتيجة_اجريجاتيون_نتيجة_ن_سيجمينتس` | `tsam.result.AggregationResult.n_segments` | دالة |
| `تسام_نتيجة_اجريجاتيون_نتيجة_ن_كلوستيرس` | `tsam.result.AggregationResult.n_clusters` | دالة |
| `تسام_نتيجة_اجريجاتيون_نتيجة_وريجينال` | `tsam.result.AggregationResult.original` | دالة |
| `تسام_نتيجة_اكوراسي_ميتريكس` | `tsam.result.AccuracyMetrics` | دالة |
| `تسام_نتيجة_كلوستيرينج_نتيجة` | `tsam.result.ClusteringResult` | دالة |
| `تسام_نتيجة_كلوستيرينج_نتيجة_إلى_جسون` | `tsam.result.ClusteringResult.to_json` | دالة |
| `تسام_نتيجة_كلوستيرينج_نتيجة_إلى_داتافرام` | `tsam.result.ClusteringResult.to_dataframe` | دالة |
| `تسام_نتيجة_كلوستيرينج_نتيجة_إلى_قاموس` | `tsam.result.ClusteringResult.to_dict` | دالة |
| `تسام_نتيجة_كلوستيرينج_نتيجة_ابلي` | `tsam.result.ClusteringResult.apply` | دالة |
| `تسام_نتيجة_كلوستيرينج_نتيجة_ديساجريجات` | `tsam.result.ClusteringResult.disaggregate` | دالة |
| `تسام_نتيجة_كلوستيرينج_نتيجة_سيجمينت_داتافرام` | `tsam.result.ClusteringResult.segment_dataframe` | دالة |
| `تسام_نتيجة_كلوستيرينج_نتيجة_فروم_بيبيلين` | `tsam.result.ClusteringResult.from_pipeline` | دالة |
| `تسام_نتيجة_كلوستيرينج_نتيجة_فروم_جسون` | `tsam.result.ClusteringResult.from_json` | دالة |
| `تسام_نتيجة_كلوستيرينج_نتيجة_فروم_قاموس` | `tsam.result.ClusteringResult.from_dict` | دالة |
| `تسام_نتيجة_كونكورينسي_ميتريكس` | `tsam.result.ConcurrencyMetrics` | دالة |
| `تسام_ويغتس_فاليدات_ويغتس` | `tsam.weights.validate_weights` | دالة |
| `تسام_ابي_TYPE_تشيكينج` | `tsam.api.TYPE_CHECKING` | ثابت |
| `تسام_الجوريثمس_سيجمينتاتيون_TYPE_تشيكينج` | `tsam.algorithms.segmentation.TYPE_CHECKING` | ثابت |
| `تسام_الجوريثمس_ك_ماكسويدس_TYPE_تشيكينج` | `tsam.algorithms.k_maxoids.TYPE_CHECKING` | ثابت |
| `تسام_الجوريثمس_ك_ميدويدس_يكساكت_TYPE_تشيكينج` | `tsam.algorithms.k_medoids_exact.TYPE_CHECKING` | ثابت |
| `تسام_الجوريثمس_كلوستيرينج_TYPE_تشيكينج` | `tsam.algorithms.clustering.TYPE_CHECKING` | ثابت |
| `تسام_بلوت_TYPE_تشيكينج` | `tsam.plot.TYPE_CHECKING` | ثابت |
| `تسام_بيبيلين_أنواع_TYPE_تشيكينج` | `tsam.pipeline.types.TYPE_CHECKING` | ثابت |
| `تسام_بيبيلين_اكوراسي_TYPE_تشيكينج` | `tsam.pipeline.accuracy.TYPE_CHECKING` | ثابت |
| `تسام_بيبيلين_ريسكال_TYPE_تشيكينج` | `tsam.pipeline.rescale.TYPE_CHECKING` | ثابت |
| `تسام_بيبيلين_سيجمينتاتيون_TYPE_تشيكينج` | `tsam.pipeline.segmentation.TYPE_CHECKING` | ثابت |
| `تسام_بيبيلين_كلوستيرينج_TYPE_تشيكينج` | `tsam.pipeline.clustering.TYPE_CHECKING` | ثابت |
| `تسام_بيبيلين_يكستريميس_TYPE_تشيكينج` | `tsam.pipeline.extremes.TYPE_CHECKING` | ثابت |
| `تسام_تونينج_TYPE_تشيكينج` | `tsam.tuning.TYPE_CHECKING` | ثابت |
| `تسام_نتيجة_TYPE_تشيكينج` | `tsam.result.TYPE_CHECKING` | ثابت |
| `تسام_ويغتس_TYPE_تشيكينج` | `tsam.weights.TYPE_CHECKING` | ثابت |
