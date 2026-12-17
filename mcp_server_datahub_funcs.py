"""مولّد تلقائياً — مكتبة mcp_server_datahub لـ APL.

مكتبة mcp_server_datahub للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_server_datahub، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_SERVER_DATAHUB_FUNCS = {
    "مكب_سيرفير_داتاهوب_ارج_فاليداتيون_كويرك_نص_قائمة": "mcp_server_datahub.arg_validation.coerce_str_list",
    "مكب_سيرفير_داتاهوب_تول_كونتيكست_تول_كونتيكست": "mcp_server_datahub.tool_context.ToolContext",
    "مكب_سيرفير_داتاهوب_تول_كونتيكست_تول_كونتيكست_جلب": "mcp_server_datahub.tool_context.ToolContext.get",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_جلب_اسبيكت_هيستوري": "mcp_server_datahub.tools.aspect_history.get_aspect_history",
    "مكب_سيرفير_داتاهوب_تولس_اسيرتيونس_جلب_داتاسيت_اسيرتيونس": "mcp_server_datahub.tools.assertions.get_dataset_assertions",
    "مكب_سيرفير_داتاهوب_تولس_تاجس_أضف_تاجس": "mcp_server_datahub.tools.tags.add_tags",
    "مكب_سيرفير_داتاهوب_تولس_تاجس_احذف_تاجس": "mcp_server_datahub.tools.tags.remove_tags",
    "مكب_سيرفير_داتاهوب_تولس_تيرمس_أضف_جلوساري_تيرمس": "mcp_server_datahub.tools.terms.add_glossary_terms",
    "مكب_سيرفير_داتاهوب_تولس_تيرمس_احذف_جلوساري_تيرمس": "mcp_server_datahub.tools.terms.remove_glossary_terms",
    "مكب_سيرفير_داتاهوب_تولس_داتاسيت_كويريس_جلب_داتاسيت_كويريس": "mcp_server_datahub.tools.dataset_queries.get_dataset_queries",
    "مكب_سيرفير_داتاهوب_تولس_دوكومينتس_جريب_دوكومينتس": "mcp_server_datahub.tools.documents.grep_documents",
    "مكب_سيرفير_داتاهوب_تولس_دوكومينتس_سيرتش_دوكومينتس": "mcp_server_datahub.tools.documents.search_documents",
    "مكب_سيرفير_داتاهوب_تولس_دومينس_احذف_دومينس": "mcp_server_datahub.tools.domains.remove_domains",
    "مكب_سيرفير_داتاهوب_تولس_دومينس_ضبط_دومينس": "mcp_server_datahub.tools.domains.set_domains",
    "مكب_سيرفير_داتاهوب_تولس_ديسكريبتيونس_حدّث_ديسكريبتيون": "mcp_server_datahub.tools.descriptions.update_description",
    "مكب_سيرفير_داتاهوب_تولس_ساف_دوكومينت_إنشاء_وسير_سكوبيد_دوكومينت": "mcp_server_datahub.tools.save_document.create_user_scoped_document",
    "مكب_سيرفير_داتاهوب_تولس_ساف_دوكومينت_ساف_دوكومينت": "mcp_server_datahub.tools.save_document.save_document",
    "مكب_سيرفير_داتاهوب_تولس_ساف_دوكومينت_هل_ساف_دوكومينت_ينابليد": "mcp_server_datahub.tools.save_document.is_save_document_enabled",
    "مكب_سيرفير_داتاهوب_تولس_ستروكتوريد_بروبيرتيس_أضف_ستروكتوريد_بروبيرتيس": "mcp_server_datahub.tools.structured_properties.add_structured_properties",
    "مكب_سيرفير_داتاهوب_تولس_ستروكتوريد_بروبيرتيس_احذف_ستروكتوريد_بروبيرتيس": "mcp_server_datahub.tools.structured_properties.remove_structured_properties",
    "مكب_سيرفير_داتاهوب_تولس_لينيج_اسيت_لينيج_API": "mcp_server_datahub.tools.lineage.AssetLineageAPI",
    "مكب_سيرفير_داتاهوب_تولس_لينيج_اسيت_لينيج_API_جلب_ديجري_صفّي": "mcp_server_datahub.tools.lineage.AssetLineageAPI.get_degree_filter",
    "مكب_سيرفير_داتاهوب_تولس_لينيج_اسيت_لينيج_API_جلب_لينيج": "mcp_server_datahub.tools.lineage.AssetLineageAPI.get_lineage",
    "مكب_سيرفير_داتاهوب_تولس_لينيج_اسيت_لينيج_ديريكتيف": "mcp_server_datahub.tools.lineage.AssetLineageDirective",
    "مكب_سيرفير_داتاهوب_تولس_لينيج_جلب_لينيج": "mcp_server_datahub.tools.lineage.get_lineage",
    "مكب_سيرفير_داتاهوب_تولس_لينيج_جلب_لينيج_باثس_بيتوين": "mcp_server_datahub.tools.lineage.get_lineage_paths_between",
    "مكب_سيرفير_داتاهوب_تولس_ونيرس_أضف_ونيرس": "mcp_server_datahub.tools.owners.add_owners",
    "مكب_سيرفير_داتاهوب_تولس_ونيرس_احذف_ونيرس": "mcp_server_datahub.tools.owners.remove_owners",
    "مكب_سيرفير_داتاهوب_تولس_ونيرس_ونيرشيب_نوع": "mcp_server_datahub.tools.owners.OwnershipType",
    "مكب_سيرفير_داتاهوب_تولس_ونيرس_ونيرشيب_نوع_إلى_ورن": "mcp_server_datahub.tools.owners.OwnershipType.to_urn",
    "مكب_سيرفير_داتاهوب_تولس_ينتيتيس_جلب_ينتيتيس": "mcp_server_datahub.tools.entities.get_entities",
    "مكب_سيرفير_داتاهوب_تولس_ينتيتيس_قائمة_ستشيما_فيلدس": "mcp_server_datahub.tools.entities.list_schema_fields",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_MCP_كونتيكست": "mcp_server_datahub.graphql_helpers.MCPContext",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_بارس_صفّي_ينبوت": "mcp_server_datahub.graphql_helpers.parse_filter_input",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_ترونكات_ديسكريبتيونس": "mcp_server_datahub.graphql_helpers.truncate_descriptions",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_ترونكات_كويري": "mcp_server_datahub.graphql_helpers.truncate_query",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_ترونكات_ويث_يليبسيس": "mcp_server_datahub.graphql_helpers.truncate_with_ellipsis",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_جلب_داتاهوب_كلينت": "mcp_server_datahub.graphql_helpers.get_datahub_client",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_جلب_مكب_كونتيكست": "mcp_server_datahub.graphql_helpers.get_mcp_context",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_سانيتيز_اند_ترونكات_ديسكريبتيون": "mcp_server_datahub.graphql_helpers.sanitize_and_truncate_description",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_سانيتيز_ماركدون_كونتينت": "mcp_server_datahub.graphql_helpers.sanitize_markdown_content",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_سانيتيز_هتمل_كونتينت": "mcp_server_datahub.graphql_helpers.sanitize_html_content",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_سيليكت_ريسولتس_ويثين_بودجيت": "mcp_server_datahub.graphql_helpers.select_results_within_budget",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_ضبط_داتاهوب_كلينت": "mcp_server_datahub.graphql_helpers.set_datahub_client",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_كلين_جقل_ريسبونس": "mcp_server_datahub.graphql_helpers.clean_gql_response",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_كلين_جلب_ينتيتيس_ريسبونس": "mcp_server_datahub.graphql_helpers.clean_get_entities_response",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_كلين_ريلاتيد_دوكومينتس_ريسبونس": "mcp_server_datahub.graphql_helpers.clean_related_documents_response",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_ميب_كونفيرت_إلى_ستشيما_فيلد_ورن": "mcp_server_datahub.graphql_helpers.maybe_convert_to_schema_field_urn",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_ويث_داتاهوب_كلينت": "mcp_server_datahub.graphql_helpers.with_datahub_client",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_يكستراكت_ستروكتوريد_بروبيرتيس": "mcp_server_datahub.graphql_helpers.extract_structured_properties",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_يكسيكوت_جرافقل": "mcp_server_datahub.graphql_helpers.execute_graphql",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_ينجيكت_ورلس_فور_ورنس": "mcp_server_datahub.graphql_helpers.inject_urls_for_urns",
    "مكب_سيرفير_داتاهوب_دوكومينت_تولس_ميدليوار_دوكومينت_تولس_ميدليوار": "mcp_server_datahub.document_tools_middleware.DocumentToolsMiddleware",
    "مكب_سيرفير_داتاهوب_دوكومينت_تولس_ميدليوار_دوكومينت_تولس_ميدليوار_عند_قائمة_تولس": "mcp_server_datahub.document_tools_middleware.DocumentToolsMiddleware.on_list_tools",
    "مكب_سيرفير_داتاهوب_دوكومينت_تولس_ميدليوار_صفّي_دوكومينت_تولس": "mcp_server_datahub.document_tools_middleware.filter_document_tools",
    "مكب_سيرفير_داتاهوب_سوب_ينتيتي_ورلس_سوب_ينتيتي_إعداد": "mcp_server_datahub.sub_entity_urls.SubEntityConfig",
    "مكب_سيرفير_داتاهوب_سوب_ينتيتي_ورلس_سوب_ينتيتي_ريسولفير": "mcp_server_datahub.sub_entity_urls.SubEntityResolver",
    "مكب_سيرفير_داتاهوب_سوب_ينتيتي_ورلس_سوب_ينتيتي_ريسولفير_ريسولف_بارينت_ورن": "mcp_server_datahub.sub_entity_urls.SubEntityResolver.resolve_parent_urn",
    "مكب_سيرفير_داتاهوب_سوب_ينتيتي_ورلس_سوب_ينتيتي_ريسولفير_ماك_ورل": "mcp_server_datahub.sub_entity_urls.SubEntityResolver.make_url",
    "مكب_سيرفير_داتاهوب_سوب_ينتيتي_ورلس_سوب_ينتيتي_ريسولفير_ورل_فور_ورن": "mcp_server_datahub.sub_entity_urls.SubEntityResolver.url_for_urn",
    "مكب_سيرفير_داتاهوب_سوب_ينتيتي_ورلس_ماك_سوب_ينتيتي_ورل": "mcp_server_datahub.sub_entity_urls.make_sub_entity_url",
    "مكب_سيرفير_داتاهوب_سوب_ينتيتي_ورلس_هل_سوب_ينتيتي_نوع": "mcp_server_datahub.sub_entity_urls.is_sub_entity_type",
    "مكب_سيرفير_داتاهوب_سيرتش_أعلام_سيرتش_أعلام_وفيريد": "mcp_server_datahub.search_flags.SearchFlagsOverride",
    "مكب_سيرفير_داتاهوب_سيرتش_أعلام_سيرتش_أعلام_وفيريد_ابلي": "mcp_server_datahub.search_flags.SearchFlagsOverride.apply",
    "مكب_سيرفير_داتاهوب_سيرتش_صفّي_بارسير_بارس_صفّي_نص": "mcp_server_datahub.search_filter_parser.parse_filter_string",
    "مكب_سيرفير_داتاهوب_عرض_بريفيرينك_عرض_بريفيرينك": "mcp_server_datahub.view_preference.ViewPreference",
    "مكب_سيرفير_داتاهوب_عرض_بريفيرينك_عرض_بريفيرينك_جلب_عرض": "mcp_server_datahub.view_preference.ViewPreference.get_view",
    "مكب_سيرفير_داتاهوب_عرض_بريفيرينك_كوستوم_عرض": "mcp_server_datahub.view_preference.CustomView",
    "مكب_سيرفير_داتاهوب_عرض_بريفيرينك_كوستوم_عرض_جلب_عرض": "mcp_server_datahub.view_preference.CustomView.get_view",
    "مكب_سيرفير_داتاهوب_عرض_بريفيرينك_نو_عرض": "mcp_server_datahub.view_preference.NoView",
    "مكب_سيرفير_داتاهوب_عرض_بريفيرينك_نو_عرض_جلب_عرض": "mcp_server_datahub.view_preference.NoView.get_view",
    "مكب_سيرفير_داتاهوب_عرض_بريفيرينك_وس_افتراضي_عرض": "mcp_server_datahub.view_preference.UseDefaultView",
    "مكب_سيرفير_داتاهوب_عرض_بريفيرينك_وس_افتراضي_عرض_جلب_عرض": "mcp_server_datahub.view_preference.UseDefaultView.get_view",
    "مكب_سيرفير_داتاهوب_عرض_هيلبيرس_فيتش_جلوبال_افتراضي_عرض": "mcp_server_datahub.view_helpers.fetch_global_default_view",
    "مكب_سيرفير_داتاهوب_عرض_هيلبيرس_فيتش_وسير_افتراضي_عرض": "mcp_server_datahub.view_helpers.fetch_user_default_view",
    "مكب_سيرفير_داتاهوب_فاستمكب_هيلبيرس_قائمة_مكب_تولس_تزامن": "mcp_server_datahub.fastmcp_helpers.list_mcp_tools_sync",
    "مكب_سيرفير_داتاهوب_فيرسيون_ريكويريمينتس_أدنى_فيرسيون": "mcp_server_datahub.version_requirements.min_version",
    "مكب_سيرفير_داتاهوب_فيرسيون_ريكويريمينتس_اقرأ_فقط": "mcp_server_datahub.version_requirements.read_only",
    "مكب_سيرفير_داتاهوب_فيرسيون_ريكويريمينتس_صفّي_تولس_حسب_فيرسيون": "mcp_server_datahub.version_requirements.filter_tools_by_version",
    "مكب_سيرفير_داتاهوب_فيرسيون_ريكويريمينتس_فيرسيون_ريكويريمينت": "mcp_server_datahub.version_requirements.VersionRequirement",
    "مكب_سيرفير_داتاهوب_فيرسيون_ريكويريمينتس_فيرسيون_صفّي_ميدليوار": "mcp_server_datahub.version_requirements.VersionFilterMiddleware",
    "مكب_سيرفير_داتاهوب_فيرسيون_ريكويريمينتس_فيرسيون_صفّي_ميدليوار_عند_قائمة_تولس": "mcp_server_datahub.version_requirements.VersionFilterMiddleware.on_list_tools",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_اسينك_باكجراوند": "mcp_server_datahub.mcp_server.async_background",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_تول_نوع": "mcp_server_datahub.mcp_server.ToolType",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_جلب_فاليد_تولس_فروم_مكب": "mcp_server_datahub.mcp_server.get_valid_tools_from_mcp",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_ريجيستير_بيانات_كواليتي_تولس": "mcp_server_datahub.mcp_server.register_data_quality_tools",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_ريجيستير_سيرتش_تولس": "mcp_server_datahub.mcp_server.register_search_tools",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_ريجيستير_كل_تولس": "mcp_server_datahub.mcp_server.register_all_tools",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_ريجيستير_موتاتيون_تولس": "mcp_server_datahub.mcp_server.register_mutation_tools",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_ريجيستير_وسير_تولس": "mcp_server_datahub.mcp_server.register_user_tools",
    "مكب_سيرفير_داتاهوب_وبينابي_كلينت_راو_فيرسيونيد_باتش": "mcp_server_datahub.openapi_client.RawVersionedBatch",
    "مكب_سيرفير_داتاهوب_وبينابي_كلينت_فيرسيونيد_اسبيكت_زوج": "mcp_server_datahub.openapi_client.VersionedAspectPair",
    "مكب_سيرفير_داتاهوب_وبينابي_كلينت_فيرسيونيد_افتح_ابي_كلينت": "mcp_server_datahub.openapi_client.VersionedOpenApiClient",
    "مكب_سيرفير_داتاهوب_وبينابي_كلينت_فيرسيونيد_افتح_ابي_كلينت_جلب_ينتيتيس": "mcp_server_datahub.openapi_client.VersionedOpenApiClient.get_entities",
    "مكب_سيرفير_داتاهوب_وبينابي_كلينت_فيرسيونيد_باتش_جلب_ونافيلابل": "mcp_server_datahub.openapi_client.VersionedBatchGetUnavailable",
}

MCP_SERVER_DATAHUB_CONSTS = {
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_MAX_اسبيكت_VALUE_CHARS": "mcp_server_datahub.tools.aspect_history.MAX_ASPECT_VALUE_CHARS",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_MAX_اسبيكت_هيستوري_FROM_فيرسيون": "mcp_server_datahub.tools.aspect_history.MAX_ASPECT_HISTORY_FROM_VERSION",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_MAX_اسبيكت_هيستوري_LIMIT": "mcp_server_datahub.tools.aspect_history.MAX_ASPECT_HISTORY_LIMIT",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_MAX_اسبيكت_هيستوري_PAIRS": "mcp_server_datahub.tools.aspect_history.MAX_ASPECT_HISTORY_PAIRS",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_MAX_اسبيكت_هيستوري_URNS": "mcp_server_datahub.tools.aspect_history.MAX_ASPECT_HISTORY_URNS",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_MAX_اسبيكت_هيستوري_URN_CHARS": "mcp_server_datahub.tools.aspect_history.MAX_ASPECT_HISTORY_URN_CHARS",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_MAX_اسبيكت_هيستوري_اسبيكتس": "mcp_server_datahub.tools.aspect_history.MAX_ASPECT_HISTORY_ASPECTS",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_MAX_اسبيكت_هيستوري_فيرسيون_بروبيس": "mcp_server_datahub.tools.aspect_history.MAX_ASPECT_HISTORY_VERSION_PROBES",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_MAX_اسبيكت_هيستوري_فيرسيون_ميسيس": "mcp_server_datahub.tools.aspect_history.MAX_ASPECT_HISTORY_VERSION_MISSES",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_MAX_بروفينانك_نص_CHARS": "mcp_server_datahub.tools.aspect_history.MAX_PROVENANCE_STRING_CHARS",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_MAX_ريسولتس_CHARS": "mcp_server_datahub.tools.aspect_history.MAX_RESULTS_CHARS",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_انتشور_اسبيكت_ابسينت": "mcp_server_datahub.tools.aspect_history.ANCHOR_ASPECT_ABSENT",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_انتشور_سيستيم_ميتاداتا": "mcp_server_datahub.tools.aspect_history.ANCHOR_SYSTEM_METADATA",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_انتشور_فالباك": "mcp_server_datahub.tools.aspect_history.ANCHOR_FALLBACK",
    "مكب_سيرفير_داتاهوب_تولس_اسبيكت_هيستوري_انتشور_كالير": "mcp_server_datahub.tools.aspect_history.ANCHOR_CALLER",
    "مكب_سيرفير_داتاهوب_تولس_اسيرتيونس_MAX_PAGE_SIZE": "mcp_server_datahub.tools.assertions.MAX_PAGE_SIZE",
    "مكب_سيرفير_داتاهوب_تولس_اسيرتيونس_MAX_RUN_يفينتس": "mcp_server_datahub.tools.assertions.MAX_RUN_EVENTS",
    "مكب_سيرفير_داتاهوب_تولس_اسيرتيونس_MIN_RUN_يفينتس": "mcp_server_datahub.tools.assertions.MIN_RUN_EVENTS",
    "مكب_سيرفير_داتاهوب_تولس_اسيرتيونس_افتراضي_PAGE_SIZE": "mcp_server_datahub.tools.assertions.DEFAULT_PAGE_SIZE",
    "مكب_سيرفير_داتاهوب_تولس_اسيرتيونس_سيرتش_اسيرتيونس_QUERY": "mcp_server_datahub.tools.assertions.SEARCH_ASSERTIONS_QUERY",
    "مكب_سيرفير_داتاهوب_تولس_دوكومينتس_MAX_هيبريد_FETCH_ريسولتس": "mcp_server_datahub.tools.documents.MAX_HYBRID_FETCH_RESULTS",
    "مكب_سيرفير_داتاهوب_تولس_ساف_دوكومينت_ROOT_بارينت_DOC_ID": "mcp_server_datahub.tools.save_document.ROOT_PARENT_DOC_ID",
    "مكب_سيرفير_داتاهوب_تولس_ساف_دوكومينت_TYPE_تشيكينج": "mcp_server_datahub.tools.save_document.TYPE_CHECKING",
    "مكب_سيرفير_داتاهوب_تولس_لينيج_صفّي_DOCS": "mcp_server_datahub.tools.lineage.FILTER_DOCS",
    "مكب_سيرفير_داتاهوب_تولس_ونيرس_ونيرشيب_TYPE_URN_بريفيكس": "mcp_server_datahub.tools.owners.OWNERSHIP_TYPE_URN_PREFIX",
    "مكب_سيرفير_داتاهوب_تولس_ونيرس_ونيرشيب_نوع_DATA_ستيوارد": "mcp_server_datahub.tools.owners.OwnershipType.DATA_STEWARD",
    "مكب_سيرفير_داتاهوب_تولس_ونيرس_ونيرشيب_نوع_بوسينيس_OWNER": "mcp_server_datahub.tools.owners.OwnershipType.BUSINESS_OWNER",
    "مكب_سيرفير_داتاهوب_تولس_ونيرس_ونيرشيب_نوع_تيتشنيكال_OWNER": "mcp_server_datahub.tools.owners.OwnershipType.TECHNICAL_OWNER",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_FIELD_ديسكريبتيون_طول_HARD_LIMIT": "mcp_server_datahub.graphql_helpers.FIELD_DESCRIPTION_LENGTH_HARD_LIMIT",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_FIELD_ستروكتوريد_بروبيرتي_CHAR_LIMIT": "mcp_server_datahub.graphql_helpers.FIELD_STRUCTURED_PROPERTY_CHAR_LIMIT",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_FIELD_ستروكتوريد_بروبيرتي_MAX_قيم": "mcp_server_datahub.graphql_helpers.FIELD_STRUCTURED_PROPERTY_MAX_VALUES",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_QUERY_طول_HARD_LIMIT": "mcp_server_datahub.graphql_helpers.QUERY_LENGTH_HARD_LIMIT",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_TOOL_ريسبونس_TOKEN_LIMIT": "mcp_server_datahub.graphql_helpers.TOOL_RESPONSE_TOKEN_LIMIT",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_دوكومينت_كونتينت_CHAR_LIMIT": "mcp_server_datahub.graphql_helpers.DOCUMENT_CONTENT_CHAR_LIMIT",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_ديسكريبتيون_طول_HARD_LIMIT": "mcp_server_datahub.graphql_helpers.DESCRIPTION_LENGTH_HARD_LIMIT",
    "مكب_سيرفير_داتاهوب_جرافقل_هيلبيرس_ينتيتي_ستشيما_TOKEN_بودجيت": "mcp_server_datahub.graphql_helpers.ENTITY_SCHEMA_TOKEN_BUDGET",
    "مكب_سيرفير_داتاهوب_دوكومينت_تولس_ميدليوار_داتاهوب_MCP_دوكومينت_TOOLS_ديسابليد_ENV_VAR": "mcp_server_datahub.document_tools_middleware.DATAHUB_MCP_DOCUMENT_TOOLS_DISABLED_ENV_VAR",
    "مكب_سيرفير_داتاهوب_دوكومينت_تولس_ميدليوار_دوكومينت_CHECK_CACHE_TTL_ثوانٍ": "mcp_server_datahub.document_tools_middleware.DOCUMENT_CHECK_CACHE_TTL_SECONDS",
    "مكب_سيرفير_داتاهوب_سوب_ينتيتي_ورلس_بارينت_URN_CACHE_MAX_SIZE": "mcp_server_datahub.sub_entity_urls.PARENT_URN_CACHE_MAX_SIZE",
    "مكب_سيرفير_داتاهوب_سوب_ينتيتي_ورلس_بارينت_URN_CACHE_TTL_SEC": "mcp_server_datahub.sub_entity_urls.PARENT_URN_CACHE_TTL_SEC",
    "مكب_سيرفير_داتاهوب_سيرتش_صفّي_بارسير_صفّي_DOCS": "mcp_server_datahub.search_filter_parser.FILTER_DOCS",
    "مكب_سيرفير_داتاهوب_عرض_هيلبيرس_VIEW_CACHE_TTL_ثوانٍ": "mcp_server_datahub.view_helpers.VIEW_CACHE_TTL_SECONDS",
    "مكب_سيرفير_داتاهوب_عرض_هيلبيرس_ديسابل_افتراضي_VIEW": "mcp_server_datahub.view_helpers.DISABLE_DEFAULT_VIEW",
    "مكب_سيرفير_داتاهوب_فيرسيون_ريكويريمينتس_فيرسيون_CHECK_CACHE_TTL_ثوانٍ": "mcp_server_datahub.version_requirements.VERSION_CHECK_CACHE_TTL_SECONDS",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_QUERY_طول_HARD_LIMIT": "mcp_server_datahub.mcp_server.QUERY_LENGTH_HARD_LIMIT",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_TOOL_ريسبونس_TOKEN_LIMIT": "mcp_server_datahub.mcp_server.TOOL_RESPONSE_TOKEN_LIMIT",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_VIEW_CACHE_TTL_ثوانٍ": "mcp_server_datahub.mcp_server.VIEW_CACHE_TTL_SECONDS",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_دوكومينت_كونتينت_CHAR_LIMIT": "mcp_server_datahub.mcp_server.DOCUMENT_CONTENT_CHAR_LIMIT",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_ديسابل_افتراضي_VIEW": "mcp_server_datahub.mcp_server.DISABLE_DEFAULT_VIEW",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_ديسكريبتيون_طول_HARD_LIMIT": "mcp_server_datahub.mcp_server.DESCRIPTION_LENGTH_HARD_LIMIT",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_صفّي_DOCS": "mcp_server_datahub.mcp_server.FILTER_DOCS",
    "مكب_سيرفير_داتاهوب_مكب_سيرفير_ينتيتي_ستشيما_TOKEN_بودجيت": "mcp_server_datahub.mcp_server.ENTITY_SCHEMA_TOKEN_BUDGET",
}

IMPORT_MODULES = ['mcp_server_datahub', 'mcp_server_datahub.arg_validation', 'mcp_server_datahub.document_tools_middleware', 'mcp_server_datahub.fastmcp_helpers', 'mcp_server_datahub.graphql_helpers', 'mcp_server_datahub.mcp_server', 'mcp_server_datahub.openapi_client', 'mcp_server_datahub.search_filter_parser', 'mcp_server_datahub.search_flags', 'mcp_server_datahub.sub_entity_urls', 'mcp_server_datahub.tool_context', 'mcp_server_datahub.tools.aspect_history', 'mcp_server_datahub.tools.assertions', 'mcp_server_datahub.tools.dataset_queries', 'mcp_server_datahub.tools.descriptions', 'mcp_server_datahub.tools.documents', 'mcp_server_datahub.tools.domains', 'mcp_server_datahub.tools.entities', 'mcp_server_datahub.tools.get_me', 'mcp_server_datahub.tools.lineage', 'mcp_server_datahub.tools.owners', 'mcp_server_datahub.tools.save_document', 'mcp_server_datahub.tools.search', 'mcp_server_datahub.tools.structured_properties', 'mcp_server_datahub.tools.tags', 'mcp_server_datahub.tools.terms', 'mcp_server_datahub.version_requirements', 'mcp_server_datahub.view_helpers', 'mcp_server_datahub.view_preference']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_server_datahub)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_SERVER_DATAHUB_HELP = [
    "# mcp_server_datahub - مكتبة mcp_server_datahub للغة APL",
]

_MCP_SERVER_DATAHUB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_server_datahub_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_SERVER_DATAHUB_CONSTS:
        return MCP_SERVER_DATAHUB_CONSTS[word]
    if word in MCP_SERVER_DATAHUB_FUNCS:
        return MCP_SERVER_DATAHUB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_SERVER_DATAHUB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_SERVER_DATAHUB_TOKEN.sub(_mcp_server_datahub_replace, text)
