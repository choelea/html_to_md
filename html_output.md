# HTML 表格

2021-06-21 14:19 更新

## HTML 表格

### HTML 表格实例

| First Name   | Last Name   |   Points |
|--------------|-------------|----------|
| Jill         | Smith       |       50 |
| Eve          | Jackson     |       94 |
| John         | Doe         |       80 |
| Adam         | Johnson     |       67 |

## 在线实例

[表格](/tryrun/showhtml/tryhtml_tables) 这个例子演示如何在 HTML 文档中创建表格。

（可以在本页底端找到更多实例。）

## HTML 表格

表格由 `<table>` 标签来定义。每个表格均有若干行（由 `<tr>` 标签定义），每行被分割为若干单元格（由 `<td>` 标签定义）。字母 td 指表格数据（table data），即数据单元格的内容。数据单元格可以包含文本、图片、列表、段落、表单、水平线、表格等等。

HTML 表格的基本结构：

`<table>...</table>` ：定义表格

`<th>...</th>` ：定义表格的标题栏（文字加粗）

`<tr>...</tr>` ：定义表格的行

`<td>...</td>` ：定义表格的列

## 表格实例

## 实例

&lt;table border="1"&gt;

&lt;tr&gt;

&lt;td&gt;row 1, cell 1&lt;/td&gt;

&lt;td&gt;row 1, cell 2&lt;/td&gt;

&lt;/tr&gt;

&lt;tr&gt;

&lt;td&gt;row 2, cell 1&lt;/td&gt;

&lt;td&gt;row 2, cell 2&lt;/td&gt;

&lt;/tr&gt;

&lt;/table&gt;

[尝试一下 »](/tryrun/showhtml/tryhtml_tables_1)

在浏览器显示如下：

| row 1, cell 1   | row 1, cell 2   |
|-----------------|-----------------|
| row 2, cell 1   | row 2, cell 2   |

## HTML 表格和边框属性

如果不定义边框属性，表格将不显示边框。有时这很有用，但是大多数时候，我们希望显示边框。

使用边框属性 `border` 来显示一个带有边框的表格：

## 实例

&lt;table border="1"&gt;

&lt;tr&gt;

&lt;td&gt;Row 1, cell 1&lt;/td&gt;

&lt;td&gt;Row 1, cell 2&lt;/td&gt;

&lt;/tr&gt;

&lt;/table&gt;

[尝试一下 »](/tryrun/showhtml/tryhtml_tables_2)

## HTML 表格表头单元格

表格的表头单元格使用 `<th>` 标签进行定义。

表格的表头单元格属性主要是一些公共属性，如： `align` 、 `dir` 、 `width` 、 `height` 。

大多数浏览器会把表头显示为粗体居中的文本：

## 实例

&lt;table border="1"&gt;

&lt;tr&gt;

&lt;th&gt;Header 1&lt;/th&gt;

&lt;th&gt;Header 2&lt;/th&gt;

&lt;/tr&gt;

&lt;tr&gt;

&lt;td&gt;row 1, cell 1&lt;/td&gt;

&lt;td&gt;row 1, cell 2&lt;/td&gt;

&lt;/tr&gt;

&lt;tr&gt;

&lt;td&gt;row 2, cell 1&lt;/td&gt;

&lt;td&gt;row 2, cell 2&lt;/td&gt;

&lt;/tr&gt;

&lt;/table&gt;

[尝试一下 »](/tryrun/showhtml/tryhtml_tables_3)

在浏览器显示如下：

| Header 1      | Header 2      |
|---------------|---------------|
| row 1, cell 1 | row 1, cell 2 |
| row 2, cell 1 | row 2, cell 2 |

## 表格标题 &lt;caption&gt;

在 `<table>` 标签中我们可以使用 `<caption> ... </ caption>` 标签作为标题，并在表的顶部显示出来。

**注：** 此标签在较新版本的HTML / XHTML中已弃用

## 实例

&lt;table border = "1"&gt;

&lt;caption&gt;这是标题&lt;/caption&gt;

&lt;tr&gt;

&lt;td&gt;row 1, column 1&lt;/td&gt;&lt;td&gt;row 1, columnn 2&lt;/td&gt;

&lt;/tr&gt;

&lt;tr&gt;

&lt;td&gt;row 2, column 1&lt;/td&gt;&lt;td&gt;row 2, columnn 2&lt;/td&gt;

&lt;/tr&gt;

&lt;/table&gt;

