# 中文配音 API 供应商摘要（受限公开资料核查）

- 决策日期 / accessed：2026-12-06；场景仅采用委托简报：大陆优先运营的 AI 短视频 SaaS、普通中文配音及同步字幕；不需要克隆、数字人、整条视频生成。
- 未读项目文件；未注册、充值、登录、提交文本或音频。仅写本文件。网络工具共 15 次（3 次搜索、12 次 fetch，含重试及一次 404）；成功读取 7 个不同官方页面。搜索结果不是已读页面，搜索价格不作已核实报价。
- **研究限制**：价格总页和火山部分接口页被抓取器截断；重复 fetch 未取得所需后半部分。预算已耗尽，不以搜索摘要或常识补全。无独立第三方核验、无账号实测；下文关键价格及兼容性均为 medium / unverified，不代表实际效果、稳定性、延迟或开户保证。
- class 取值：`official-doc`=已读官方文档；`official-price`=已读官方价格；`search-only`=仅检索发现、未读正文；`evidence-gap`=本轮未取得充分证据；`recommendation`=依据所列文档的研究建议。confidence 中 `medium / unverified` 表示官方单源声明存在、但未独立验证或实测。

## 结论（条件推荐，非采购批准）

**首选开账号后试跑阿里云百炼 `cosyvoice-v3-flash` + 内置中文音色 `longanyang` 或 `longanhuan_v3` + SSE 字级时间戳。** 已读文档能连贯支持“不克隆即可合成普通中文并取同步时间戳”这一路径。不要只因为版本更新就改成 v3.5：v3.5-plus / flash 明确不支持系统音色，需要另建复刻或设计音色。此选择并非音质或性价比胜出结论，因为本轮未完整核实百炼现行价格与商用 SaaS 条款。

**火山豆包列第二试跑候选：优先核对新出现的 3.0 专属 API、音色、字幕及新控制台资格，不能把旧版开通流程、2.0 音色和 3.0 API 混用。** 本轮对 3.0 字幕接口的正文读取不完整，不能视作完成技术验收。双方上线前均须补足正式价格、认证资格、内置音色商用及向终端客户提供付费 SaaS 的许可边界。

以上推荐：source URL=https://help.aliyun.com/zh/model-studio/cosyvoice-tts-http-api 、https://help.aliyun.com/zh/model-studio/cosyvoice-voice-list.md ；publisher=阿里云；pub_date=未知；accessed=2026-12-06；confidence=medium / unverified；class=recommendation。

## 阿里云百炼 CosyVoice：7 条关键发现

### A1 — API 版本及普通配音模型选择
- claim：当前 HTTP 接口为 `POST https://{WorkspaceId}.cn-beijing.maas.aliyuncs.com/api/v1/services/audio/tts/SpeechSynthesizer`；请求使用 `model`、`input.text`、`input.voice`。非实时指南直接给出北京地域 `cosyvoice-v3-flash` + `longanyang` 的示例。该指南列有 v3.5-plus、v3.5-flash、v3-plus、v3-flash、v2，但 API 和音色表明确 v3.5 两款不支持系统音色，必须先复刻或设计；本需求不默认引入这一步。
- source URL：https://help.aliyun.com/zh/model-studio/cosyvoice-tts-http-api 、https://help.aliyun.com/zh/model-studio/non-realtime-tts-user-guide.md 、https://help.aliyun.com/zh/model-studio/cosyvoice-voice-list.md
- publisher：阿里云；pub_date：未知；accessed：2026-12-06；confidence：medium / unverified（同一厂商多页，不是独立验证）；class：official-doc。

### A2 — 内置中文音色与模型绑定
- claim：`cosyvoice-v3-flash` 表下 `longanyang`（龙安洋）支持普通话、英文和时间戳；`longanhuan_v3`（龙安欢 V3）支持普通话及多种中文方言、英文和时间戳，地域列为北京。音色必须与 model 匹配；不能假定同名音色跨模型通用。这里的“支持”是文档兼容性声明，未试听、未验证实际发音效果。
- source URL：https://help.aliyun.com/zh/model-studio/cosyvoice-voice-list.md
- publisher：阿里云；pub_date：未知；accessed：2026-12-06；confidence：medium / unverified；class：official-doc。

