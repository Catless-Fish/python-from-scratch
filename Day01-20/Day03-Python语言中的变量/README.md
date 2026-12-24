# Day03 Python 语言中的变量

## 一、计算机基础知识

计算机硬件系统由五大部分组成：

- 运算器
- 控制器
- 存储器
- 输入设备
- 输出设备

其中运算器和控制器是 CPU 的核心组成部分。

计算机内部使用二进制表示数据，即使用 0 和 1 来表示各种信息。

## 二、变量

变量可以理解为给数据取一个名字，方便我们读取和修改数据。

```python
a = 10
b = 20
c = a + b

print(c)  # 30

a = 100

print(c)  # 30
```

这里有一个需要注意的地方，修改 a 的值之后，c 的值并不会随之改变。

因为在执行 `c = a + b` 时，就已经将计算结果赋给了 c。

[查看变量实验代码](./example/variable.py)

## 三、数据类型

Python 中常用的四种基本数据类型。

| 数据类型 | 英文 | 示例 |
| --- | --- | --- |
| 整型 | int | 100 |
| 浮点型 | float | 3.14 |
| 字符串型 | str | 'Hello' |
| 布尔型 | bool | True、False |

### 1. 整型

Python 支持使用不同的进制表示整数。

```python
print(0b100)  # 二进制，输出 4
print(0o100)  # 八进制，输出 64
print(100)    # 十进制，输出 100
print(0x100)  # 十六进制，输出 256
```

### 2. 浮点型

浮点数可以使用普通写法和科学计数法。

```python
print(123.456)
print(1.23456e2)
print(2.5e3)    # 2500.0
print(2.5e-3)   # 0.0025
```

### 3. 字符串型

使用单引号或双引号包裹的文本。

```python
print(123 + 123)      # 246
print('123' + '123')  # 123123
```

整数相加进行数学运算，字符串相加进行拼接。

### 4. 布尔型

布尔型只有两个值，True 和 False。

```python
print(True)       # True
print(False)      # False
print(int(True))  # 1
print(int(False)) # 0
```

我一开始以为直接打印 True 和 False 会输出 1 和 0，
实际运行后发现，直接打印会保留它们原来的布尔值。

[查看数据类型实验代码](./example/data_type.py)

## 四、变量命名

### 命名规则

- 变量名由字母、数字和下划线组成。
- 数字不能作为变量名的开头。
- 严格区分大小写。
- 不能使用 Python 关键字。
- 尽量避免使用内置函数名。

### 命名惯例

尽量采用小写英文字母，多个单词之间使用下划线连接，
并做到见名知意。

```python
user_name = 'Catless-Fish'
student_age = 20
total_price = 100
```

### 命名示例

| 变量名 | 是否合法 | 说明 |
| --- | --- | --- |
| student_name | 合法 | 推荐使用 |
| 2price | 不合法 | 数字开头 |
| user-age | 不合法 | 包含减号 |
| class | 不合法 | 属于关键字 |
| _count | 合法 | 可以使用下划线开头 |
| print | 合法 | 不推荐，遮蔽内置函数 |
| 商品价格 | 合法 | 建议使用英文 |
| false | 合法 | 区分大小写 |
| False | 不合法 | 属于关键字 |

## 五、变量类型检查与转换

### 1. 类型检查

使用 type() 函数查看数据类型。

```python
print(type(100))      # <class 'int'>
print(type(3.14))     # <class 'float'>
print(type('123'))    # <class 'str'>
print(type(True))     # <class 'bool'>
```

### 2. 类型转换

| 函数 | 作用 |
| --- | --- |
| int() | 转换为整数 |
| float() | 转换为浮点数 |
| str() | 转换为字符串 |
| chr() | 将字符编码转换为字符 |
| ord() | 将字符转换为字符编码 |

```python
print(int(123.45))   # 123
print(float(100))    # 100.0
print(int('123'))    # 123
print(int(True))     # 1
print(chr(65))       # A
print(ord('A'))      # 65
```

需要注意，int() 转换浮点数时会直接截去小数部分，
不会四舍五入。

### 3. 嵌套类型转换

如何将字符串 '123.45' 转换为整数 123？

```python
a = '123.45'
b = int(float(a))

print(b)
print(type(b))
```

转换过程：

```text
'123.45' → 123.45 → 123
   str      float    int
```

## 六、学习过程中遇到的问题

### 1. 使用 print 作为变量名

在学习变量命名时做了一个实验。

```python
print = 100
print('Hello, World!')
```

报错信息：

```text
TypeError: 'int' object is not callable
```

原因：

给 print 赋值之后，当前作用域中的 print 指向整数 100，
继续调用它就会产生类型错误。

解决方法：

修改变量名称，避免与 Python 内置函数重名。

[查看变量命名实验](./example/variable_name.py)

### 2. 忽略了大小写

在进行类型转换时，我把 int() 写成了 Int()。

Python 严格区分大小写，所以以后编写代码时需要注意。

## 七、本章总结

本章主要学习了变量的定义、命名、数据类型以及类型转换。

我认为比较重要的是理解变量的赋值过程，以及不同数据类型
之间的区别。即使两个数据打印出来完全相同，它们的数据类型
也可能不同，进行运算时得到的结果也可能不同。

## 八、参考资料

- [Python-100-Days 第03课 Python语言中的变量](https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/03.Python语言中的变量.md)

---

[返回项目首页](../../README.md)