[尝试一下 »](/tryrun/showhtml/tryhtml_tables_4)

## HTML 表格高度和宽度

在 `<table>` 标签中您可以使用 `width` （宽）和 `height` （高）属性设置表格宽度和高度。您可以按像素或可用屏幕区域的百分比来指定表格宽度或高度。

## 实例

&lt;table border = "1" width = "400" height = "150"&gt;

&lt;tr&gt;

&lt;td&gt;Row 1, Column 1&lt;/td&gt;

&lt;td&gt;Row 1, Column 2&lt;/td&gt;

&lt;/tr&gt;

&lt;tr&gt;

&lt;td&gt;Row 2, Column 1&lt;/td&gt;

&lt;td&gt;Row 2, Column 2&lt;/td&gt;

&lt;/tr&gt;

&lt;/table&gt;

[尝试一下 »](/tryrun/showhtml/tryhtml_tables_5)

## HTML 表格背景

您可以使用以下方法之一设置 HTML 表格的背景

- `bgcolor` 属性 - 可以为整个表格或仅为一个单元格设置背景颜色。
- `background` 属性 - 可以为整个表设置背景图像或仅为一个单元设置背景图像。
- `bordercolor` 属性 - 可以设置边框颜色。

**注：** HTML5 中不推荐使用 `bgcolor` ， `background` 和 `bordercolor` 属性。不要使用这些属性。

## 实例

&lt;body&gt;

&lt;table border = "1" bordercolor = "green" bgcolor = "yellow"&gt;

&lt;tr&gt;

&lt;th&gt;Column 1&lt;/th&gt;

&lt;th&gt;Column 2&lt;/th&gt;

&lt;th&gt;Column 3&lt;/th&gt;

&lt;/tr&gt;

&lt;/table&gt;

&lt;/body&gt;

[尝试一下 »](/tryrun/showhtml/tryhtml_tables_6)

使用 `background` 属性需要提供图像 URL 地址：

## 实例

&lt;table border = "1" bordercolor = "green" background = "/images/test.png"&gt;

&lt;tr&gt;

&lt;th&gt;Column 1&lt;/th&gt;

&lt;th&gt;Column 2&lt;/th&gt;

&lt;th&gt;Column 3&lt;/th&gt;

&lt;/tr&gt;

&lt;/table&gt;

[尝试一下 »](/tryrun/showhtml/tryhtml_tables_7)

## HTML 表格空间

有以下两个属性，用于调整 HTML 表格中单元格的空间：

- `cellspacing` 属性-定义表格单元格之间的空间
- `cellpadding` 属性-表示单元格边框与单元格内容之间的距离

## 实例

&lt;table border = "1" cellpadding = "5" cellspacing = "5"&gt;

&lt;tr&gt;

&lt;th&gt;Name&lt;/th&gt;

&lt;th&gt;Salary&lt;/th&gt;

&lt;/tr&gt;

&lt;tr&gt;

&lt;td&gt;其琛&lt;/td&gt;

&lt;td&gt;5000&lt;/td&gt;

&lt;/tr&gt;

&lt;tr&gt;

&lt;td&gt;曼迪&lt;/td&gt;

&lt;td&gt;7000&lt;/td&gt;

&lt;/tr&gt;

&lt;/table&gt;

[尝试一下 »](/tryrun/showhtml/tryhtml_tables_8)

## HTML 合并单元格

- 如果要将两个或多个列合并为一个列，将使用 `colspan` 属性
- 如果要合并两行或更多行，则将使用 `rowspan` 属性。

## 实例

&lt;table border = "1"&gt;

&lt;tr&gt;

&lt;th&gt;Column 1&lt;/th&gt;

&lt;th&gt;Column 2&lt;/th&gt;

&lt;th&gt;Column 3&lt;/th&gt;

&lt;/tr&gt;

&lt;tr&gt;

&lt;td rowspan = "2"&gt;Row 1 Cell 1&lt;/td&gt;

&lt;td&gt;Row 1 Cell 2&lt;/td&gt;

&lt;td&gt;Row 1 Cell 3&lt;/td&gt;

&lt;/tr&gt;

&lt;tr&gt;

&lt;td&gt;Row 2 Cell 2&lt;/td&gt;

&lt;td&gt;Row 2 Cell 3&lt;/td&gt;

&lt;/tr&gt;

&lt;tr&gt;

&lt;td colspan = "3"&gt;Row 3 Cell 1&lt;/td&gt;

