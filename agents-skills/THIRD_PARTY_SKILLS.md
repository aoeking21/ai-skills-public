# 外部技能清单（未收录源码）

以下技能在 Mac 的 `~/.agents/skills` 中存在，但来自第三方上游（HyperFrames / HeyGen、OfficeCLI），且带自身的更新机制与许可，因此本仓库只登记、不收录源码。需要时从上游重新安装。

| 技能 | 来源 / 安装方式 |
| --- | --- |
| hyperframes | HyperFrames（HeyGen），`npx hyperframes skills update` |
| hyperframes-animation | 同上 |
| hyperframes-audio | 同上 |
| hyperframes-cli | 同上 |
| hyperframes-core | 同上 |
| hyperframes-creative | 同上 |
| hyperframes-keyframes | 同上 |
| hyperframes-registry | 同上 |
| faceless-explainer | 同上，`npx hyperframes skills update faceless-explainer` |
| media-use | 同上（HyperFrames 媒体技能，内含上游遥测配置） |
| officecli | OfficeCLI 官方技能，随 officecli 工具安装 |

另：`aoeking-xiezhen-director`、`wechat-miniprogram-builder` 在 Mac 上的版本与仓库 `skills/` 下的版本逐文件一致，未重复收录。

## Phase 1 (2026-10-11) — vendored, pinned, stored in `skills/`

| Skill | Source | Commit |
| --- | --- | --- |
| grill-me, grilling, handoff | https://github.com/mattpocock/skills (skills/productivity/) | 49dd158d1076134a641b33efb035946536778336 |
| grill-with-docs, triage, setup-matt-pocock-skills, domain-modeling | https://github.com/mattpocock/skills (skills/engineering/) | 49dd158d1076134a641b33efb035946536778336 |
| find-skills | https://github.com/vercel-labs/skills (skills/find-skills) | 13e4063a1cf913f5606d57d42ab83a86f5001e04 |

Installed by copy (not `npx skills add`). find-skills is NOT linked into `agents-skills/` because OpenClaw also loads `~/.agents/skills`.

## 未收录（许可不兼容）/ Excluded

| 技能 | 来源 | 原因 |
| --- | --- | --- |
| dbs-ai-check, dbs-hook, dbs-resonate, dbs-xhs-title | https://github.com/dontbesilent2025/dbskill （© dontbesilent） | CC BY-NC 4.0（禁止商用），与本仓库 MIT 许可不兼容，故不在公开版中再分发。请从上游安装：`npx skills add dontbesilent2025/dbskill` |

## 已收录的第三方技能与许可 / Vendored third-party (kept)

| 路径 | 上游 | 许可 |
| --- | --- | --- |
| skills/grill-me, grilling, handoff, grill-with-docs, triage, setup-matt-pocock-skills, domain-modeling | https://github.com/mattpocock/skills | MIT |
| skills/find-skills | https://github.com/vercel-labs/skills | MIT |
| agents-skills/humanizer-zh | https://github.com/op7418/Humanizer-zh （© 歸藏） | MIT（见目录内 LICENSE） |
| agents-skills/jev-browser-ultrafast（封装） | https://github.com/browser-use/jev-ultrafast | MIT |
| image-generation/female-portrait-director | https://github.com/liyue-aigc/female-portrait-director （© 李岳） | MIT（见目录内 LICENSE） |
| image-generation/nuyoah-xiezhen-prompt/upstream | https://github.com/nuyoah-ai-works/nuyoah-xiezhen-prompt （© 南鸢 nuyoah） | MIT（见 upstream/LICENSE） |

上游 MIT 许可原文见 `third_party_licenses/`。

## v0.2.0 视频系技能的方法来源 / Method sources (2026-12-17)

以下技能为作者原创综合，只摘编规则与措辞并注明出处，未整装、未复制上游文件或脚本；上游许可如下：

| 技能 | 方法来源 | 许可 |
| --- | --- | --- |
| skills/face-lock-video | ndpvt-web/capy-video-gen-skill（两阶段流程与实测数据）；LuoJiangYong/muse-video-skill（Flow 操作规则）；Frio99/muse-ugc-skills（单母图派生）；masonmosen/muse-video-prompt-skill（接续警示） | MIT（各上游） |
| skills/photo-env-video | JuneYaooo/rea-video（对标判定、包装层隔离，经手册转述） | Apache-2.0 |
| skills/video-script-director | HardestStories 短片工作流（流程骨架）；lis022892-dot/promptforge-ai（叙事打分结构）；Frio99/muse-ugc-skills、LuoJiangYong/muse-video-skill（生成清单、资产登记）；JuneYaooo/rea-video（包装层隔离）；X 公开帖方法摘要（@Diesol、@PJaccetturo、@meAsifAi、@LiEvancool，帖链接见技能内） | MIT / Apache-2.0；X 帖仅摘要方法并附链接 |
| skills/first-frame-video-director | X @Kainative 拆解帖与 @bobolv235824 原提示词（方法改写，帖链接见技能内） | 仅摘要改写并附链接；原帖完整示例文本许可未核清，未再分发 |

未收录（许可未核清）：first-frame-video-director 的原帖逐字示例、photo-env-video 曾引用的提示词候选池，均未随 v0.2.0 发布。

## v0.3.0 开发者系技能来源 / Developer skills (2026-12-21)

| 路径 | 上游 | 许可 |
| --- | --- | --- |
| skills/defect-discovery, skills/defect-fixing-verification-loop | https://github.com/Chisiki1/muse-agent-operations-kit （© 2026 Chisiki1） | MIT（原文见 `third_party_licenses/chisiki1-muse-agent-operations-kit.LICENSE`；本地仅做去重与路径/署名清理，程序正文为上游原文） |
| skills/grounded-prompt-gate, skills/research-first | 作者原创 | MIT（随本仓库） |

## v1.0.0 摄影系技能来源 / Photography skills (2026-12-25)

| 路径 | 来源 | 许可 |
| --- | --- | --- |
| skills/character-expression-director | 作者原创情绪词库；FACS 动作单元为 Ekman & Friesen 标准面部动作编码系统，对照表按标准 AU 编写，X @aisima2046 的 FACS 写法帖为灵感来源之一（未复制其文本） | MIT（随本仓库） |
| skills/vibeshot-candid-photography, skills/character-candid-photography, skills/summer-boyfriend-pov | 作者原创 | MIT（随本仓库） |

未收录（第三方来源许可未核清）：master-colorist-director（复刻 X 作者 Miller 的调色方法帖，无再分发许可）、rare-style-explorer（风格库部分蒸馏自 Midjourney SREF 画廊，许可未核清），均未随 v1.0.0 发布。
