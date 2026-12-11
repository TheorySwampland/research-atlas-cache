# 三维临界 Ising 的非高斯子列

* **目标**　在[题面](../../problem.md)指定的三维各向同性最近邻 Ising、精确临界、零场、无限体积自由态上，证明按实际方差归一的磁化场有非高斯子列极限。
* **路线**　比较折叠电流与普通双电流的避让概率，控制附面集的磁容量，再用逆协方差对奇偶延拓的不同响应排除两点衰减的边际指数。
* **状态**　2026-12-11 完成[英文证明稿](output/pdf/ising.pdf)，经分段和全文内部重推及有限图精确算术检查，尚待外部核验。没有使用未证的临界指数、慢变振幅、旋转或共形协变假设。
* **一句话结论**　稿中推出 $G(x)\ge c(1+|x|)^{-3/2+\epsilon}$，其中 $\epsilon>0$，从而有一条公共方差归一子列，其极限在每个非零非负 Schwartz 窗上都具有严格负的四阶累积量。

## 结论的范围

写 $M_R(f)=\sum_{x\in\mathbb Z^3} f(x/R)\sigma_x$。固定任意非零非负实 Schwartz 参考窗 $\psi$。定理 1.2 给出二幂半径 $R_j\to\infty$，使

$$
 X_{R_j}(f)=M_{R_j}(f)/\sqrt{\operatorname{Var}M_{R_j}(\psi)}
 \quad\Longrightarrow\quad X(f).
$$

这是强对偶 $\mathcal S'(\mathbb R^3)$ 上的场律收敛，并有同列的所有 Schwartz 混合矩收敛。$\operatorname{Var} X(\psi)=1$。还有四枚支撑两两分离的非负光滑紧支窗，其联合四阶累积量严格负。取得四阶缺口的二幂序号集有正下密度，最终场律在其中取子列。$\epsilon$ 没有显式数值。

正文还证明了平移不变性、立方对称、原格可反射方向的反射正性、正的跨镜范数和多项式聚类。这里没有声称解出 Atlas #13 的纯幂规范、全网格场律唯一性或 Möbius 协变。全旋转和完整 OS 重构涉及旧稿的独立论证，其与此次结果的关系见[核验说明](work/review.md)。

## 阅读顺序

先读 [PDF](output/pdf/ising.pdf) 第 1–2 页和 [中文导读](work/argument.md)。原有四点判据与本轮新论证的分界在第 6 节末。第 2–6 节独立推出定理 1.1，证明过程中无需反设场极限高斯。第 7–8 节再由幂改进得到定理 1.2。

| 正文 | 核心用途 |
| --- | --- |
| [§2　删点与尺度](paper/scale.tex) | 任意带号源的删点变分界、全尺度 $\chi_r\asymp r^3q(r)$ 和假想记录列 (2.9) |
| [§3　折叠与避让](paper/reflection.tex) | 同一标点集的三种外部配分，特别是 (3.6)–(3.8) |
| [§4　多壳条件概率](paper/annulus.tex) | 在同一余图保留长、短两条关联，证明附面条件下的指数下尾 (4.2) |
| [§5　容量](paper/capacity.tex) | 将依赖整份样本的平衡荷转交给早先各层访问偏少的站，得到 (5.5) |
| [§6　逆协方差](paper/energy.tex) | 原格试探函数的修正与极限中 (6.9)、(6.10) 的符号矛盾 |
| [§7　有限图四点](paper/fourth.tex) | 首碰换源与加一份无源电流的费用，给出 (7.1) 的 $1/9$ 常数 |
| [§8　极限](paper/field.tex) | 正下密度、紧性、共同矩、分离窗及[同列性质](paper/property.tex) |

## 维护与复现

[主文件](paper/ising.tex) 规定正文顺序，各节使用命名标签交叉引用。证明以 `paper/` 为准。[中文工作稿](work/current/capacity.md) 保留了用另一种 Green 核表述的容量论证。图形与参考文献分别在 [domain.tex](paper/domain.tex)、[reference.tex](paper/reference.tex)。变更正文后应重新编译并核对导读中的编号。

在本目录运行以下命令。TeX 使用本机 `yurie-thm`，在未安装该包的环境下退回 `amsthm`。两种编译均已检验。Python 仅用标准库。

```sh
mkdir -p tmp/pdfs output/pdf
(cd paper && latexmk -pdf -halt-on-error -outdir=../tmp/pdfs ising.tex)
cp tmp/pdfs/ising.pdf output/pdf/ising.pdf
uv run python -B script/check.py > tmp/check.json
cmp tmp/check.json output/check.json
```

[检验程序](script/check.py) 调用[独立枚举](script/oracle.py)并用断言核对公式，[基准计数](output/check.json)只记录每类检查的次数。证明的适用范围、文献和旧稿来源、审查过的薄弱处均见[核验说明](work/review.md)。
