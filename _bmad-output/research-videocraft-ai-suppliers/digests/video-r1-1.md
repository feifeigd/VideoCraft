# 官方视频生成 API 候选证据摘要（R1-1）

- 研究基准日及 accessed：**2026-12-06**（会话提供的日期；不是网页发布日期）。仅使用本轮公开网页，没有账号、没有注册、充值、提交素材或实际 API 调用；未读取项目其他文件。
- 决策：**将火山方舟 Seedance、阿里云百炼万相、可灵列入约三家“待开账号验证”的候选，而不是已通过采购或上线的供应商。** 方舟规格证据较完整；百炼图生视频协议明确；可灵价格正文可读。方舟与百炼的精确视频价格表未在本轮可核读正文中完整取得，可灵API域名归属及竖屏/文件限制仍需补证。
- 本轮网络预算：3 次 web_search + 12 次 web_fetch = **15 次**，不再联网。按同一文档 HTML/Markdown/镜像/锚点合并，实际尝试阅读 **7 个逻辑来源**；其中部分页面只有空壳或截断。搜索结果中的第三方文章及托管于官方域名的用户文章没有作为产品证据。
- confidence 表示本轮证据强度，不代表效果。价格、性能、兼容性只获得单一发布方或单页证据，均为 **unverified / medium**，没有独立交叉核验。未知项 confidence=low。支持仅表示“文档宣称支持”，不等于实测通过。
- 不判断真实动作效果、速度、成功率或大陆网络可用性；北京地域接口也不等于已测大陆可用。15–30 秒可用多个镜头后期拼接是需求侧方案，不是对供应商跨镜头一致性的保证。

## 研究规则（原文）

1. Never conclude from training data alone. What you already know proposes hypotheses, queries, and structure; conclusions require evidence retrieved or imported this run. A claim you cannot evidence is stated as an unverified belief or not at all.
2. The research firewall. Project context — tickets, briefs, PRDs, code, memory, persistent_facts — shapes what to ask, never what is true. It is inadmissible as evidence: every claim in a research artifact traces to a digest or import file with a source. Research subagents receive only their brief — no project files, no ambient context — unless the plan explicitly grants a named document.

## 来源登记与读取边界

以下各项的 accessed 均为 **2026-12-06**；未见可靠正文发布日期时 pub_date=未知。搜索引擎时间不得当作正文发布日期。

|源|URL|publisher|pub_date / 日期边界|实际读取情况|
|---|---|---|---|---|
|V1|https://ark.volcengine.com/region:cn-beijing/docs/create-video-generation-task-api.md|火山引擎 / 火山方舟|未知；搜索元数据 2026-11-25 UTC，仅记录、不认定发布日|HTML 最初仅导航；Markdown 成功，读取参数、能力、示例；长文经工具保存后定位阅读|
|V2|https://ark.volcengine.com/region:cn-beijing/docs/model-pricing.md|火山引擎 / 火山方舟|未知；文末有 `updated: 2026-05-27`；另一镜像搜索元数据为 2026-12-04 UTC，互不一致|Markdown抓取成功，可见通用价格说明，但工具显示中段省略，未保留可逐项核读的视频价表；不能声称已读到具体视频单价。此前 docs.volcengine.com HTML 只有导航噪声，追加 .md 返回404，亦不能作为已读价格证据|
|A1|https://help.aliyun.com/zh/model-studio/legacy-image-to-video-api-reference.md|阿里云百炼帮助中心|未知|成功读取图生视频2.1–2.6参数、输出字段、FAQ|
|A2|https://help.aliyun.com/zh/model-studio/model-pricing.md|阿里云百炼帮助中心|未知；搜索元数据2025-11-09 UTC，与页面当前模型内容不能直接等同|HTML 仅标题；Markdown 与带视频锚点的重试都在文本模型部分被截断，**没有读到万相价目表**|
|K1|https://klingai.com/dev/pricing|可灵AI开放平台（页面标题/搜索索引）|未知|抓取正文为空；搜索摘要显示套餐与新模型，不足以支持精确报价或开户门槛|
|K2|https://klingai.com/document-api/pricing/base/video.md|可灵AI开放平台文档|未知|成功读取视频扣减规则及价格表；文本自标来源为同域非.md页面|
|K3|https://kling.ai/document-api/api/video/4-0-flash/image-to-video.md|Kling API 文档自标；与 klingai.com 同属官方的关系本轮未独立证实|未知|成功读取英文图生视频参数、动作提示说明。**域名关联待核验**，不能因名称相似直接等同大陆官方接口|

