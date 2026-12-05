---
topic: VideoCraft 中国大陆视频生成与中文配音供应商
type: technical
decision: 筛选官方接口可接入的优先试跑组合，不做采购承诺
preset: quick
created: 2026-12-06T00:36
---

- (decision) 用户批准：中国大陆优先；由助手查询公开官方资料；比较视频约3家、配音约2家；不注册、不充值、不发送素材。
- (decision) 精简执行计划：视频与配音两个独立方向，普通子助手2个并行，各一轮、每方向最多8个实际阅读来源；normal验证；不使用workflow编排。效果留待试跑，不按宣传打分。
- (decision) 筛选硬条件：可用于程序对接的官方接口、文档对应的输入输出规格及账号地区条件可核实；授权与价格不明标为待确认。仅给有条件试跑推荐，不输出未实测的效果排名。
- (source) 视频R1摘要已落盘 digests/video-r1-1.md；来源含火山方舟创建任务/价格页、百炼2.6图生视频/价格页、klingai.com价表；不采纳未核域名kling.ai作为正式接口依据。
- (source) 配音R1摘要已落盘 digests/speech-r1-1.md；来源含百炼CosyVoice HTTP/音色/非实时/价格页及火山3.0价格/接口页；价格抓取不全不使用搜索报价补齐。
- (claim) ref=[1] status=unverified class=compatibility pub=unknown — 方舟创建任务文档列图文生成、720p竖屏和MP4，2.5图生视频保持输入比例，并列2.0/2.5开通资金条件；publisher=火山引擎 accessed=2026-12-06 source=digests/video-r1-1.md；仅官方单源。
- (claim) ref=[3] status=unverified class=compatibility pub=unknown — 百炼2.6图生视频文档列720P、2至15秒、MP4/H.264及下载链接24小时，提示存在2.7新版；publisher=阿里云 accessed=2026-12-06 source=digests/video-r1-1.md；仅官方单源。
- (claim) ref=[5] status=unverified class=pricing pub=unknown — 可灵同域价表720p无输入视频分支列4.0为人民币1元每秒、Flash为0.6元每秒；实际账号价格与资格未知；publisher=可灵AI accessed=2026-12-06 source=digests/video-r1-1.md。
- (claim) ref=[6] status=unverified class=compatibility pub=unknown — CosyVoice HTTP接口支持流式字级时间戳，模型音色需匹配；publisher=阿里云 accessed=2026-12-06 source=digests/speech-r1-1.md。
- (claim) ref=[7] status=unverified class=compatibility pub=unknown — 百炼音色表列v3-flash内置中文音色支持时间戳，v3.5不支持系统音色；publisher=阿里云 accessed=2026-12-06 source=digests/speech-r1-1.md。
- (claim) ref=[8] status=unverified class=compatibility pub=unknown — 百炼非实时指南给出北京地域v3-flash普通中文内置音色示例；publisher=阿里云 accessed=2026-12-06 source=digests/speech-r1-1.md。
- (claim) ref=[9] status=unverified class=pricing pub=2026-11-23 — 火山3.0配音价格页列一年20万计费字符包29.4元；页面最近更新不是发布日期，按最近更新作复核基准；publisher=火山引擎 accessed=2026-12-06 source=digests/speech-r1-1.md。
- (event) 已向研究报告逐项追加视频、配音、价格与许可缺口；两个fresh-context核验员分别复核承重事实，尚无账号或效果实测。
- (claim) ref=[1] status=unverified class=compatibility pub=unknown — 收紧原声明：官方output_format字段仅明确支持2.5系列；2.0 MP4仅有fal集成示例。资金条件仍官方单源。来源digests/video-verification-r1.md，火山引擎，访问2026-12-06。
- (claim) ref=[9] status=unverified class=pricing pub=unknown — 更正日期口径：29.4元一年20万字资源包为官方单源，2026-11-23仅原摘要记录的更新日，复核未重见，不当发布日期；来源digests/speech-verification-r1.md，火山引擎，访问2026-12-06。
- (claim) ref=[11] status=verified class=compatibility pub=unknown — 仅文档层：Seedance2.0图生视频720p及9:16参数在火山官方与不同发布者fal.ai具体集成schema一致；非实际运行、非2.5佐证、非价格或账号许可验证。来源digests/video-verification-r1.md，fal.ai与火山引擎，访问2026-12-06。
- (claim) ref=[12] status=unverified class=compatibility pub=unknown — 独立n8n项目支持v3-flash加longanyang普通配音集成路径及WebSocket时间戳开关；没有独立字级原始响应，不核验HTTP/SSE路径。来源digests/speech-verification-r1.md，RongleCat，访问2026-12-06。
- (claim) ref=[13] status=unverified class=pricing pub=unknown — 百炼CosyVoice-v3-flash北京基础目录价1元每万字符，不含活动优惠，字符换算和实际账单未知。https://help.aliyun.com/zh/model-studio/cosyvoice-v3-flash；阿里云；来源digests/speech-verification-r1.md，访问2026-12-06。
- (claim) ref=[14] status=unverified class=pricing pub=unknown — wan2.6-i2v北京720P目录价0.6元每秒、1080P为1元每秒，非成交价。https://help.aliyun.com/zh/model-studio/wan2-6-i2v；阿里云；来源digests/pricing-supplement-r1.md，访问2026-12-06。
- (claim) ref=[15] status=unverified class=pricing pub=unknown — wan2.6-i2v-flash北京720P有声0.3元每秒、无声0.15元每秒；15至30秒无声调用理论2.25至4.50元，非成片总成本。https://help.aliyun.com/zh/model-studio/wan2-6-i2v-flash；阿里云；来源digests/pricing-supplement-r1.md，访问2026-12-06。
- (claim) ref=[16] status=unverified class=legal pub=unknown — 百炼服务协议4.6未经书面许可不得转售服务及模型；本项目模式适用性待书面确认。生效2026-09-02不是发布日期。来源digests/terms-supplement-r1.md及sources/aliyun-terms-extract.txt:379-383；阿里云百炼；访问2026-12-06。
- (claim) ref=[17] status=unverified class=legal pub=2026-08-05 — 方舟专用条款3.1商业获益须事先书面许可、仅大陆且不可再许可；3.7.7非绝对零留存；3.7.14区分API与体验。具体模型合同和本项目许可未获得。来源digests/terms-supplement-r1.md；火山引擎；访问2026-12-06。
- (claim) ref=[18] status=unverified class=legal pub=2026-07-17 — 百炼体验第5条只允许模型效果体验、禁止商用及第三方提供；不等于正式付费API输出一律不可商用。来源digests/terms-supplement-r1.md；阿里云百炼；访问2026-12-06。
- (event) fresh-context核验修正了Seedance输出参数范围；新增小模型页补全百炼视频与配音目录价；新增官方条款将商业许可与体验限制升级为显式前置门槛。报告已同步，未更改用户计费或进行交易。
- (event) 完成公开资料研究：18项来源引用机械与fresh-context语义检查通过；结构及中文表达两轮审查已采纳；6项成本算术及本地链接检查通过；15组最终声明为1组精确参数文档交叉verified、14组unverified；复核图计算15组及2项条款日期预警；报告status=complete，PRD仍草稿。auto按技能转入运行不渲染HTML。未开户、签约、上传、充值或生成API调用。BMAD状态工具确认未设active initiative，未创建或修改票据配置。
- (decision) 用户新增确认：当前为无企业资质的个人开发阶段；个人实名认证后可开通并调用目标API优先于价格和效果；开发内部测试资格与以后收费上线许可分别核实。补查仅围绕现有3家视频和2家配音，不重复整体研究，不注册或交易。
- (assumption) 自动续轮按已授权公开研究及用户最新个人开发约束，直接开展最小deepen切片；两个独立方向各最多2次搜索与4次官方正文读取，无新交易授权。
- (source) 个人准入deepen摘要：digests/personal-video-access.md、digests/personal-speech-access.md、digests/personal-access-verification.md；4次搜索和12次官方正文请求，部分截断。新增来源19至22，未以搜索片段或同厂多页替代模型级许可。
- (claim) ref=[19] status=unverified class=compatibility pub=unknown — 百炼FAQ说明实名认证等条件满足后登录自动开通、余额不小于0元、开通后暂不支持关闭，万相会员不含API；不确认目标模型个人资格。publisher=阿里云 accessed=2026-12-06 source=digests/personal-speech-access.md及digests/personal-access-verification.md https://help.aliyun.com/zh/model-studio/faq-about-alibaba-cloud-model-studio
- (claim) ref=[20] status=unverified class=compatibility pub=unknown — 可灵官方入门列开发者入口、手机号或快手登录、API Key、北京调用域名，资源包能力有差异且定制或大额现金额度需咨询；更正原报告官方路径未知，但个人和目标版本权限仍未知。publisher=可灵AI accessed=2026-12-06 source=digests/personal-video-access.md及digests/personal-access-verification.md https://klingai.com/document-api/guides/get-started/quick-start.md
- (claim) ref=[21] status=unverified class=compatibility pub=unknown — 豆包语音控制台FAQ明确接入API之前须开通对应模型能力；更新2026-08-25不冒充发布日期；不证明TTS3.0个人资格或企业限定。publisher=火山引擎 accessed=2026-12-06 source=digests/personal-speech-access.md及digests/personal-access-verification.md https://docs.volcengine.com/docs/doubao-voice/console-usage-faq?lang=zh
- (claim) ref=[22] status=unverified class=compatibility pub=unknown — 阿里云官方明确面向个人开发者提供个人实名认证，认证不等于绑定支付；只能支持通用账号认证，不证明目标模型权限。publisher=阿里云 accessed=2026-12-06 source=digests/personal-access-verification.md https://help.aliyun.com/zh/account/verify-your-identity-individual-account
- (event) 个人开发准入deepen完成：新增19至22官方单源，最终19组声明（1 verified、18 unverified）；仅旧Seedance2.0部分参数获跨发布者验证，未确认任何目标模型个人调用资格、也未证明企业限定。两项结构与三项prose意见已采纳，独立新来源语义核对零问题。22来源无悬空／孤立／重复，19组日期复算仍2条款年龄提醒，28本地链接及6算术通过；更新后新增原始快照链接另核。相关增量diff检查通过；全暂存检查仅原始条款提取快照空白格式提示退出2，已查明并保留快照及索引。未注册、登录、充值、签约、上传或调用API。
