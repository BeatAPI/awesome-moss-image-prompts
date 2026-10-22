# Layered character lineup in perspective

[Gallery](https://beatapi.io/prompts/moss-image/v-moss-image-2-5d-b100ad8f) · [Source](https://civitai.com/images/146365822)

![Layered character lineup in perspective](https://media.beatapi.io/prompt-gallery/moss-image/be4da0ea1d0552ee/image.webp)

## Prompt

~~~~text
画面阵列与构图布局

整体阵列：画面采用了非常经典的对角线纵深阵列（阶梯式斜线构图）。以金属栏杆的钢丝为视觉引导线，从左后方向右前方延伸，形成强烈的透视感（近大远小）。

人物层级阵列：人物被栏杆在物理上分割成了三个纵深阵列，高低错落：

第一阵列（右前景）：人物最大，占据画面右下角，形成视觉重心。

第二阵列（中景栏杆后）：三人并排，呈“V”字形或倾斜一字排开，构成了画面的中段主体。

第三阵列（左远景）：人物最小，位于左上角，平衡了整个画面的重量感。

线条阵列：下方黄黑相间的防撞条斜线阵列，以及背景看台阶梯的横向/斜向阵列，进一步强化了画面的空间延伸感。

🎨 画面文字（左下角）

大大的白色艺术字：MOSS Image 2.5D Style

👧 人物描述（按阵列由近及远）

第一阵列（右前景）：

短发褐发少女，戴着棕色贝雷帽，红瞳。

身穿深蓝色西装外套、白衬衫，系着深色领结。

她正用右手在右眼前比作一个“圆圈”或望远镜的姿势，表情有些呆萌和专注。

第二阵列（中景栏杆后，从左至右）：

右侧：银白色长发少女，蓝瞳，笑容灿烂。身穿红黑格子衬衫。右手在眼前比出“V”字（剪刀手）。

中间：深褐色头发（双马尾），蓝瞳。身穿浅灰色连帽卫衣。双手交叠放在下巴处，做出可爱的拍照或害羞姿势。

左侧：黑发长发，戴着白色发带，紫瞳。身穿粉色外套，对着镜头比出“V”字（剪刀手），表情开朗。

第三阵列（左远景，楼梯上）：

浅绿色/金发短发少女。

身穿绿色外套，内搭黑色衣服。

她闭着眼睛，仰着头，双手举起，姿势非常随性活泼。

🏙️ 场景与光影

她们站在带有多根钢索的金属栏杆后方，栏杆下方有黄黑相间的警戒条纹。

背景是宽阔的户外混凝土看台阶梯，阶梯边缘有红色区域。

明亮的白天，阳光充足，整体色调清新柔和，呈现出日常的轻松感。
~~~~

## Negative prompt

~~~~text
mutated,missing limb,malformed hands,cross-eyed,mutated hands and fingers,malformed limbs,mutation,ugly,floating limbs,bad hands,missing fingers,disconnected limbs,disfigured,poorly drawn face,extra limb,fused fingers,too many fingers,extra arms,skin blemishes,skin spots,mutated hands,extra legs,bad feet,poorly drawn hands,acnes,deformed,logo,grayscale,monochrome,signature,worstquality,blurry,low quality,watermark,cropped,bad anatomy,sketches,bad proportions,out of focus,lowres,normal quality,username,text
~~~~

## Settings

~~~~json
{
  "model": "MOSS-Image",
  "width": 1024,
  "height": 1536,
  "seed": 970868279828658,
  "steps": 8,
  "sampler_name": "Euler",
  "cfg": 3,
  "scheduler": "sgm_uniform",
  "generation_width": 1024,
  "generation_height": 1536,
  "denoise": 1,
  "variant": "SFT"
}
~~~~

LoRA: `MOSS_Image_SFT_8_steps_dmd_v0.1.safetensors (weight 1)`