日期审慎处理：上述已见日期均不晚于研究日；但 V2 的五月更新注释与 V1 中 `doubao-seedance-2-5-260628` 等版本、示例时间存在时间语义不整齐，不能据此重建发布时间线。V1 示例任务创建时间出现2026年4月、模型标识却含260628；只按“网页当前给出的示例标识”记录，不认定该模型在四月已提供。页面存在不等于账号可开通，也不据此宣称不存在的未来能力。

## 1. 火山方舟 Seedance（建议进入开户验证名单）

|ID|claim（含证据摘要）|URL|publisher|pub_date|accessed|confidence / class|是否支持 / 限制|
|---|---|---|---|---|---|---|---|
|V-01|官方创建接口为 `POST https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks`，API Key 鉴权；正文分别列出文生视频、首帧+文字、首尾帧+文字和参考生视频。|https://ark.volcengine.com/region:cn-beijing/docs/create-video-generation-task-api.md|火山引擎|未知|2026-12-06|medium；official_documentation / compatibility / unverified|支持图+文与纯文字的文档路径；是异步任务，不是实测效果|
|V-02|本轮读到的实际 model 示例为 `doubao-seedance-2-0-260128` 与 `doubao-seedance-2-5-260628`；规格中有2.0/fast/mini及2.5/flash。2.0系列时长4–15秒，2.5系列4–30秒，均另支持-1智能选择。|https://ark.volcengine.com/region:cn-beijing/docs/create-video-generation-task-api.md|火山引擎|未知|2026-12-06|medium；model_version / compatibility / unverified|支持15–30秒目标的短镜头组合；不要把系列展示名直接当作model ID；fast/mini/flash的完整实际ID本轮未知|
|V-03|2.0与2.5系列均列720p，9:16对应720×1280；**2.5首帧/首尾帧任务只能 `ratio=adaptive`，保持首帧比例**；2.0可以指定可选比例。|https://ark.volcengine.com/region:cn-beijing/docs/create-video-generation-task-api.md|火山引擎|未知|2026-12-06|medium；compatibility / unverified|竖屏文档支持，但2.5图生视频须事先准备竖图，不能无条件硬传9:16；未验证最终尺寸|
|V-04|价格页正文明确“商品规格及费用以实际下单结果为准”。搜索摘要称视频按token计价并按输入是否含视频分档，但本轮抓取在工具展示中省略了视频价表，**精确视频单价与计费公式未完成正文核实**。|https://ark.volcengine.com/region:cn-beijing/docs/model-pricing.md|火山引擎|未知；有2026-05-27更新注释|2026-12-06|low；pricing / unknown / unverified|不能用摘要中的元/百万token数字做预算；本轮不提供每秒、每条换算，也未独立核价|
|V-06|2.0/2.5开通条件列“满足任一”：余额**>200元**、购买200元及以上专属节省计划、已购对应系列资源包且有余额；需开通模型服务并获取API Key。|https://ark.volcengine.com/region:cn-beijing/docs/create-video-generation-task-api.md|火山引擎|未知|2026-12-06|medium；account / access_requirement|开通有资金条件；**不是已替用户充值**。个人/企业实名认证细则、必须企业与否仍未知|
|V-07|`output_format` 默认mp4，可选mov；`watermark`默认false，true时右下角“AI生成”，false时页面说不含水印；普通任务ID有效期7天。|https://ark.volcengine.com/region:cn-beijing/docs/create-video-generation-task-api.md|火山引擎|未知|2026-12-06|medium；output / compatibility / unverified|MP4目标有文档支持；**任务ID7天不等于下载URL有效期7天**，后者未知；仅确认可见水印参数，隐式标识/元数据未知|
|V-08|页面写明不支持直接上传含真人人脸参考图/视频，另有授权真人素材等方案；已读接口与价目表没有明确给出商用产物授权及面向最终用户转供SaaS条款。|https://ark.volcengine.com/region:cn-beijing/docs/create-video-generation-task-api.md|火山引擎|未知|2026-12-06|medium（人脸限制）/low（授权未知）；content_policy / legal_unknown|人像场景受限；商用、SaaS转供、终端用户协议与数据留存条件**未知**，不能从“有API”推出获准转售|

## 2. 阿里云百炼 通义万相（建议进入开户验证名单，先补价格）

