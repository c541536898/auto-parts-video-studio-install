---
name: auto-parts-ffmpeg-remix
description: "Codex workflow for passenger-car-parts multi-source video remix: ingest, analyze frames, assess usable material, plan, render with FFmpeg and QA 15–20-second TikTok/Facebook videos. Separate from auto-parts-video-studio."
---

# Auto Parts FFmpeg Remix — V1.1.0-rc1

## Trigger
Use this skill for **multi-source** footage supplied by staff (including TikTok/Douyin downloads). This skill is a NEW independent skill; **never alter** `auto-parts-video-studio` without administrator authorization.

## Hard constraints
- 仅允许已确认适用于本次小汽车商品的小汽车配件素材。重卡、拖拉机等非小汽车配件视频禁止使用，逐条预警；用途不明的视频先排除并核实。执行下文“小汽车配件范围检查”。
- Staff collect/upload files; this skill NEVER searches or downloads from social platforms.
- No avatar generation, HeyGen, voice cloning, fake warehouse or factory scenes. Do not claim original shooting where third-party footage appears.
- Output 15–20 s, preferred 18 s; 9:16, 1080x1920, H.264 MP4; English product captions; avoid fabricated OEM codes, fitment, claims, prices or authorizations.
- Source video never enters Git; don't save secrets in repo. Record available source information without inventing provenance.

- 成片只保留清晰、与商品有关的人声。禁止加配乐、音效、环境声或无关背景人声。优先用独立干净声轨；混在一起的声音只在本地分离并试听。无人声或非必需且分不干净的区间静音；必需口播不能用时补录或换源。不能静音后声称保留口播。
- 保持原产品画面：不加滤镜、LUT、美颜、调色、曝光修正、锐化和特效转场。仅做必要的裁切、拼接、等比缩放或补边、英文字幕与编码，不改变实物颜色、比例或形态。
- 默认使用真实动态镜头；静图、循环、定格不作为补时长手段。批量重排和画面查重只辅助检查，不决定选镜或主题。

