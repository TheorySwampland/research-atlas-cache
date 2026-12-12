# 二至八圈的高次对数留数证书

## 1　结论及输入

令 $F_L=(-1)^L\mathcal E^{(L)}$，$P_1=Y/2$，$H=E_\star-Y^2/8$，其中 $E_\star$ 是 [式 (12)](identification.md) 的二圈函数。$P_I$ 表示 [零面联合展开](transfer.md) 中保留 $I$ 内变量零幂、保留全部对数的投影。为避免下标歧义，单变量投影记为 $P_{\{u\}}$ 等。对 $3\le L\le8$，定义

$$
M_L=\frac{P_1^L}{L!}+\frac{P_1^{L-2}}{(L-2)!}H,\qquad R_L^*=F_L-M_L.
$$

$R_L^*$ 是为估计引入的差，和物理 BDS 余项 $R_6^{(L)}$ 不同。以下证明

$$
\boxed{\deg_{T_I}P_I R_L^*\le 2L-5+\min(|I|,2)\qquad(\varnothing\ne I\subset\{u,v,w\}),}
\tag{B}
$$

其中 $T_i=-\log u_i$。计算只用很高次的对数，余下权至多三。[九圈延伸](higher/ninth.md) 对公开符号和函数级候选另行分层核对。本篇未计算的低次项包括物理加法常数，保留在 $R_L^*$ 中，[传递引理 B](transfer.md) 对整个差给出一致估计。

输入是以下已发表的有限圈函数解。使用这些解及其所指定的实解析欧氏支作为物理输入，不重作振幅自举，不假设更高圈延续同一字母表。下列行等式和应用于 (B) 的论证为本端核验。