&lt;/tr&gt;

&lt;/table&gt;

[尝试一下 »](/tryrun/showhtml/tryhtml_tables_9)

效果如下：

| Column 1     | Column 2     | Column 3     |
|--------------|--------------|--------------|
| Row 1 Cell 1 | Row 1 Cell 2 | Row 1 Cell 3 |
| Row 1 Cell 1 | Row 2 Cell 2 | Row 2 Cell 3 |
| Row 3 Cell 1 | Row 3 Cell 1 | Row 3 Cell 1 |

## HTML 表格头部、主体、页脚

表格可以分为三个部分 - 头部，主体和页脚，如同word 文档中页面的页眉、正文、页脚。每个页面保持相同，而正文是表格的主要内容持有者。

头部，主体和页脚的对应的三个标签是：

- `<thead>` - 创建单独的表头。
- `<tbody>` - 表示表格的主体。
- `<tfoot>` - 创建一个单独的表页脚。

表可以包含多个 `<tbody>` 元素以指示不同的页面。

但值得注意的是 `<thead>` 和 `<tfoot>` 标签应出现在 `<tbody>` 之前：

## 实例

&lt;table border = "1" width = "100%"&gt;

&lt;thead&gt;

&lt;tr&gt;

&lt;td colspan = "4"&gt;This is the head of the table&lt;/td&gt;

&lt;/tr&gt;

&lt;/thead&gt;

&lt;tfoot&gt;

&lt;tr&gt;

&lt;td colspan = "4"&gt;This is the foot of the table&lt;/td&gt;

&lt;/tr&gt;

&lt;/tfoot&gt;

&lt;tbody&gt;

&lt;tr&gt;

&lt;td&gt;Cell 1&lt;/td&gt;

&lt;td&gt;Cell 2&lt;/td&gt;

&lt;td&gt;Cell 3&lt;/td&gt;

&lt;td&gt;Cell 4&lt;/td&gt;

&lt;/tr&gt;

&lt;/tbody&gt;

&lt;/table&gt;

[尝试一下 »](/tryrun/showhtml/tryhtml_tables_10)

## HTML 表格的嵌套

您可以在另一个表中使用一个表。可以使用 `<table>` 内的几乎所有标签。

## 实例

&lt;table border = "1" width = "100%"&gt;

&lt;tr&gt;

&lt;td&gt;

&lt;table border = "1" width = "100%"&gt;

&lt;tr&gt;

&lt;th&gt;Name&lt;/th&gt;

&lt;th&gt;Salary&lt;/th&gt;

&lt;/tr&gt;

&lt;tr&gt;

&lt;td&gt;其琛&lt;/td&gt;

&lt;td&gt;5000&lt;/td&gt;

&lt;/tr&gt;

&lt;tr&gt;

&lt;td&gt;曼迪&lt;/td&gt;

&lt;td&gt;7000&lt;/td&gt;

&lt;/tr&gt;

&lt;/table&gt;

&lt;/td&gt;

&lt;/tr&gt;

&lt;/table&gt;

[尝试一下 »](/tryrun/showhtml/tryhtml_tables_11)

## 更多实例

[没有边框的表格](/tryrun/showhtml/tryhtml_tables3) 本例演示一个没有边框的表格。

[表格中的表头 ( Heading )](/tryrun/showhtml/tryhtml_table_headers) 本例演示如何显示表格表头。

[带有标题的表格](/tryrun/showhtml/tryhtml_tables2) 本例演示一个带标题  ( caption ) 的表格

[跨行或跨列的表格单元格](/tryrun/showhtml/tryhtml_table_span) 本例演示如何定义跨行或跨列的表格单元格。

[表格内的标签](/tryrun/showhtml/tryhtml_table_elements) 本例演示如何显示在不同的元素内显示元素。

[单元格边距 ( Cell padding )](/tryrun/showhtml/tryhtml_table_cellpadding) 本例演示如何使用 Cell padding 来创建单元格内容与其边框之间的空白。

[单元格间距 ( Cell spacing )](/tryrun/showhtml/tryhtml_table_cellspacing) 本例演示如何使用 Cell spacing 增加单元格之间的距离。

## HTML 表格标签