## Workflow — execute in this order
1. Read files in the staff-provided material directory (or `input/raw/`); Do not require staff to supply product information or a video brief. Infer the product and choose a suitable topic from the supplied footage using the section below. If no platform is specified, use the common TikTok/Facebook vertical organic-video format; this is a planning default, not permission to publish or run ads. Record source and intended use. Edit staff-shot or otherwise permitted footage; third-party clips without confirmed reuse permission are reference-only. No special paperwork template required; never invent permission.
2. Call `python scripts/media_inventory.py --input input/raw --output analysis/media_inventory.json` (requires ffprobe). Extract frames for visual inspection: `python scripts/contact_sheet.py --input input/raw --output analysis/frames` (requires ffmpeg). If two input files have the same stem with different extensions, extract their frames in separate runs into distinctly named output folders so that frames cannot overwrite each other. Record the actual sample times. Inspect frames, readable on-screen text and actual speech/audio as available; apply “从视频判断商品与剪辑主题” below before evaluating whether the footage is sufficient. ffprobe/FFmpeg do **not** identify auto parts semantically.
3. 根据下文“从视频判断商品与剪辑主题”完成商品证据判断，再执行“小汽车配件范围检查”，逐个审查来源视频并记录禁用/待核实结果。只有用途已确认的小汽车配件素材才可进入后续可用镜头。Create `analysis/shot_list.json` with entries `{source_file,source_in,source_out,product,visual_description,confidence,usable}`. 先看带时码的概览抽帧，再动态复查候选片段的动作、标签、音轨与前后衔接；静态缩略图不证明整段可用。 Verify English part identification and visible markings; unknown part => do not guess; unknown vehicle applicability => exclude pending verification, not merely omit the caption.
4. 先从合格素材中自主选定可实现的视频主题（员工已有明确要求时遵循该要求），简要说明商品判断及主题依据，无需例行等待员工批准。**剪辑前素材门槛**：按下文“素材不足时先补充再剪辑”执行。必须先向员工报告素材检查结论；BLOCK 时停止在此步骤，不创建成片时间线、不渲染，不用重复镜头凑时长。补充或调整需求后重新检查，达到 PASS 或仅有非必需改善项的 WARN 才进入下一步。
5. Refine the selected evidence-supported topic and plan rather than asking staff to choose a video type or concatenating unrelated shots. Original editorial commentary or analysis should add audience value. Draft 15–20s timeline; opening 0–3s clearly shows product; shots naturally flow; optional 3–7s cabinet, 7–15s details, 15–18s conclusion. 同一条主线先交代目标配件，再按类别展示证据，最后接可核实的使用/安装镜头（如有）或自然收尾。不同型号/适配件不得混称同一款；对比时分开标注。
6. 再核对时间线中的每个来源不在禁用或待核实清单中；发现违规来源就停止渲染并移除该来源，不能通过改名、裁切或改字幕规避。Save `project/timeline.json` conforming to `references/timeline.md`; Use unique clip IDs and retain available source information. A rights record and rights_id are not required by the renderer.
7. Render using `python scripts/render_timeline.py --timeline project/timeline.json --input-dir input/raw --output output/final.mp4 --target-platform tiktok --mode organic` (or facebook, paid_ad). FFmpeg trims/resamples each video, uses aspect-preserving scale+pad by default to avoid clipping product; concatenates and encodes. This starter renderer creates **silent** video and does not auto-add subtitles, music, voice or transitions. 默认静音中间文件属于正常路径。需要保留人声时，只把逐段试听、和时间线对齐的干净语音轨加回，绝不直接映射混杂的源声轨。
8. 按已核实的信息加英文字幕，不遮挡商品或落在平台 UI 区域。只合入前一步验收的人声；无人声则保持静音。可用 `references/timeline.md` 的命令对齐并合入经核验的独立语音；保存实际命令。
9. Run `python scripts/qa_video.py --input output/final.mp4 --output output/qa_report.json`; confirm `technical_pass: true` in the report, not just the exit code. 完整解码、真实观看并试听导出成片；静音看一遍，确认仅凭画面和字幕也能辨认配件和关键动作。与源片对照商品色泽；记录静音区间、人声清晰度和非人声残留；未试听不得宣称通过。 Automated file tests are not artistic, copyright or ad-policy approval.
10. Generate cover from a suitable actual frame; write `output/edit_report.md` with clip provenance when known, captions, defects, commands, QA and platform publication warnings. No auto-upload/posting.
11. Recommend changes to `references/style_library.md` on new reference videos; manager reviews via PR. Never push unapproved improvements into stable branch.

## 从视频判断商品与剪辑主题

**员工只需提供素材目录。** 不把商品名称、型号、卖点、适配车型或视频需求当作必须填写的表单；先自行检查素材。员工主动补充的信息可作为参考，但仍需和画面核对。

### 商品判断
- 结合视频中的可读文案/字幕、包装和零件标识、实际语音中明确说出的配件名称，以及零件结构、安装位置和演示上下文进行判断。文字和语音必须能对应到正在展示的商品；片头通用文案、广告口号、自动字幕错字、背景人声不能直接作为商品结论。出现疑点时查看邻近镜头或重听相关语音。
- 记录支持结论的文件名、时间段、可辨文字或语音原句、画面特征及不确定之处，写入 `analysis/product_assessment.json`。只有实际读到/听到的内容才能作为证据；使用可用的音频理解或转写能力时检查关键配件名称，不能把自动转写当成已核实事实。没有可用的听音/转写能力时如实说明，不能声称已经识别语音。
- 当明确名称与画面/上下文一致时，确认配件类别并使用准确的中英文名称；不能因为员工没填商品资料而阻塞。类别能确认但品牌、型号、OEM 编号、适配年款或性能不能确认时，采用已确认的通用类别名称，省略无证据的细节，不要求员工补齐无关信息，也不编造卖点。
- 文字、语音、画面互相冲突，或仍不能确认配件类别及小汽车用途时，先补抽帧/检查上下文。仍不能确认才把该视频列为待核实并排除，一次性告知需要更清晰的部位/标识镜头或一条关键确认信息；员工无法提供资料时可换视频。不得仅凭外形猜名称，也不能仅凭文案把重卡或拖拉机配件改判为小汽车配件。
- 多个视频先按确认的商品类别/型号和内容关系分组，不把不同配件拼成同一商品，不把不同车型的演示误当成同一配件。无法确定同款时可选择证据充分的一组，或明确区分的配件介绍主题；不可暗示型号、适配或性能相同。