|ID|claim（含证据摘要）|URL|publisher|pub_date|accessed|confidence / class|是否支持 / 限制|
|---|---|---|---|---|---|---|---|
|A-01|已读首帧图生视频模型为 `wan2.6-i2v`、`wan2.6-i2v-flash`；`img_url`必填，prompt可选，2.6提示词≤1500字符。正文注明已有2.7新版，推荐优先选用。|https://help.aliyun.com/zh/model-studio/legacy-image-to-video-api-reference.md|阿里云|未知|2026-12-06|medium；model_version / compatibility / unverified|图+文字支持；**不是穷尽最新版本**，2.7具体ID、价格与能力未阅读，不把2.6说成最新|
|A-02|2.6两款图生视频均为2–15整数秒、720P/1080P（默认1080P）；图像宽高240–8000像素，2.6文件≤20MB。|https://help.aliyun.com/zh/model-studio/legacy-image-to-video-api-reference.md|阿里云|未知|2026-12-06|medium；compatibility / unverified|需显式设置720P；30秒可规划两次15秒生成后拼接，但连续动作/主体一致性没有实测保证|
|A-03|图生视频输出比例尽量接近输入图，宽高需16倍数，文档明确不能保证精确比例；建议目标比例图像与后期裁剪/填充。|https://help.aliyun.com/zh/model-studio/legacy-image-to-video-api-reference.md|阿里云|未知|2026-12-06|medium；compatibility / unverified|9:16目标为条件支持，不等于保证720×1280精确输出；本轮未核验真实竖屏成品|
|A-04|模型、endpoint、API Key须同地域；北京示例为 `https://{WorkspaceId}.cn-beijing.maas.aliyuncs.com/api/v1/services/aigc/video-generation/video-synthesis`，异步头 `X-DashScope-Async: enable`；旧北京域名仍可使用是文档说法。|https://help.aliyun.com/zh/model-studio/legacy-image-to-video-api-reference.md|阿里云|未知|2026-12-06|medium；integration / compatibility / unverified|有大陆地域文档路径；需百炼API Key和业务空间。注册、实名认证、企业条件、是否须预充值**未知**；不能据北京接口判断实际国内可用性|
|A-05|成功任务返回video_url，**下载链接24小时有效**，MP4/H.264；task_id也写24小时有效。`watermark`默认false，true时右下角固定“AI生成”。|https://help.aliyun.com/zh/model-studio/legacy-image-to-video-api-reference.md|阿里云|未知|2026-12-06|medium；output / compatibility / unverified|MP4有文档支持；需及时转存。水印开关仅证明可见水印说明，隐式标识/合规豁免未知|
|A-06|2.6支持 `shot_type=single/multi`，仅在prompt_extend=true生效；flash另有audio=true/false，audio=false优先于audio_url且按无声视频计费。|https://help.aliyun.com/zh/model-studio/legacy-image-to-video-api-reference.md|阿里云|未知|2026-12-06|medium；feature / pricing_rule / unverified|文档支持单镜头/多镜头控制；不代表真实动作或叙事效果。该图生视频接口不能去掉必填图来冒充文生视频；独立T2V模型ID与限制本轮**未知**|
|A-07|精确价格与计价单位**本轮未完成正文核实**。搜索摘要曾显示 `wan2.6-i2v` 有声720P“0.6元/秒”，但价格页抓取被截断在文本模型部分，未读到该表。接口文档仅显示audio影响计费、并指向价目表。|https://help.aliyun.com/zh/model-studio/model-pricing.md ; https://help.aliyun.com/zh/model-studio/legacy-image-to-video-api-reference.md|阿里云|未知|2026-12-06|low；pricing / unknown / unverified|**0.6元/秒不是本摘要认可的已核价，不用于成本排序或报价**；免费额度、失败收费、地域价差未知；要补读可见完整视频价格表|
|A-08|已读API页未提供明确的商用产物授权、SaaS转供许可、终端用户责任、素材保存条款。|https://help.aliyun.com/zh/model-studio/legacy-image-to-video-api-reference.md|阿里云|未知|2026-12-06|low；legal_unknown|商用及转供SaaS是否明确允许：**未知**；没有找到不等于禁止|

## 3. 可灵官方API（条件候选，先确认官方域名与大陆开户路径）