* [Caron-Huot–Dixon–McLeod–von Hippel，1609.00669v2](https://arxiv.org/pdf/1609.00669v2#page=2)，式 (2)–(3)、(7) 及 [式 (12)–(15)](https://arxiv.org/pdf/1609.00669v2#page=3)，[作者数据](https://s3df.slac.stanford.edu/people/lance/Steinmann/index.html) 的 `hexagon_coproducts_5loops.m`。本机原单元 `work/three-loop/hexagon_coproducts_5loops.m` 的 SHA-256 与本次线上文件相同。只取 `euvw`，即 MHV。其大写 `E` 是另一螺旋度。作者文件头部将微分式标为 (6)，而论文 v2 的 (6) 是 Steinmann 限制，分权微分式见 (7)。
* [Caron-Huot 等，1903.10890v2](https://arxiv.org/pdf/1903.10890v2#page=9)，§2、式 (2.29)、[第 25 页](https://arxiv.org/pdf/1903.10890v2#page=25)，[作者 Cosmic 数据](https://s3df.slac.stanford.edu/people/lance/Cosmic/index.html) 的 `SixGluonAmpsAndCops.m`。前五圈给出整行，六、七圈分别取一、三重末项后降至权 11。特别地，`e7111` 与此文式 (4.2) 的 [常数差](higher/line.md) 不进入本篇任何留数。
* [Dixon–Liu，2308.08199v1，式 (2.2)–(2.10)](https://arxiv.org/pdf/2308.08199v1#page=7)，[式 (2.26)–(2.30)](https://arxiv.org/pdf/2308.08199v1#page=10) 和 [第 18 页](https://arxiv.org/pdf/2308.08199v1#page=18)，上述 Cosmic 数据的 `MHV8quintuples.txt`。八圈用 384 个独立的五重末项及该文件随附的逐层关系。它们取值于上一条的权 11 基。用的是作者的函数级系数。
* 两种 cosmic 约定均需把已知有限因子 $\rho$ 乘回，恢复 Atlas 的 BDS-like 振幅。前一种 $\rho=1+O(g^6)$，后一种 $\rho=1+O(g^4)$，$a=2g^2$。乘回对 $F_L$ 的改变量是常数乘不高于 $L-2$ 圈函数的和，对数次数至多 $2L-4$。这恰落在 (B) 的余量内。故下面仅对高次部分使用 cosmic 表，结论 (B) 对恢复归一化后的 $F_L$ 成立。任何低阶符号检验仍须实际恢复该因子。

## 2　算法

用 $G_{d,j}$ 表示第一套基，$B_{d,j}=\mathtt{YE}[d,j]$、$O_{d,j}=\mathtt{YO}[d,j]$ 表示第二套基。每个权的基为列，记

$$
d\mathbf G_d=\sum_\lambda M_\lambda^{(d)}\mathbf G_{d-1}\,d\log\lambda .
$$

取 $\sqrt\Delta\to+1$ 的原点支。各 $y_i$ 是 $u_i$ 乘全纯单位。求 $T_w$ 的零幂对数留数行时，在第一套字母中乘 $D_w=-M_w-M_{y_w}$，在第二套 $(a,b,c,m_u,m_v,m_w,y_u,y_v,y_w)$ 中乘

$$
D_w=M_a+M_b-M_c+M_{m_w}-M_{y_w}.
$$

这里 $a=u/(vw)$、$m_w=(1-w)/w$，字母 $a$ 仅在本式附近使用。$D_u,D_v$ 由轮换得到。这些 $D$ 是矩阵，与 [二圈重建式](identification.md) 的标量 $D_w(u,v,w)$ 无关。

对 $p\ge q\ge r\ge0$，记振幅行乘完
$D_w^pD_v^qD_u^r/(p!q!r!)$ 后的低权函数为 $A_{pqr}$。初始行已乘 $(-1/2)^L$，以换算耦合和符号。幂次表示权数逐次下降的复合。对所取零变量 $I$，含 $w$，且所有非零指数都在 $I$ 内。限于下面 $d\le3$ 的行，乘回 $\rho$ 的修正因字母权不够而消失，故 $[T_w^p T_v^q T_u^r]P_I F_L$（只对 $I$ 中的字母提取）等于 $A_{pqr}$ 在这些变量的零幂、零对数项。理由是 $-u_i\partial_{u_i}$ 在零幂上只微分 $T_i$，所有随 $u_i$ 消失的系数从此不能回流到零幂。此运算首先在其余变量充分小且一般的位置做，故上述同一留数矩阵适用。由 [联合展开](transfer.md) 的唯一性和全纯性，所得函数恒等式扩展到其余变量的割域。不需要把正原点支一路逐字母代到 $u+v>1$ 的区域。

对称性允许将最大指数取在 $w$。需要的行满足 $d=2L-p-q-r\in[0,3]$ 且 $d\le3-\mathbf1_{q>0}$。因此六、七、八圈所需的行在开头分别至少有 1、3、5 步相同的 $D_w$。七圈只需按每个末字母的符号乘三次并求和。八圈从最末项向前逐层添加一个字母，按给定的 3、33、127、392、1110 条末项关系化简，最后代入 384 个独立函数。其它层的加法常数不进入这些行。

## 3　有限精确结果

令 $m=\lfloor p/2\rfloor,\ n=\lfloor q/2\rfloor,\ h=\lfloor r/2\rfloor$，
$c=4^{-m-n-h}/(m!n!h!)$。下列结果由 [residue.py](residue.py) 在第一套基的 $2\le L\le5$ 和第二套的 $2\le L\le8$ 上分别用有理数逐行核对，[运行记录](residue.json) 给出分类数目、完整行摘要和输入校验和。列表覆盖 90 和 287 行。

* $d=0$ 时
    $$
    A_{pqr}=c\,\mathbf1_{\text{三指数均偶}} . \tag{R0}
    $$
* $d=1$ 时，若三指数均奇，$A_{pqr}=0$。若只有对应 $i$ 的指数为奇，另两坐标为 $j,k$，按 $u,v,w$ 编号 $1,2,3$，则
    $$
    A_{pqr}=\frac c2 G_{1,i}=-\frac c4(B_{1,j}+B_{1,k})=\frac c2 T_i . \tag{R1}
    $$
* $d=2$ 时，三指数均偶或恰有两个奇数。后一情形以 $i\in\{1,2,3\}$ 标记偶指数坐标，$1,2,3$ 依次为 $u,v,w$，记 $J_i=\{1,\ldots,6\}\setminus\{4-i\}$。两种情形分别给出
    $$
    \begin{aligned}
    A_{pqr}
    &=-\frac c2 [(r+1)G_{2,2}+(q+1)G_{2,4}+(p+1)G_{2,6}]\\
    &=-\frac c4 [(r+1)B_{2,5}+(q+1)B_{2,4}+(p+1)B_{2,6}],\qquad\text{全偶},\\[2mm]
    A_{pqr}
    &=-\frac c4 [G_{2,2i-1}+G_{2,2}+G_{2,4}+G_{2,6}]
    =-\frac c8 \sum_{j\in J_i}B_{2,j},\qquad\text{两奇}.
    \end{aligned}\tag{R2}
    $$
* $d=3$ 时 $p=2L-3,\ q=r=0$，有
    $$
    \begin{aligned}
    A_{p00}
    &=\frac c4 [G_{3,9}+2(L-1)G_{3,12}+G_{3,13}]\\
    &=\frac c8 [B_{3,4}+B_{3,5}+2(L-1)B_{3,1}+O_{3,1}].
    \end{aligned}\tag{R3}
    $$

两套基的对应可在低权手算。$G_{1,i}=T_i$，$B_{1,1}=-\log a$ 及轮换。$G_{2,2},G_{2,4},G_{2,6}$ 依次为 $-f(u),-f(v),-f(w)$，$B_{2,5},B_{2,4},B_{2,6}$ 为相应二倍。还有

$$
\begin{aligned}
G_{2,1}&=2\zeta_2+\tfrac12[T_u^2+(T_v-T_w)^2]=(B_{2,1}+B_{2,2})/2,\\
G_{3,9}&=2\zeta_2T_w+T_w^3/6+T_w(T_u-T_v)^2/2=(B_{3,4}+B_{3,5})/2,\\
G_{3,12}&=-\operatorname{Li}_3(1-1/w)=B_{3,1}/2,\qquad
G_{3,13}=\sqrt\Delta\,\Phi=O_{3,1}/2 .
\end{aligned}
$$

前两行由 $B_{2,1}=2\zeta_2+\log^2 c_{\rm let}/2$、$B_{2,2}=2\zeta_2+\log^2 b/2$ 及两个 $B_3$ 分别是 $\log a,\log b$ 的三次原函数得到，这里 $c_{\rm let}=w/(uv)$，原函数为 $2\zeta_2 s+s^3/6$。这些等式都可直接对照权 1–3 的矩阵及角点值。最后一个 $G$ 的六边形识别见第一份作者数据头部。$O_{3,1}$ 的每个 $y_i$ 微分系数为 $G_{3,13}$ 的二倍，其余槽为零，角点值同为零。需要的多对数与积分的联系也可由 [直接证明 (4)–(5)](two-loop.md) 复核。具体地，1104.2787v1 式 (24) 的 $L_3$ 在固定 $t$ 时对 $m$ 求导得 $m^2\sinh t/[2(C+\cosh m)]$，在 $m=0$ 为零，故 $2L_3=\sinh t\,I(m,C)$。

## 4　消去模型，保留所有余量

下文 $b_0=1/4$。投影中的常数指所选变量零幂零对数项，未选变量仍完整保留。$f(w)=T_w^2/2+\zeta_2+O(w(1+T_w))$。$G_{3,12}$ 的常数为零，这可从
$\operatorname{Li}_3(-s)-\operatorname{Li}_3(-1/s)=-\log^3(s)/6-\zeta_2\log s$（$s>0$，求导后在 1 定常数）看出。

**一变量**　置 $b=[f(u)+f(v)+\zeta_2]/2$，则 $P_{\{w\}}P_1=b_0 T_w^2+b$。用 $L=2$ 的 (R0)–(R3) 并减去 $P_1^2/2$ 得

$$
P_{\{w\}}H=\tfrac14\zeta_2 T_w^2+D(u,v)T_w+\text{常数},\qquad
D(u,v)=\tfrac14\,\operatorname{fp}_{w=0}G_{3,13}.
\tag{C}
$$

这里 $\operatorname{fp}$ 是零幂零对数项，先在 $u,v$ 充分小时用 $\sqrt\Delta\to+1$ 的分支取出，再把结果作为 $u,v$ 的函数唯一延拓。也可不依赖二圈表，直接从 [梯度 (6)](two-loop.md) 读取 (C)。若 $\Phi=A T_w+B+o(1)$，则 $A=\int da\,db/N$，
$(1-u-v)A=T_uT_v+\operatorname{Li}_2(1-u)+\operatorname{Li}_2(1-v)-\zeta_2$。此式见下方的积分核验。代入 (6) 中的 $4\partial_{T_w}E$ 并用三对数倒易式即得 (C)。

一般 $L$ 下，按 $2L,2L-1,2L-2,2L-3$ 递减，$P_{\{w\}}F_L$ 的四个系数依次为

$$
\frac{b_0^L}{L!},\quad 0,\quad
\frac{b_0^{L-1}b}{(L-1)!}+\frac{b_0^{L-2}\zeta_2}{4(L-2)!},
\quad \frac{b_0^{L-2}D(u,v)}{(L-2)!}.
$$

正是 $M_L$ 的四个系数。这证明了一变量的 (B)。

**两变量**　置 $S_2=T_v^2+T_w^2,\ b'=f(u)/2+\zeta_2$，有 $P_{\{v,w\}}P_1=b_0 S_2+b'$。由 $L=2$ 的 (R2) 得 $P_{\{v,w\}}H$ 的最高二次部分为

$$
\tfrac14\zeta_2 S_2+\tfrac14\operatorname{Li}_2(1-u)T_vT_w .
$$

其中奇奇项用 $G_{2,1}$ 在 $v,w$ 的常数 $2\zeta_2+T_u^2/2$。对一般 $L$，(R0) 和 (R1) 给出 $P_{\{v,w\}}F_L$ 的 $2L$ 次部分 $(b_0 S_2)^L/L!$ 和 $2L-1$ 次部分零。(R2) 的偶偶项在取常数后为 $c[f(u)/2+L\zeta_2]$，奇奇项为 $c\operatorname{Li}_2(1-u)/4$，合成

$$
\frac{(b_0S_2)^{L-1}b'}{(L-1)!}
+\frac{(b_0 S_2)^{L-2}}{(L-2)!}
\left[\tfrac14\zeta_2 S_2+\tfrac14\operatorname{Li}_2(1-u)T_vT_w\right].
$$

三个齐次部分同样与 $M_L$ 一致。

**三变量**　(R0)–(R1) 给出 $2L$ 次部分为 $[b_0(T_u^2+T_v^2+T_w^2)]^L/L!$，且无 $2L-1$ 次部分。令 $S=T_u^2+T_v^2+T_w^2$，$Z=T_uT_v+T_vT_w+T_wT_u$。三变量投影下 (R2) 给出的全偶系数为 $c(L+1/2)\zeta_2$，两奇系数为 $c\zeta_2/4$。因此整个 $2L-2$ 次部分是

$$
\frac{(b_0 S)^{L-1}}{(L-1)!}\frac{3\zeta_2}{2}
+\frac{(b_0 S)^{L-2}}{(L-2)!}\frac{\zeta_2}{4}(S+Z).
$$

取 $L=2$ 可知 $H$ 的三变量投影最高二次部分为 $\zeta_2(S+Z)/4$。故上述三个最高次数与 $M_L$ 对上，三变量余量次数至多 $2L-3$。这证明 (B) 的最后一项。所有投影中的低次项仍然保留，未要求它们为正。

**积分核验**　对 $A=\int da\,db/N$，先用 [Wilson 圈换元](wilson.md) 或 $X=a/(1-a),Y'=b/(1-b)$，得 $A=\int dX\,dY'/[(1+X)(1+Y')(1+uX+vY')]$。对 $Y'$ 积分，再令 $s=1+uX$，得
$A=\int_1^\infty \log(s/v)\,ds/[(s-1+u)(s-v)]$。乘 $d=1-u-v$，作部分分式后对 $u$ 求导，得到

$$
\partial_u(dA)=-\int_1^\infty \frac{\log(s/v)}{(s-1+u)^2}\,ds
=\frac{\log v}{u}+\frac{\log u}{1-u}.
$$

这是上述 $T_uT_v+\operatorname{Li}_2(1-u)+\operatorname{Li}_2(1-v)-\zeta_2$ 的导数。在 $u=1-v,\ 0<v<1$ 两边同为零。因而 (C) 中的核验成立。

## 5　复现

[脚本](residue.py) 只读有理多项式和显式线性关系，没有调用 Mathematica 或 Maple 执行作者代码。可把下面的三个文件按原名放入同一 `<source>` 目录，也可对后两项直接用原名 ZIP。程序在解析前校验解压后字节的 SHA-256。没有把外部大文件加入仓库。

| 原始数据 | 下载校验 |
| --- | --- |
| [hexagon_coproducts_5loops.m](https://s3df.slac.stanford.edu/people/lance/Steinmann/hexagon_coproducts_5loops.m) | `337fa11cb69400d82eafcd3318086198e6da4b151fdfcf7eb90e6aa6e1454b72`，也可使用本机原稿保留文件 |
| [SixGluonAmpsAndCops.zip](https://s3df.slac.stanford.edu/people/lance/Cosmic/SixGluonAmpsAndCops.zip) | ZIP 为 `00c26ece7c1301048ff8121217754024313528549311a10774180377db7d1d00` |
| [MHV8quintuples.zip](https://s3df.slac.stanford.edu/people/lance/Cosmic/MHV8/MHV8quintuples.zip) | ZIP 为 `2598d7c1baf006cc0ac5ceddd3a4d53b0e7a0a25eee6db80f1212ef625a682f2` |

在本尝试目录执行 `uv run --no-project python -B residue.py --source <source>`，标准输出应等于 `residue.json`。只查至五圈可执行 `uv run --no-project python -B residue.py --steinmann-only`。程序逐权读入稀疏矩阵，按公共分母用整数作行乘，然后约分。每个请求的整行及其所有应为零的坐标均与 (R0)–(R3) 比较。摘要只作输出指纹，复现时重新计算等式。