### A3 — 音频格式及长度边界
- claim：HTTP API 可选 `mp3`、`pcm`、`wav`、`opus`，默认 mp3；采样率可选 8000、12000、16000、22050、24000、44100、48000 Hz，Opus 不含 22050/44100。非实时指南允许一次提交完整文本，选择合成后返回完整音频或 SSE 分段返回。**本轮已读可见内容没有取得可靠的单请求最大字符数或最大音频时长，不填数字。** 这些是音频合成接口，不要求一次生成整条视频。
- source URL：https://help.aliyun.com/zh/model-studio/cosyvoice-tts-http-api 、https://help.aliyun.com/zh/model-studio/non-realtime-tts-user-guide.md
- publisher：阿里云；pub_date：未知；accessed：2026-12-06；confidence：medium / unverified；class：official-doc（长度上限为 evidence-gap）。

### A4 — 原生字级时间戳，不是 MP3 字幕
- claim：`word_timestamp_enabled=true` 仅适用于流式输出，默认 false；从 `output.sentence.words` 读取每个字的起止时间。复刻音色支持；系统音色须核对音色表，A2 两款已列支持。SSE 通过 `X-DashScope-SSE: enable` 打开。由这些字段可构造字幕，但文档并未在已读部分承诺直接返回 SRT/ASS 文件；MP3 本身不是字幕。
- source URL：https://help.aliyun.com/zh/model-studio/cosyvoice-tts-http-api 、https://help.aliyun.com/zh/model-studio/cosyvoice-voice-list.md
- publisher：阿里云；pub_date：未知；accessed：2026-12-06；confidence：medium / unverified；class：official-doc。

### A5 — 当前价格：未完成核实，禁止当作已报价
- claim：已访问百炼官方模型价格页及 Markdown 版，但返回被截断在文本模型章节，未读到 CosyVoice 价格和其字符折算规则。搜索发现包含 v3-flash 等价格的镜像条目，但本轮未阅读该镜像且不将其视为正式报价。因此**不提供百炼当前精确单价、汉字折算、免费额度或资源包结论**；也不以智能语音交互、Flink AI 服务或海外美元价替代百炼北京直连价。
- source URL：https://help.aliyun.com/zh/model-studio/model-pricing 、https://help.aliyun.com/zh/model-studio/model-pricing.md
- publisher：阿里云；pub_date：未知；accessed：2026-12-06；confidence：unverified（所需章节不可见）；class：evidence-gap。

### A6 — 开通与认证
- claim：接口明确需要对应地域 API Key、业务空间 ID，以 `Authorization: Bearer <API Key>` 鉴权；指南让用户在百炼控制台获取 Key。已读页面不足以确认新大陆个人/企业账号的实名认证类型、付费开通、预存款、审核名单或每款模型是否立即可用；不能据此承诺“国内账号一定能开”。
- source URL：https://help.aliyun.com/zh/model-studio/cosyvoice-tts-http-api 、https://help.aliyun.com/zh/model-studio/non-realtime-tts-user-guide.md
- publisher：阿里云；pub_date：未知；accessed：2026-12-06；confidence：medium（鉴权）/ unverified（开户资格）；class：official-doc / evidence-gap。

### A7 — 商用与 SaaS 转供边界未证实
- claim：已读技术与音色文档没有提供足以认定“所有系统音色及输出均可任意商用、向多个 SaaS 租户提供服务或转售 API”的授权条款。本轮未取得适用服务协议、音色专项授权、转售/转授权和终端用户内容责任条文；**公开 API 和计费页不等于商用转供许可**。需上线前取得适用协议或官方书面确认；不得共享 Key 给 SaaS 终端客户。
- source URL：https://help.aliyun.com/zh/model-studio/cosyvoice-tts-http-api 、https://help.aliyun.com/zh/model-studio/cosyvoice-voice-list.md
- publisher：阿里云；pub_date：未知；accessed：2026-12-06；confidence：unverified；class：evidence-gap（不共享 Key 为保守实施建议，不声称已找到明确合同条款）。

## 火山引擎豆包语音：7 条关键发现

### V1 — 3.0 已进入官方价格目录，不能只研究旧 2.0
- claim：已读价格页正文包含“豆包语音合成模型3.0（Doubao-Seed-TTS-3.0）”的预付费资源包。官方双向流式页面 URL 为 `seed-tts-3-0-websocket`，但 fetch 被导航内容截断；本轮不能声称已完整读取其请求/响应规范。
- source URL：https://docs.volcengine.com/docs/doubao-voice/billing-instructions?lang=zh#推理价格 、https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-websocket?lang=zh
- publisher：火山引擎；pub_date：未知（价格页标记最近更新时间 2026-11-23 17:14:26，不等同发布日期）；accessed：2026-12-06；confidence：medium / unverified；class：official-price / evidence-gap。

