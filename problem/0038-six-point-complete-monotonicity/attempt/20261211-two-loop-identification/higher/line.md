# 六至八圈的边线、法向导数与七圈角点

本篇保留作者表的精确代数核对，并给出固定两指标时求第三指标整条生成函数的方法。使用 [留数说明](../residue.md) 所列的有限圈函数与欧氏分支。以下结果不提供六至八圈的低阶符号证书。

## 1　七圈有一项必须区分的常数

两份 2019 年 SLAC 附表 [SixGluonAmpsAndCops](https://s3df.slac.stanford.edu/people/lance/Cosmic/SixGluonAmpsAndCops.zip) 和 [SixGluonHPLLines](https://s3df.slac.stanford.edu/people/lance/Cosmic/SixGluonHPLLines.zip) 中的 `e7111` 一致。[Caron-Huot 等，1903.10890v1](https://arxiv.org/pdf/1903.10890v1#page=26) 和 [v2 的式 (4.2)](https://arxiv.org/pdf/1903.10890v2#page=26) 彼此一致。两组之间有如下差异，均按该文旧 cosmic 约定比较 $g^{14}$ 项。

| 来源 | $\zeta_8\zeta_3^2$ | $\zeta_6\zeta_3\zeta_5$ | $\zeta_4\zeta_5^2$ |
| --- | ---: | ---: | ---: |
| 两份 `.m` 中的 `e7111` | $348280/3$ | $219656$ | $85536$ |
| 式 (4.2) | $361720/3$ | $206216$ | $95136$ |

其余项相同，其中 $-1432\pi^6/189=-7160\zeta_6$。论文值减附表值为

$$
\begin{aligned}
\delta_7
&=4480\zeta_8\zeta_3^2-13440\zeta_6\zeta_3\zeta_5+9600\zeta_4\zeta_5^2\\
&=384\zeta_4(2\zeta_2\zeta_3-5\zeta_5)^2>0.
\end{aligned}
\tag{15.1}
$$

用 $\zeta_2=\pi^2/6<5/3,\ \zeta_3<1+1/8+\int_2^\infty t^{-3}\,dt=5/4,\ \zeta_5>1$ 即可判定严格性。不能把差异归于多重 zeta 值的不同基。

固定 [1903.10890v2 式 (2.27)、(2.29)](https://arxiv.org/pdf/1903.10890v2#page=10) 的 $\rho_{\rm old}$ 后，Lacia 采用 (4.2)。在 Atlas 的 $F_L=(-1)^L\mathcal E^{(L)}$ 中，直接使用附表会使 $F_7$ 增加 $\delta_7/128=3\zeta_4(2\zeta_2\zeta_3-5\zeta_5)^2$。下文按同一换算和 Dixon–Liu 的新版角点、边线两套文件逐项比较，结果支持论文值。本核对不推断两份附表差异的历史成因。

影响限于七圈零阶。用相同的末项和低权边界积分时，顶行加常数不改变任何非零阶导数。[高阶证明](../tail.md) 中的七圈留数在进入权 11 前先取了三次微分，根本不用 `e7111`。八圈使用新版的独立顶行，且 $\rho$ 没有 $g^2$ 项，故也不引入这一差。四、五圈的输入独立于这两份旧表。

## 2　固定横向阶数的代数消元

下文的 $\mathbf G$ 包括权零至 $2L$ 的函数列，必要时直接纳入顶行及其高权末项。设

$$
d\mathbf G=\sum_{i=u,v,w}(M_i\,d\log i+B_i\,d\log(1-i)+Y_i\,d\log y_i)\mathbf G .
$$

矩阵按微分次数降权，即从任一行取一次末项降一权。若 $K_\lambda$ 表示作者字母表中的矩阵，$a=u/(vw),b=v/(uw),c=w/(uv),m_i=(1-i)/i$，则 $M_u=K_a-K_b-K_c-K_{m_u}$、$B_u=K_{m_u}$，其余按轮换，$Y_i=K_{y_i}$。用 $x=1-u,y=1-v,z=1-w$。下标字母 $y_i$ 始终指六边形字母。

**命题 15**　取以上有限的有理矩阵可积系统，假设沿一般射线的正则解共用作者指定的角点列 $b_*$，目标行在角点实解析。对每个 $j,k\ge0$，有常有理矩阵 $R_{jkr}$，使该行的 $[y^jz^k]$ 生成函数由下式投影得到

$$
[y^jz^k]\mathbf G=\sum_{r=0}^{j+k}x^{-r} R_{jkr}G_0(x),\qquad
G_0(x)=\mathbf G(x,0,0).
\tag{15.2}
$$

这里的列符号指先在 $0<y<x<1$ 取 $z$ 展开、再在固定 $x>0$ 时取 $y$ 展开。每个标量组合都是 $x^{-r}H_w(x)$ 的有限和，系数为角点周期的线性组合，$H_w$ 是 [命题 11](../fifth/line.md) 约定的二字母调和多对数。词长不超过顶行权数，$j+k>0$ 时至少少一。对正则的目标行，$x=0$ 的表观极点全部可去。这里不要求所有含奇字母的中间列在三变量角点有 Taylor 展开。

**证明**　首先按 [式 (13.1)–(13.2)](../fifth/endpoint.md) 循环置换到 $w=1$。固定 $0<y<x<1$，根取

$$
D=\sqrt{(x-y)^2+(-2x-2y+4xy)z+z^2},\qquad D\big|_{z=0}=x-y .
$$

沿 $(tx,ty,tz)$ 积分时，径向系数中除 $(\sum B_i)/t$ 外，分母只涉及 $1-tx_i$ 和 $D(tx,ty,tz)/t$，后者在 $z=0$ 时恒为 $x-y$。故在 $z=0$ 附近可逐权全纯取系数，相同论证适用于固定 $x>0$ 的 $y=z=0$ 附近。$\sum B_i$ 湮灭角点列是正则起值的必要条件。将面解记为 $G(x,y)=\mathbf G(x,y,0)$，置

$$
N_u=M_u-Y_u,\quad N_v=M_v+Y_v,\quad J_v=B_v-Y_u+Y_w,\quad H=2(Y_u-Y_v).
$$

于是

$$
G_0'=\left(\frac{\sum B_i}{x}-\frac{N_u}{1-x}\right)G_0,\qquad
G_0(0)=b_*,
\qquad
y\partial_yG=\left(J_v-\frac{y N_v}{1-y}+\frac{y H}{y-x}\right)G .
\tag{15.3}
$$

前式直接逐权积分得到二字母表达，非空词的末字母为 1。后式在 $G_n=[y^n]G$ 上给出 $J_vG_0=0$ 及

$$
(nI-J_v)G_n=-\sum_{a=1}^n(N_v+x^{-a}H)G_{n-a}\qquad(n\ge1).
\tag{15.4}
$$

因 $J_v$ 严格降权，逆为有限和 $\sum_{p\ge0}J_v^p/n^{p+1}$，故 $G_n$ 的矩阵系数至多含 $x^{-n}$。

现在回到三变量。在同一支直接微分 $y_i=(i-z_+)/(i-z_-)$，得

$$
z\partial_z\mathbf G=
\left(
B_w-\frac{z M_w}{1-z}-
\frac{(x-y+z)Y_u+(y-x+z)Y_v+z(x+y+z-2)Y_w/(1-z)}{D}
\right)\mathbf G .
\tag{15.5}
$$

括号的常数项为 $J_z=B_w-Y_u+Y_v$。写 $d=x-y$。对 $s>0$，括号的 $z^s$ 项是 $P_s(x,y)/d^{2s}$，分子的每个单项式总次数介于 $s$ 与 $2s$。事实上 $[z^a]D^{-1}$ 的分母为 $d^{2a+1}$，分子是 $(-2x-2y+4xy)^{a-2b}d^{2b}$ 的线性组合，$0\le2b\le a$。乘以 $\pm d$，或乘以至少一次 $z$ 和至多一次的 $x,y$ 再补足 $d$ 次数，均给上述范围。$M_w$ 项只需乘 $d^{2s}$。

因 $kI-J_z$ 在 $k>0$ 时可逆，由卷积归纳得

$$
[z^k]\mathbf G=\frac{Q_k(x,y)}{d^{2k}}G(x,y),\quad
Q_0=I,\qquad Q_k=(kI-J_z)^{-1}\sum_{s=1}^k P_sQ_{k-s}.
$$

$Q_k$ 的总次数范围为 $k$ 到 $2k$。对于其中的单项式 $x^a y^b$，在 $x^ay^b/d^{2k}$ 中取 $[y^\ell]$，所得非零项是 $x^{a+b-2k-\ell}$ 的常数倍。再与 $G_{j-\ell}$ 合并便得 (15.2)。非零横阶至少使用一次微分矩阵，故词长也有相应限制。解析目标行的 $[y^jz^k]$ 在 $x=0$ 解析，消去所有负幂。这完成证明。

本机原稿 `work/four-loop-bulk/recurrence.md` 从径向方程处理固定横阶。本式使用横向留数的有限逆，直接给出极点阶数上界。若 $x^{-r}H_w$ 项需提取 $[x^n]$，只要取 $[x^{n+r}]H_w$，故同样可以使用 [调和和递推 (11.1)](../fifth/line.md)。

## 3　边线和第一法向导数

记 $\ell_L$ 为已恢复物理归一化和符号的投影。依 (15.4)，

$$
\begin{aligned}
F_L(1-x,1,1)&=\mathcal C_L(x)=\ell_L G_0(x),\\
-\partial_v F_L(1-x,1,1)&=\mathcal B_L(x)+\mathcal G_L(x)/x,\\
\mathcal B_L&=\ell_L(I-J_v)^{-1}(-N_v)G_0,\qquad
\mathcal G_L=\ell_L(I-J_v)^{-1}(-H)G_0 .
\end{aligned}
\tag{15.6}
$$

因此 $[x^ny]F_L(1-x,1-y,1)$ 等于 $[x^n]\mathcal B_L+[x^{n+1}]\mathcal G_L$。计算中 $\mathcal G_L$ 的空词系数为零。特别地，在五圈，(15.6) 重建了 [原有两块](../fifth/line.json) 的全部 $583+244$ 个非零项。原有推导在另一套函数基上对 $x[y]F_5$ 作常微分和分部积分，这次直接用 $J_v$ 的有限逆。

### 有理矩阵

用 [source.py](source.py) 的 `OPS` 表表示以下五种操作，右列的字母指 $K_\lambda$。

| 代码 | 矩阵 | 作者字母 |
| --- | --- | --- |
| `0` | $\sum B_i$ | $m_u+m_v+m_w$ |
| `1` | $-N_u$ | $-a+b+c+m_u+y_u$ |
| `L` | $J_v$ | $m_v-y_u+y_w$ |
| `B` | $-N_v$ | $a-b+c+m_v-y_v$ |
| `G` | $-H$ | $-2y_u+2y_v$ |

对二进制词 $s$，从左至右分别取 $s$、$\mathtt L^p\mathtt B s$ 和 $\mathtt L^p\mathtt G s$，最后乘对应权的角点列并对 $p\ge0$ 求和。所得是 (15.6) 中三块的 $H_s$ 系数。迭代积分的外层在左，取末项时先作用于余积的最右字母，所以作者的余积下标要向左补字母。单独的 $\mathtt L^p$ 在 $p>0$ 时作用于角点常数为零，由 (15.4) 前的 $J_v G_0=0$ 也可见。

[head.py](head.py) 将高于权 11 的部分直接按末项化简。

* 一至五圈从 `e1uvw` 至 `e5uvw` 取整行。六、七圈分别先取 1、3 个末项。用 `e6111`、`e7111` 和 `e7consts` 补入此前的角点项。此阶段保留 `.m` 原值。
* 八圈按 `MHV8quintuples` 中的 3、33、127、392、1110 条关系逐级化简，五重末项投影到 384 个独立行。此前的 0 至 4 重角点项取 `EZMHVcoproducts111` 中相应的 $1,6,21,62,166$ 个字段。
* 权 11 及以下使用 `MYE`、`MYO` 及 `YE111`。作者规定 `YO` 的角点值为零。权 11 的六个未定数按 [Dixon–Liu，2308.08199v1，式 (10.5)](https://arxiv.org/pdf/2308.08199v1#page=42) 取 $(-337920,-16896,-608256,236544,-1317888,9934848)$。

[contract.py](contract.py) 对每一权同时进行行乘。若第 $i$ 行各项的分母最小公倍数为 $d_i$，$m=\operatorname{lcm}_i d_i$，则将矩阵第 $i$ 行乘 $d_i$，输入第 $i$ 列乘 $m/d_i$，用整数乘完再除以 $m$。中间约分每次用全矩阵与总分母的公因数。没有浮点判断。

### 两次归一化及比较

令 $s=g^2$。在 [2308.08199v1 式 (2.26)–(2.30)](https://arxiv.org/pdf/2308.08199v1#page=10) 的新版 cosmic 约定下，先对一至七圈的旧表乘出版附件中的 $\chi=\mathtt{XtoZgfactor}$，树级取 1。这里的乘法一律指耦合级数卷积。[exact.py](exact.py) 检查 $\rho\chi=\rho_{\rm old}\bmod s^8$。八圈顶行已经用新版约定。最后对新表 $Z$ 取 $(-1/2)^L[s^L]\rho Z$，即恢复 BDS-like 归一化、$a_{\rm Atlas}=2g^2$ 和符号。按 Bernoulli 数将偶 zeta 化为 $\zeta_2$ 的幂，保留其余周期作为形式单项式，沿用作者的 `Zeta113` 表示 $\zeta(11,3)$ 等约定。此种相等性检验只用充分的代数恒等式，无需任何周期独立性猜测。

另一路按 [同文 §11](https://arxiv.org/pdf/2308.08199v1#page=42)，直接从 `EZMHVg_u11_omu[L]` 读取 $H_s(1-u)$ 的未压缩词。文件开头一处写成 `uu1`，坐标、字段及后续说明均指定 $(u,1,1)$。先将每一圈的空词同 `EZMHVgL_111` 比较，再恢复物理归一化。逐词比较结果如下。

* 旧表余积还原的 $\mathcal C_L$ 与直接边线在 $1\le L\le8$ 的所有非空词一致。空词仅七圈相差 (15.1) 折算后的 $\delta_7/128$。[程序](contract.py) 首先断言差式，再只替换该空词，最后要求整张表完全相等。
* 五圈的 $\mathcal B_5,\mathcal G_5$ 与 [命题 11](../fifth/line.md) 所用 $D(x)$ 的一次和零次幂两块相同。六至八圈的第一法向导数由余积计算，未得到另一份独立的法向表来交叉核验。

[有理运算记录](ledger.json) 给出各块的项数与 SHA-256，以下为非零词数。

| 圈数 | $\mathcal C_L$ | $\mathcal B_L$ | $\mathcal G_L$ |
| ---: | ---: | ---: | ---: |
| 5 | 694 | 422 | 187 |
| 6 | 2798 | 1911 | 763 |
| 7 | 11260 | 8004 | 3067 |
| 8 | 45051 | 32525 | 12283 |

## 4　复查方法

从 [SLAC 作者页](https://s3df.slac.stanford.edu/people/lance/Cosmic/index.html) 下载 [留数证明第 5 节](../residue.md) 的两个 ZIP 和下表前两项，均按原名放在本尝试的 `work/` 中。`.zip` 不必解压。第三项用于查旧表另一处 `e7111`，第四项仅供单独执行 `exact.py` 时核对两条边线的角点，第五项供查阅命名约定。后面三项不参与生成主记录。

| 文件 | SHA-256 |
| --- | --- |
| [EZMHVcoproducts111.txt](https://s3df.slac.stanford.edu/people/lance/Cosmic/MHV8/EZMHVcoproducts111.txt) | `b213151525b38959004b6da8e65b4d0f0b75fb76b3d6fd551f5f6613cc35d9b3` |
| [EZMHVg_u11_lin.zip](https://s3df.slac.stanford.edu/people/lance/Cosmic/MHV8/EZMHVg_u11_lin.zip) | `993026c99beb70ecf46456deb79371205d40b992ed0f25b3a070e6ac3f60b44d` |
| [SixGluonHPLLines.zip](https://s3df.slac.stanford.edu/people/lance/Cosmic/SixGluonHPLLines.zip) | `9366f95e9f849a6f63e4aa4c65a84218a74a4abe25d9464668b2d9aff6e0b656` |
| [EZMHVg_uu1_lin.zip](https://s3df.slac.stanford.edu/people/lance/Cosmic/MHV8/EZMHVg_uu1_lin.zip) | `328721c8ab81e9b4169c4196adc1a39118dac85c495fdcd18d57a5d908537fd5` |
| [ftoMZV16.txt](https://s3df.slac.stanford.edu/people/lance/Cosmic/MHV8/ftoMZV16.txt) | `3bb0c8a657ab212f69153890734ea3b637dadd1c92387fba604bcbd34a1d4398` |

在本目录用支持 64 位小端 `array('q')` 的 Python 执行

```sh
uv run --no-project --with gmpy2==2.3.2 python -B source.py
uv run --no-project --with gmpy2==2.3.2 --with python-flint==0.9.0 python -B contract.py
```

第一步只将各权的有理系数按顺序存储在 `../work/M*.int`，第二步校验这些字节并在整数上运算。修正前的整表 SHA-256 应为 `ec711487ab708a1fbfd0723d3cced5995900e8bbf8c0d3e7068365fea36f11b7`，修正后的 `../work/normal-corrected.json` 应为 `92d0a34a59d9df97ada7b22bc1d179fc89d2f61360c099623174761b478f5d25`。记录按圈数与块名索引，块内按调和多对数的词和周期单项式排序。首次核对时，先生成未修正整表，再对同一字节串执行差式核验和修正。这里把两步连成一次可复算的流程。
