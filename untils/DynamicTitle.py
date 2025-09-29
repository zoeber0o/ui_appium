import allure


def dynametitle(CaseDate):
    allure.dynamic.parameter("case_info",'')

    # title（测试用例标题）
    if CaseDate.get("_case_name", None) is not None:
        allure.dynamic.title(CaseDate["_case_name"])

    # description（普通文本描述）
    if CaseDate.get("description", None) is not None:
        allure.dynamic.description(CaseDate["description"])

    # description_html（HTML 格式描述）
    if CaseDate.get("description_html", None) is not None:
        allure.dynamic.description_html(CaseDate["description_html"])

    # severity（严重级别，建议使用 allure.severity_level 中的枚举）
    if CaseDate.get("severity", None) is not None:
        sev = CaseDate["severity"]
        # 如果你用字符串如 "critical" 可映射到枚举：
        try:
            sev_enum = getattr(allure.severity_level, sev.upper())
        except Exception:
            sev_enum = sev
        allure.dynamic.severity(sev_enum)

    # epic / feature / story（层级标签）
    if CaseDate.get("epic", None) is not None:
        allure.dynamic.epic(CaseDate["epic"])

    if CaseDate.get("feature", None) is not None:
        allure.dynamic.feature(CaseDate["feature"])

    if CaseDate.get("storyName", None) is not None:
        allure.dynamic.story(CaseDate["storyName"])

    # suite / sub_suite（用例套件/子套件）
    if CaseDate.get("suite", None) is not None:
        allure.dynamic.suite(CaseDate["suite"])

    if CaseDate.get("sub_suite", None) is not None:
        allure.dynamic.sub_suite(CaseDate["sub_suite"])

    # label（任意 label：owner、severity、custom 等）
    # 用法：allure.dynamic.label("owner","someone")
    if CaseDate.get("owner", None) is not None:
        allure.dynamic.label("owner", CaseDate["owner"])

    # tags（示例：把 tags 存为列表）
    if CaseDate.get("tags", None) is not None:
        for t in CaseDate["tags"]:
            # 有些版本直接支持 tag()，保险起见用 label("tag", t)
            try:
                allure.dynamic.tag(t)
            except Exception:
                allure.dynamic.label("tag", t)

    # issue / tms / link（关联外部系统或链接）
    if CaseDate.get("issue", None) is not None:
        allure.dynamic.issue(CaseDate["issue"])

    if CaseDate.get("tms", None) is not None:
        allure.dynamic.tms(CaseDate["tms"])

    if CaseDate.get("link", None) is not None:
        # 支持传字符串或 dict（带 name/type）
        link = CaseDate["link"]
        if isinstance(link, dict):
            allure.dynamic.link(link.get("url") or link.get("value"), name=link.get("name"), type=link.get("type"))
        else:
            allure.dynamic.link(link)

    # parameter（在报告中添加参数）
    # 例如 CaseDate["parameters"] = {"env": "staging", "browser": "chrome"}
    if CaseDate.get("parameters", None) is not None:
        for k, v in (CaseDate["parameters"].items()):
            allure.dynamic.parameter(k, str(v))

    # 其它（host/thread 等，按需使用）
    if CaseDate.get("host", None) is not None:
        allure.dynamic.host(CaseDate["host"])

    if CaseDate.get("thread", None) is not None:
        allure.dynamic.thread(CaseDate["thread"])
