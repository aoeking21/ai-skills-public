# 完整示例

## 例 1：开心——表情生图 + 6 秒视频

**输入原文**：`20岁女大学生，长发，开心，要表情生图和 6 秒视频。`

**情绪判断**：情绪：开心｜强度：明显｜表演核心：眉眼舒展、眼角带笑、嘴角自然上扬

**表情生图提示词**：
20 岁女大学生，长发披肩，自然光下胸口以上近景。她开心地笑着：眉眼舒展，眼角带笑，嘴角自然上扬，呼吸轻快，肩膀放松。镜头平视，柔和日光，真实照片质感。

**expression_en**：relaxed brows, eyes smiling with crow's feet, mouth corners lifted naturally, light easy breathing, relaxed shoulders

**6 秒表情变化视频提示词**：
单场景、连续镜头、人物身份一致，不换脸。0.0–1.0 秒：自然状态，表情平静，视线看向镜头。1.0–2.2 秒：眉眼舒展，眼角开始带笑。2.2–4.2 秒：嘴角自然上扬，呼吸变轻快，肩膀放松下沉。4.2–5.3 秒：达到开心的明显强度，笑容完整，眼角笑纹清晰。5.3–6.0 秒：视线和呼吸回落，笑容留一点余韵。

**负面提示词**：表情跳变、人物换脸、身份漂移、五官错位、眼睛不对称、额外人物、额外手指、肢体畸形、文字、字幕、水印、Logo、UI、贴纸、黑屏、闪烁、场景切换

**微调建议**：
- 笑得再收一点
- 换成半身中景
- 眼角笑纹再明显一点

## 例 2：生气——只生图（用户只要生图时，不强行附送视频提示词）

**输入原文**：`30岁女性，短发，生气，只要图。`

**情绪判断**：情绪：生气｜强度：明显｜表演核心：眉心下压、视线锁定、下颌绷紧

**表情生图提示词**：
30 岁女性，短发，自然光下胸口以上近景。她生气地盯着镜头：眉心下压，视线锁定，下颌绷紧，鼻翼轻张，一只手微微握拳。镜头平视，柔和日光，真实照片质感。

**expression_en**：brows pressed down, gaze locked, jaw clenched, nostrils slightly flared, a fist

**负面提示词**：表情跳变、人物换脸、身份漂移、五官错位、眼睛不对称、额外人物、额外手指、肢体畸形、文字、字幕、水印、Logo、UI、贴纸、黑屏、闪烁、场景切换

**微调建议**：
- 生气再收一点，改成冷怒
- 别看镜头，看向画面外

## 例 3：温柔——接入肖像管线的实测（2026-11-30 第一阶段验证）

**输入**：woman 1 原片（face close-up）+ 姿势 P017 + 第三轮美感版亚麻服装，表情换成温柔。

**情绪判断**：情绪：温柔｜强度：明显｜表演核心：眼神柔和停留、眨眼变慢、唇角轻抬

**expression_en**（拼进编译提示词的表情子句）：soft lingering gaze, slow blinks, lips corners gently lifted, soft slow breathing, slight lean forward or a hand brushing hair back

**结果**：一次通过。1152×2048，脸对照真实原片 11 域全过，质量门 passed。文件：`~/workspace/imagine_media/media-generation-expression-verify-gentle-p017-0-ec2413e6-65a4-4b8d-9f0f-856e6784fa9a.webp`（sha256 `8e538b07…`）。完整记录见 `~/workspace/portrait-tasks/expression-director-verify-20261130/GENERATION_LOG.md`。

**验证中发现的教训**：转录的映射表里 9 个情绪缺“呼吸”项（温柔、害羞、生气、冷怒、困惑、厌恶、期待、娇俏、傲娇），质量门第一遍检查时抓出来，已全部补齐。以后新增情绪行必须五项齐全才能入库。

## 例 4：得意——扩展情绪（2026-11-30 扩库）

**输入**：20 岁女大学生，长发，得意。

**情绪判断**：情绪：得意｜强度：明显｜表演核心：斜视带得意、一侧嘴角上扬、微微仰头

**生图提示词**：

> 20 岁女大学生，长发，自然光，胸口以上近景。她的表情是得意的：眉眼带笑，眼神斜视带得意，嘴角一侧上扬，呼吸轻快，微微仰头抱臂。

**expression_en**：eyes smiling, a sideways glance of triumph, one mouth corner lifted, light quick breathing, head tilted back slightly with arms crossed

**负面提示词**：换脸、模板脸、身份漂移、五官错位、眼睛不对称、表情跳变、眉心皱起、撅嘴、含泪、委屈、难过、额外人物、文字、字幕、水印、Logo。

（本例只出提示词，未实际生图。）