### V2 — 唯一本轮读到的精确 TTS 报价是 3.0 预付费资源包
- claim：官方价格正文列 3.0 一年有效资源包：20 万计费字符 29.4 元，折算 1.47 元/万字符；5000 万字符 7200 元（1.44 元/万字符）；5 亿字符 69000 元（1.38 元/万字符）；50 亿字符 660000 元（1.32 元/万字符）。这是**预付费包**，不是按量后付费承诺，也不意味着未注册账号现在就享有该资格。初试不因折算单价低就建议购买大包。
- source URL：https://docs.volcengine.com/docs/doubao-voice/billing-instructions?lang=zh#推理价格
- publisher：火山引擎；pub_date：未知（最近更新 2026-11-23）；accessed：2026-12-06；confidence：medium / unverified（单一官方价格源，未核账）；class：official-price。

### V3 — 按量现价及汉字折算：仅搜索线索，不纳入报价
- claim：搜索摘要显示该价格页有 3.0 后付费及“3.0 汉字算 2 字符、2.0 汉字算 1 字符”等说明，但两次正文抓取均未读到相关段落。**本摘要不引用搜索摘要中的后付费精确价格，也不把字符折算当作已核实计费规则**；后续须在同一官方价格页核实，否则不能将“万字符”直接当作“万汉字”。2.0 当前价格未核实。
- source URL：https://docs.volcengine.com/docs/doubao-voice/billing-instructions?lang=zh
- publisher：火山引擎；pub_date：未知；accessed：2026-12-06；confidence：unverified；class：search-only / evidence-gap。

### V4 — 3.0 字幕与版本绑定只有检索线索，必须验证
- claim：官方页面的搜索结果列出 `doubao-seed-tts-3.0`、`X-Api-Key`、路径 `wss://voice.cn-beijing.volces.com/api/v3/text-to-speech/{voice_id}/streaming-input`，并称只支持 3.0 音色、不支持 2.0/1.0；`enable_subtitle=true` 后以 `alignment` 事件返回字词起止时间（秒）。**上述为官方搜索摘要线索，正文读取未完整成功，未独立验证，不能当已验收接口约定或保证所有中文音色支持。** 不能把 API 路径中的 v3 自动等同于任意“语音合成大模型 2.0”的模型版本。
- source URL：https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-websocket?lang=zh
- publisher：火山引擎；pub_date：未知；accessed：2026-12-06；confidence：unverified；class：search-only。

### V5 — 音色、音频格式和长度：未取得可执行规格
- claim：本轮未成功取得 3.0 完整音色表、普通中文可选 voice_id、编码/采样率、请求文本长度和最大音频时长限制，也未核实 2.0 与现行控制台的对应关系。不能从旧协议、BytePlus 海外产品、新闻中的“千种音色”或其他版本例程移植参数；未作效果、稳定性、延迟判断。
- source URL：https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-websocket?lang=zh
- publisher：火山引擎；pub_date：未知；accessed：2026-12-06；confidence：unverified；class：evidence-gap。

### V6 — 开通条件只能追溯旧控制台，不外推到 3.0
- claim：旧控制台快速入门检索结果说明注册、登录、实名认证、创建应用、试用与正式开通的流程，正式商用需开通正式版本。该页成功 fetch，但部分正文被截断；页尾最近更新为 2025-12-09。该证据**不足以确认 2026-12-06 新账号的 3.0 资格、个人/企业认证是否均可、试用额度、余额门槛或新 API Key 开通流程**。不要套用旧 APPID/Access Token 到新的 3.0 接口。
- source URL：https://docs.volcengine.com/docs/doubao-voice/quick-start-old-console?lang=zh
- publisher：火山引擎；pub_date：未知（最近更新 2025-12-09 15:46:09）；accessed：2026-12-06；confidence：unverified（当前开通适用性）；class：search-only / evidence-gap。

### V7 — 商用及付费 SaaS 许可尚未取得
- claim：本轮未取得适用于当前 3.0 官方音色和输出的商业使用、终端客户 SaaS 集成、转售/转授权、内容审核和标识义务完整条款。旧控制台出现“商用正式接入”措辞不能独自证明允许原始 API 转售或向任意客户转授权。试跑候选成立不等于已满足生产商用条件，需官方条款/书面确认。
- source URL：https://docs.volcengine.com/docs/doubao-voice/quick-start-old-console?lang=zh 、https://docs.volcengine.com/docs/doubao-voice/billing-instructions?lang=zh
- publisher：火山引擎；pub_date：未知；accessed：2026-12-06；confidence：unverified；class：evidence-gap。

## 轻量字幕同步方向（不指定技术栈）

