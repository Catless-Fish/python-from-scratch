# Day01–02 Python 入门

这两天我想弄清楚一件事。把代码写进 VS Code，按下运行按钮之后，到底是谁在执行它？

## Day01 初识 Python

### 从一个计算器说起

如果要算 5 件商品的总价，每件 10 元，我可以直接在计算器里输入 `10 * 5`。写成程序后，还可以让用户输入单价和数量，按同一套规则反复计算。编程的第一步，就是把“帮我算一下”拆成计算机能执行的具体指令。

Python 是一门通用的高级编程语言。它的语法比较简洁，代码容易读，也有丰富的开源工具可用于文件处理、网站开发和数据分析。

### 开发效率和执行效率

我最初觉得这两个词容易混淆。拿批量处理图片来说，调用现成的库可以省去自己编写图片压缩算法的时间，这体现的是**开发效率**。程序处理完一千张图片要多久，才是衡量**执行效率**的一个指标。

纯 Python 处理大量计算时可能比较慢。Python 也能调用由 C、C++ 等语言编写的库，把不同工具组合起来，这就是教材中“胶水语言”的含义。很多 Python 程序可以跨平台运行，前提是目标系统有兼容的解释器和依赖。

### 在 Windows 上验证安装

我用 Codex 下载了官方 64 位安装包，自己完成安装，再打开新的 PowerShell 窗口检查。安装时勾选 `Add python.exe to PATH`，方便终端直接通过命令找到解释器。

| 命令 | 检查什么 | 我当时的结果 |
| --- | --- | --- |
| `python --version` | 执行代码的 Python 解释器 | Python 3.14.11 |
| `pip --version` | 安装第三方包的工具及其对应的 Python 版本 | pip 26.3，Python 3.14 |

![PowerShell 中的 Python 和 pip 版本](./images/image.png)

## Day02 第一个 Python 程序

### 从交互式环境到脚本

我先在 PowerShell 中输入 `python`，看到 `>>>` 后输入 `2 * 3`，按回车就得到了 `6`。输入 `quit()` 可以回到 PowerShell。

我还试了 IPython。执行 `pip install ipython` 后，终端提示安装成功，却没有出现教材里的 `In [1]:`。原来还要单独输入 `ipython` 才会启动它。试完后用 `exit()` 退出。

交互式环境适合随手验证一个算式。要反复修改、运行和保存代码，我选择在 VS Code 里写 `.py` 文件。

### 按下运行按钮，谁在执行代码？

```mermaid
flowchart LR
    A["VS Code 编辑代码"] -->|保存| B["hello.py"]
    B -->|提供源代码| C["Python 解释器"]
    D["终端命令或运行按钮"] -->|启动| C
    C -->|"print()"| E["终端显示结果"]
```

用 `python hello.py` 拆开看，前半段指定要启动的解释器，后半段告诉它读取哪个文件。运行同名脚本时，我会核对终端当前目录和编辑器里的文件路径。

### 写下第一条输出语句

在 [hello.py](./example/hello.py) 里，我用 `print()` 输出了两行文字。下面是其中的关键代码。

```python
print('Hello, World!')
# print('你好世界')
print('这是我的第一个Python程序')
```

保存文件，在 `example` 目录的集成终端中运行 `python hello.py`，得到：

```text
Hello, World!
这是我的第一个Python程序
```

我写了三条 `print()`，为什么只看到两行？第二条开头的 `#` 让这一行成为注释。把 `#` 放进引号里，例如 `print('# 你好')`，它就会作为文字一起输出。

三引号可以写跨行字符串。给多行代码加注释时，我在 VS Code 中选中这些行，再按 `Ctrl + /`。

### 排错记录：PowerShell 能找到 Python，VS Code 却找不到

第一次在 VS Code 里运行脚本时，终端提示 `Python was not found`。我在独立的 PowerShell 里已经查到了版本号，以后遇到这种情况，可以按下面的顺序检查。

1. 在 VS Code 集成终端执行 `python --version`。如果这里也找不到 Python，问题出在启动解释器这一步。
2. 保存文件，完全退出 VS Code 后重新打开，让新终端读取更新后的环境变量。
3. 在脚本所在目录再次运行 `python hello.py`。也可以用我电脑上的完整路径 `C:\Python\python.exe hello.py` 验证。