### 品类选镜
- 滤芯：整体 → 滤纸/密封边/结构 → 标签或可核实的安装位置。刹车片：整体 → 摩擦面/背板/槽型 → 可读盒标。点火线圈：主体 → 接插件/安装孔 → 编号或真实装配动作。
- 皮带看齿形/楔槽及印字；减震器看安装点及零件标识；轴承看内外圈、密封和编号。优先选支撑当前主题的证据镜头，不强迫填满每种角度。

### 自主选择视频需求
综合合格素材的商品清晰度、镜头类型、可证实信息、连贯性和时长选择最合适的主题：整体与细节充足可做商品展示/配件介绍；有清晰真人讲解可做讲解摘要；有完整关键操作步骤才做安装/使用演示；有可比条件及证据才做对比；卖点无证据则不做效果或性能宣传。自动选择主题不等于增加自动配音、字幕或其他未执行功能。

默认由 Codex 选定一个可实施方案，向员工简要说明“识别到什么配件、依据是什么、准备怎样剪”，然后按素材门槛继续，不再例行询问“商品信息是什么”或“想做什么类型”。没有指定目标时，优先选择现有合格素材能完整支持的方案，不先选真人/安装主题再因缺少相应画面要求补拍；仍必须满足商品可辨认、必要细节和有效时长等底线。任何合理主题都无法成立时才暂停并给出补拍清单。员工已有明确目标时不得擅自降低要求；提出替代方案并取得其同意后再按新目标检查。

## 小汽车配件范围检查

在素材充足性检查和剪辑前审查每个视频，结合实际画面、车型/设备、可见标识和可靠的商品适配资料判断用途。不能只凭文件名、文件夹标签、员工口头称为“汽配”或零件外形相似就放行；也不能把 FFmpeg/ffprobe 当作车型识别工具。必要时补抽帧、查看前后镜头或核实型号，抽样不足不能宣称整段已通过。

- **确认是非小汽车配件：禁止使用整条来源视频。** 包括重卡/货车、拖拉机/农机、工程机械、客车/巴士、摩托车等非小汽车用途的配件或安装演示。不能用其中局部画面冒充小汽车配件，也不能作为过渡、背景、封面或对比镜头使用。来源含有此类配件展示的混合视频同样排除，要求提供独立、可核实的小汽车配件素材。不得为了凑时长降低标准；不要擅自删除员工原文件。
- **用途不明或信息冲突：暂不可用。** 通用轴承、滤芯等仅凭近景无法区分车型时，不武断判为重卡，也不直接放行。先检查视频文案、语音、整体/标识及安装环境等证据，不预先要求员工提供商品资料；仍不能判断时再请求关键确认或更清晰镜头，核实前标为待核实并排除。通用件只有在可核实证据支持本次小汽车商品用途时才可采用，不得仅因员工说“通用”解除禁用。
- **确认是本次小汽车配件：可继续检查。** 小汽车包括轿车、SUV、乘用 MPV 等；仍需通过商品一致性和素材充足性检查。背景偶然出现卡车不等于主体配件属于重卡，应据主体、实际演示用途和适配资料判断，证据不足则待核实。

将结果写入 `analysis/source_scope_review.json`，逐个记录来源文件、结论（可继续检查/禁止使用/待核实）、画面证据与时间段、判断依据、需要员工补充的信息。禁用或待核实文件的镜头均标记 `usable: false`，后续计划、渲染、封面及输出报告均不得选用。用途判定由 Codex 根据画面和证据完成；渲染器不会自行识别重卡或拖拉机，必须在生成时间线前落实此检查。

先向员工逐条提示，不要把告警只藏在报告文件里：