1. 按句或短语准备普通中文文本及片段序号，使用与模型匹配、明确支持时间戳的内置音色合成。阿里已读文档支持 SSE 音频块 + 字级时间戳；先用 A2 已列音色，不默认创建克隆音色。火山仅在 V4 字幕字段获得正文核实及账号试跑成功后采用同类路径。
2. 同一合成请求同时保存音频和时间戳，按服务端返回的起止时间聚合为短句字幕，再序列化为字幕文件或编辑器字幕数据。音频 MP3/WAV 与字幕是两份不同数据，不能用文件扩展名代替对齐证据。SRT/ASS 的组装是本地实现方向，不声称两家默认直接生成这些文件。
3. 合并多个配音片段时，为每段时间戳加上前序音频实际时长及插入静音的累计偏移；后续如裁剪、变速、增删停顿，应同步更新字幕时间轴。该步骤是根据局部时间戳进行时间轴编排的实施建议，不是供应商额外功能保证。
4. **不默认增加 ASR**。只有所选模型/音色实际不返回时间戳、返回精度无法满足需求，或输入变成既有音频时，再单独研究 ASR / 强制对齐。它是另一个服务、另一次调用及额外成本；本轮未核实其接口和单价，不能标为已含或免费。

依据：source URL=https://help.aliyun.com/zh/model-studio/cosyvoice-tts-http-api 、https://help.aliyun.com/zh/model-studio/cosyvoice-voice-list.md ；publisher=阿里云；pub_date=未知；accessed=2026-12-06；confidence=medium / unverified；class=recommendation（火山部分为 search-only 条件分支）。

## 成本算式（不编总价）

设第 i 次实际计费合成的供应商计费字符数为 B_i，核实后的模型单价为 P 元/万字符；重试、改文稿和重合成均按实际账单计费条件计入，不能只数最终视频一次。

- 按量合成预算式：`C_TTS = Σ(B_i / 10000 × P)`；各家/各版本的 B_i 规则必须分别核实，不能直接按汉字数或音频秒数互换。当前阿里 P、火山后付费 P 和完整折算规则均留待补证。
- 火山已读预付费最小包：`预先支付 = 29.4 元`，额度 `200000 个供应商计费字符`、一年；名义满额折算 `29.4 / 200000 × 10000 = 1.47 元/万计费字符`。实际有效单价取决于已消耗额度，未用完/过期、超包后价格及字幕是否另有计费项未核实。
- 若另选 ASR/对齐：`C_额外对齐 = 实际计费音频量 × 对应服务单价`（按该服务实际秒/分钟/小时单位），不是上述 TTS 的默认组成部分。
- `C_总 = C_TTS + C_可选对齐 + C_存储与传输 + C_其他已确认计费项`；未核实免费额度、时间戳附加计费或失败计费规则，不据此扣减预算或认定为零。

报价依据：source URL=https://docs.volcengine.com/docs/doubao-voice/billing-instructions?lang=zh#推理价格 ；publisher=火山引擎；pub_date=未知；accessed=2026-12-06；confidence=medium / unverified；class=official-price（代数为 recommendation）。

## 已读来源与抓取缺口

| 编号 | 官方来源 | 本轮结果 |
|---|---|---|
| S1 | https://help.aliyun.com/zh/model-studio/cosyvoice-tts-http-api | HTTP 200，读到模型/格式/时间戳/鉴权 |
| S2 | https://help.aliyun.com/zh/model-studio/model-pricing （含 .md 重试） | HTTP 200，正文过大被截断，未到 CosyVoice 章节 |
| S3 | https://help.aliyun.com/zh/model-studio/non-realtime-tts-user-guide.md | HTTP 200，读到调用方式及 v3-flash 示例 |
| S4 | https://help.aliyun.com/zh/model-studio/cosyvoice-voice-list.md | HTTP 200，读到 v3-flash 中文音色及时间戳支持 |
| S5 | https://docs.volcengine.com/docs/doubao-voice/billing-instructions?lang=zh | HTTP 200，重试后读到预付费报价，后付费及计费折算被截断 |
| S6 | https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-websocket?lang=zh | HTTP 200，正文被导航截断；.md 尝试 404，不作为新增来源证据 |
| S7 | https://docs.volcengine.com/docs/doubao-voice/quick-start-old-console?lang=zh | HTTP 200，读到页尾日期；开通细节主要为检索线索、不可外推新版本 |

**优先补证顺序**：①两家大陆直连现行后付费单价及字符折算；②新账号开通/认证及 3.0 音色和完整字幕协议；③内置音色及输出商用、面向多租户收费 SaaS 与 API 转售的不同许可边界；④请求上限、字幕附加费用、失败/重试计费与额度。完成前三项前，只宜给出条件试跑名单，不宜作正式供应商定标。