最后脚本成功输出了中英文。以后再遇到类似问题，我会先确认终端能否启动 Python，再检查代码。

```mermaid
flowchart TD
    A{"当前终端能查到 Python 版本吗？"} -->|否| B["重开终端，检查 PATH 或解释器完整路径"]
    A -->|是| C{"运行时提示找不到脚本吗？"}
    C -->|是| D["核对当前目录、文件名和扩展名"]
    C -->|否| E{"有 Python 报错吗？"}
    E -->|有| F["读错误信息，定位文件和行号"]
    E -->|没有但输出不对| G["确认保存和运行的是同一文件，再检查输出语句"]
```

## 随堂自测

先写下自己的判断，再展开核对。涉及代码的题目可以在 VS Code 里用普通脚本验证。

**第 1 题 · 运行脚本**　卸载 VS Code 但保留 Python 和脚本，在脚本目录还能运行 `python hello.py` 吗？

<details>
<summary>展开核对答案</summary>

可以，只要终端能找到 Python。VS Code 负责编辑，解释器执行文件。终端中也可以直接启动解释器。

</details>

**第 2 题 · 效率**　借用现成的图片处理库，写程序从两天缩短到半天。能据此断定处理一千张图片也更快了吗？

<details>
<summary>展开核对答案</summary>

不能。已知的是开发用时减少了。要比较执行效率，还需在相同环境中用同一批图片测量运行时间。

</details>

**第 3 题 · 环境**　`pip --version` 能输出版本号，但 `python hello.py` 失败。下一步怎样区分解释器问题和脚本路径问题？

<details>
<summary>展开核对答案</summary>

在**同一个终端**执行 `python --version`。找不到命令就先检查解释器路径。能看到版本号却提示 `can't open file` 时，核对当前目录和文件名。`pip` 的版本号本身无法验证脚本路径。

</details>

**第 4 题 · 输出**　把下面两行保存成脚本运行，屏幕上有几个 `6`？

```python
2 * 3
print(2 * 3)
```

<details>
<summary>展开核对答案</summary>

只有一个。第一行计算后没有输出，第二行调用 `print()` 显示结果。交互式提示符下直接输入算式会看到回显。

</details>

**第 5 题 · 注释**　逐行预测输出，注意两个 `#` 的位置。

```python
print('A # B')  # print('C')
# print('D')
print('E')
```

<details>
<summary>展开核对答案</summary>

第一行输出 `A # B`，第二行输出 `E`。字符串里的 `#` 是文本，引号外的 `#` 让这一行剩余部分成为注释。

</details>

**第 6 题 · 保存与运行**　改完问候语，终端仍打印旧内容。怎样区分忘记保存和运行了同名文件？

<details>
<summary>展开核对答案</summary>

先按 `Ctrl + S`，在同一终端重新运行。若仍是旧内容，比较编辑器中打开的文件路径与运行命令的路径。直接用目标脚本的完整路径再运行一次，可以排除同名文件干扰。

</details>

### 复习打卡

- [ ] **次日**　不看笔记，画出从编辑到看到输出的过程。给 VS Code、`.py`、Python 和终端各写一句说明。

<details>
<summary>展开核对答案</summary>

```text
VS Code 编辑并保存 → .py 文件保存源代码
                          ↓
终端显示输出 ← Python 解释器读取并执行脚本
```

终端还可以用来输入启动命令。按运行按钮时，VS Code 可以替我发出这条命令。

</details>

- [ ] **三天后**　当前目录是本章根目录，脚本在 `example` 下。如何不切换目录运行它？预测输出后用真实文件核对。

<details>
<summary>展开核对答案</summary>

在 PowerShell 运行 `python .\example\hello.py`。路径从当前目录出发，输出为

```text
Hello, World!
这是我的第一个Python程序
```

</details>

- [ ] **一周后**　独立写一个脚本，第一行输出 `# 商品总价`，第二行算出 5 件单价 10 元的商品总价。再把单价改为 12 验证。

<details>
<summary>展开核对答案</summary>

```python
print('# 商品总价')
print(10 * 5)
```

第二行先输出 `50`，改成 `print(12 * 5)` 后输出 `60`。若给整个算式加引号，就只会打印算式本身。

</details>

## 参考资料

[教材 Day01](https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/01.初识Python.md) · [教材 Day02](https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/02.第一个Python程序.md) · [返回章节目录](../../README.md#章节目录)