| 标签         | 描述         |
|------------|------------|
| <table>    | 定义表格       |
| <th>       | 定义表格的表头    |
| <tr>       | 定义表格的行     |
| <td>       | 定义表格单元     |
| <caption>  | 定义表格标题     |
| <colgroup> | 定义表格列的组    |
| <col>      | 定义用于表格列的属性 |
| <thead>    | 定义表格的页眉    |
| <tbody>    | 定义表格的主体    |
| <tfoot>    | 定义表格的页脚    |

以上内容是否对您有帮助：

在文档使用的过程中是否遇到以下问题：

- 内容错误
- 更新不及时
- 链接错误
- 缺少代码/图片示列
- 太简单/步骤待完善
- 其他

更多建议：

[提交建议](javascript:;)

←

[HTML 图像](/html/html-images.html)

[HTML 列表](/html/html-lists.html) →

[写笔记](javascript:;)

[我要补充](javascript:;)

## 推荐文章

- [W3Cschool 热门编程语言排行榜 2020年 10月 TOP10](/article/44760098.html)
- [HTML如何让文字居中？附两种方式](/article/31152445.html)
- [W3Cschool前端开发入门学习路线2022](/article/63914971.html)
- [index.html是什么？怎么创建？](/article/19800436.html)
- [如何看待00后多数人对电脑基础知识的缺失？](/article/88812919.html)

## 推荐教程

- [Google地图教程](/googleditu)
- [Ember.js 参考文档](/emberjs_guide)
- [jQuery 教程](/jquery)
- [W3C 标准教程](/xuexiw3c)
- [JSON 教程](/json)

## 推荐课程

- [小白学前端：Less快速入门](/minicourse/play/less_txy?fcode=tutorial-html)
- [Vue2入门课程](/minicourse/play/vuecourse?fcode=tutorial-html)
- [前端精品课：HTML+CSS入门](/minicourse/play/qianduan_rygh?fcode=tutorial-html)
- [小白学前端：通俗易懂的Ajax教程](/minicourse/play/ajax_txy?fcode=tutorial-html)
- [Bootstrap3 入门课程](/minicourse/play/bootstrap3course?fcode=tutorial-html)

精选笔记

Copyright©2021 [w3cschool](//www.w3cschool.cn) 编程狮 | [闽ICP备15016281号-3](https://beian.miit.gov.cn/) | [闽公网安备35020302033924号](http://www.beian.gov.cn/portal/registerSystemInfo?recordcode=35020302033924)

违法和不良信息举报电话：173-0602-2364 | [举报邮箱：jubao@eeedong.com](mailto:jubao@eeedong.com)

在线笔记

App下载

扫描二维码

下载编程狮App

公众号

编程狮公众号

意见反馈

意见反馈

X

- 意见反馈： 联系方式：

提交

[查看完整版笔记](/my/note)

保存

关闭

教程纠错

教程纠错

违规举报

X

- 广告等垃圾信息
- 不友善内容
- 违反法律法规的内容
- 不宜公开讨论的政治内容
- 其他

提交

工具

推荐

[更多](https://123.w3cschool.cn/webtools)

[Trae CN](https://www.trae.com.cn/?utm_source=advertising&utm_medium=w3cschool_ug_cpa&utm_term=hw_trae_w3cschool)

[Turtle绘图](https://www.w3cschool.cn/tools/index?name=pythonturtle)

[Markdown编辑器](https://www.w3cschool.cn/tools/index?name=editormd)

[Unix时间戳](https://www.w3cschool.cn/tools/index?name=timestamptrans)

[Mermaid编辑器](https://www.w3cschool.cn/tools/index?name=mermaid)

[Python在线编译器](https://www.w3cschool.cn/tryrun/runcode?lang=python3)

[在线拾色器](https://www.w3cschool.cn/tools/index?name=cpicker)

[正则工具](https://www.w3cschool.cn/tools/index?name=decode_encode_tool)

AI编程工具

[更多](https://123.w3cschool.cn/navaitools)

[Trae](https://www.trae.com.cn/?utm_source=advertising&utm_medium=w3cschool_ug_cpa&utm_term=hw_trae_w3cschool)

[代码小浣熊](https://www.xiaohuanxiong.com/login?utm_source=blmay41)

[星辰Agent](https://agent.xfyun.cn/home?ch=xcagent-aitool16)

[通义灵码](https://www.w3cschool.cn/tongyilingma/)

[文心快码](https://comate.baidu.com/zh)

[CodeGeeX](https://www.w3cschool.cn/codegeex/)

[GitHub Copilot](https://github.com/features/copilot)

[Fitten Code](https://code.fittentech.com/)