|ID|claim（含证据摘要）|URL|publisher|pub_date|accessed|confidence / class|是否支持 / 限制|
|---|---|---|---|---|---|---|---|
|K-01|klingai.com文档价表列Kling4.0/4.0 Flash及3.0、2.6、2.5等版本；按视频能力资源扣减，非聚合中转站价目。|https://klingai.com/document-api/pricing/base/video.md|可灵AI开放平台文档|未知|2026-12-06|medium；supplier_documentation / unverified|官方品牌文档候选；**系列名不是已验证请求model字段**，账号可见版本没有实测|
|K-02|无输入视频时，720p价格表：Kling4.0为1.0积分（¥1.0）/秒，4.0 Flash为0.6积分（¥0.6）/秒；有输入视频则采用另一单价，并按输出×2或输入+输出计费。|https://klingai.com/document-api/pricing/base/video.md|可灵AI开放平台文档|未知|2026-12-06|medium；pricing / unverified|图片+文字且不含参考视频按“无输入视频”分支理解，须开户核对。仅此单一官方价表；套餐折扣、实际支付和最低充值未核实|
|K-03|同表按无输入视频、720p价计算，5秒Flash为3积分（标示¥3）、4.0为5积分（标示¥5）。|https://klingai.com/document-api/pricing/base/video.md|可灵AI开放平台文档|未知|2026-12-06|medium；pricing_estimate / unverified|只是按价表乘法；不构成第二来源或实际扣费记录。K1搜索套餐摘要不作为已核实的3000元最低门槛|
|K-04|读到另一域名kling.ai文档：图生视频路径 `/image-to-video/kling-4.0-flash`，Bearer API_KEY，contents支持prompt与first_frame；明确用提示词描述后续人物动作、镜头移动及场景变化。|https://kling.ai/document-api/api/video/4-0-flash/image-to-video.md|Kling API 文档自标|未知|2026-12-06|medium（页面字段）/low（官方域名关联）；compatibility / unverified|图+文字**条件支持**；与klingai.com官方大陆API的域名关联未交叉证实，不能当作已确认大陆正式base URL；不得直接投生产|
|K-05|该Flash文档settings.resolution仅720p，duration为3–20整数秒；页面有Text to Video兄弟标签。|https://kling.ai/document-api/api/video/4-0-flash/image-to-video.md|Kling API 文档自标|未知|2026-12-06|medium；compatibility / unverified|15秒单段/30秒拼接为待测计划；**9:16、精确像素、图片大小及全部尺寸约束本轮未核实**；兄弟标签不等于已读T2V接口/模型ID|
|K-06|options.watermark_info.enabled默认false；字段说明true生成带水印结果、false不生成该结果。|https://kling.ai/document-api/api/video/4-0-flash/image-to-video.md|Kling API 文档自标|未知|2026-12-06|medium；output / unverified|仅证实“是否同时生成带水印结果”的选项，**不能推导主视频必然无任何水印**；MP4、下载URL期限、隐式标识仍未知|
|K-07|本轮可读价表与图生视频页没有足够的开户/实名/企业资格及合同授权证据；K1正文为空。|https://klingai.com/dev/pricing ; https://klingai.com/document-api/pricing/base/video.md|可灵AI开放平台文档|未知|2026-12-06|low；account_unknown / legal_unknown|个人可否开API、需企业与否、最低预付、商用产物、SaaS转供明确许可均**未知**；不把C端会员权益当API权益|

## 综合筛选与下一步（尚未执行）

|候选|现在可以做出的决定|试跑前的证据/授权闸门|
|---|---|---|
|火山方舟Seedance|入围；接口、模型示例、720p、竖屏及MP4证据较齐全，精确价格未核实|补视频完整价表、实名认证/企业条件、下载URL TTL、商用及向SaaS终端用户提供服务许可；用户自行决定是否接受>200元等开通条件；确认2.0或2.5的准确可见ID与水印合规|
|阿里云百炼万相|入围；先用已查到的2.6协议做设计参考，不承诺最便宜|补完整万相价表及2.7新版，独立T2V接口，个人/企业实名与付费门槛，SaaS条款；确认720p竖图输出比例与24小时转存|
|可灵|保留第三家条件候选，不自动开账号、不支付|先从klingai.com官方入口验证kling.ai文档域名及大陆正式API根域、实际版本；补竖屏、MP4、URL TTL、开户最低购买与SaaS许可|

**共同未核实问题：**三家真实画质、动作遵循、生成延迟、审核成功率、大陆多运营商网络、并发/限流、失败重试实际扣费、生成内容权属免责、输入/输出保留与训练使用、终端用户条款及隐式水印。任何一家都没有得到“可合法转售/转供SaaS”的明确公开条款证据。

**下一轮公开研究（需另分配网络预算）：**优先官方服务协议/模型补充条款、开户和实名认证说明、输出查询/下载说明；价格需第二份官方独立计费说明或可见控制台报价作一致性校验（同页HTML和Markdown不是独立来源）。不能完成时继续标unknown/unverified。

**未来仅由用户授权后试跑：**统一同一张自有非真人竖图与动作提示词，各家先试一个5秒720p镜头；记录请求ID、实际model、输出尺寸/时长/容器/编码、可见及隐式标识、usage与账单、URL失效时间、审核状态和实际延迟；再用三个5秒镜头或两个15秒镜头验证15–30秒拼接。该计划没有在本轮实施，也不构成充值或上传授权。