> ⚠️ 非小汽车配件素材预警：`文件名`（`时间段`）展示的是`重卡/拖拉机等用途及证据`，不符合本项目的小汽车配件范围。**这条视频无法使用，已排除，禁止用于本次剪辑。** 请更换为能确认小汽车适配用途的商品展示或演示视频。

待核实时改为：“⚠️ `文件名` 的配件用途尚不能确认，暂时无法使用，已排除。请补充……后重新检查。”不能把不确定结论写成已识别事实。

警告后重新统计剩余合格素材。若不足以完成视频，报告整体 BLOCK，按补拍清单暂停等待；若剩余素材足够，可在已明确告知员工剔除结果后仅用合格素材继续。员工更换文件或提供可核实的新证据后重新审查，不能仅凭要求“继续剪”忽略禁用规则。

## 素材不足时先补充再剪辑

检查真实画面及可用片段，不凭文件名、文件数量或视频总时长判断素材充足。以本次商品、视频目标和计划表达的卖点为准；模糊、遮挡、错误商品和大量重复片段不计入可用素材。

- **商品展示**：必须能清楚辨认目标商品，有适合开头展示的整体镜头，以及支撑本次卖点的细节/角度。缺少整体展示、关键部位看不清、型号混淆、主张无画面或可靠资料支撑，判为 BLOCK。
- **真人出镜**：根据员工明确目标或自主选定且素材可支持的方案，判断是否需要真人讲解、安装操作或使用演示。需要却缺失，判为 BLOCK 并要求员工补充合适素材。纯商品展示不强制真人；缺少真人仍要明确告知“本次未提供真人画面，可补拍讲解/手部演示；当前商品展示方案不依赖真人”，不得伪造人物；员工明确要求真人时不得擅自改为无需真人的方案，无明确要求时可自主采用商品展示方案。
- **其他必要镜头**：对比类缺少相同条件的对比画面、安装类缺少关键步骤、使用效果类缺少真实效果画面，或可用内容不足以组成连贯的 15–20 秒视频，判为 BLOCK。不要靠拉长、循环、无关库存画面、虚构字幕补缺。无明确目标时可自主选择有证据支持的更简单主题并重新检查；员工已有明确要求时，取得其同意后才改目标。
- 无法查看素材或完成关键内容判断时，说明“尚未完成素材检查”，暂不剪辑，不把工具故障写成素材合格或缺失的事实。对产品识别不确定时向员工核实。

输出简明的“素材检查与补拍清单”，包含：`PASS / WARN / BLOCK`、缺少什么、证据（文件名/时间段或已检查范围）、影响、具体补拍方式、建议原片时长、必需/建议。建议时长只是拍摄指导，不是固定验收阈值。优先把本轮缺项一次说全。

例如：商品整体看不清 → 补拍正面/侧面稳定完整镜头，各约 5–8 秒；卖点是接口细节但没有近景 → 补拍对焦清晰的接口特写约 5–8 秒；目标为真人安装讲解但无出镜 → 补拍真人或符合方案的手部操作及关键步骤，每段约 8–15 秒。不得要求拍摄未确认安全的操作。

BLOCK 时明确提醒员工：“当前素材不足，已暂停剪辑。请按清单补充或优化素材，完成后我会重新检查再剪辑。”等待员工提供补充素材或明确调整目标，再执行本门槛；不能只提醒一句就继续导出。WARN 只用于不影响当前目标的可选改善，说明继续的依据；PASS 才表示本次所需素材已满足，并不代表未经检查的商品信息也已确认。

## Windows setup
See `README_安装使用.md` for the employee setup. Install the approved public release at its pinned commit only; no private repository access is needed. Stage and verify the new copy before moving the matching old copy to a backup outside skill discovery paths. Do not modify `auto-parts-video-studio`. `windows/check_dependencies.ps1` only checks tools; it does not install them.

## Operator output
State: `PASS`, `WARN` or `BLOCK`; chosen topic and source evidence; cutlist; actual file paths; QA; any unverified assumptions. Do not fabricate completed files.
