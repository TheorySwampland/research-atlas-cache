# Klein 四群格扩张的临界投影

本次推导，待独立复核。设 $L$ 是秩 $24n$ 的正定偶幺模格，$V=V_L$，$G\cong C_2^2$ 忠实作用于 $V$ 且保持格的 Heisenberg 空间。允许在格上作用不忠实，允许移动和不动方向上的任意提升相位。设 $X$ 是 $V^G$ 的同共形全纯横截扩张，沿用[子群特征标定理](orbifold-character.md)的定义和假设。

**结论。** $2\mid D_X=\dim X_n$。结合[逐素数归约](orbifold-local.md)中的三进结论，得到 $6\mid D_X$，故覆盖全部偶 $n$。这里不假定任何非单位元在格上无不动向量。下文的混合迹估计和三个尖点的同余也用于[模四论证](klein.md)。

记 $F(g,h)$ 为该定理的同一套相容特征标，$\mathrm{CT}$ 指常数项。$g$ 在 Heisenberg 空间上的限制记为 $\bar g$。这是格等距，因为它置换格 VOA 中 Heisenberg 最高线，并输送它们的电荷。所有非平凡扭模的最低权为正，可由[移位格扭模公式，第 2.2 节](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf)看出。非平凡格等距有正振子平移，非平凡纯相位的动量陪集不含零。可解群情形的不动代数正则性和正性条件亦见[格群扩张证明](free-lattice.md)。

## 共同不动格

令 $K=L^G$，$r=\operatorname{rk}K$，把 $K^*$ 放在 $K$ 的有理张成空间内。$G$ 在每个 $e^u$ 上的作用是一个符号特征，$u\in K$。由格场的首项，乘法给出同态 $K\to G^\vee$，记核为 $\Lambda$。于是
\[
 2K\subseteq\Lambda,\qquad [K:\Lambda]\le4,\qquad V_\Lambda\subseteq V^G.
\]
还有更强的包含
\[
 \boxed{\,4K^*=\left(\sum_{g\in G}\bar g\right)L\subseteq\Lambda.\,}\tag{1}
\]
等号来自 $K$ 本原以及 $L$ 幺模，故 $L$ 在 $K_{\mathbb Q}$ 上的正交投影为 $K^*$。为证包含，取生成对 $g,h$，令 $x\in L$。在格的扭群代数中考虑
\[
 e^x\cdot g(e^x)\cdot h(e^x)\cdot gh(e^x).
\]
它是轨道和所对应的格态的非零倍数。群保持这里的乘法，因为保持每一格场乘积最低次幂的系数。$g$ 交换两个对，每对交换符号相同，均为 $(-1)^{(x,\bar g x)}$。故此积被 $g$ 固定。对每个非单位元均可如此排列，证明 (1)，包括轨道变短的情形。

由[格 VOA 正则性](https://arxiv.org/pdf/q-alg/9508018)和格模的电荷公式，$\Lambda$ 中的电流在 $X$ 上有半单整电荷。由[电流迹公式](index.md)极化及相反权等重，
\[
 24\mid (u,v) D_X\quad (u,v\in\Lambda).\tag{2}
\]
若 $D_X$ 奇，则 $(\Lambda,\Lambda)\subseteq8\mathbb Z$，和 (1) 合用得到 $\Lambda\subseteq2K$。所以
\[
 D_X\text{ 奇}\quad\Longrightarrow\quad \Lambda=2K,\quad r\le2.\tag{3}
\]
这里仅用 $\det K\le4^r$ 会剩下 $r\le4$，不能给出下文秩二十四处所需的同一估计。

## 混合迹的二进因子

对 $1\ne g\in G$，令
\[
 K_g=L^{\bar g},\quad M_g=L\cap\ker(\bar g+1),\quad
 m_g=\operatorname{rk}M_g,\quad
 2^{a_g}=\det K_g=\det M_g,\quad d_g=(m_g-a_g)/2 .
\]
同一投影论证给 $2K_g^*\subseteq K_g$ 和 $2M_g^*\subseteq M_g$。两个判别群同阶，因为投影将 $L/(K_g\perp M_g)$ 同构到任一判别群，故 $a_g\le\min(m_g,24n-m_g)$。记
\[
 R_g=M_g/2M_g^* .
\]
这是一个维数 $2d_g$ 的二元向量空间，配对取 $(u,v)\bmod2$，非退化且交替，特别 $d_g$ 是非负整数。

取 $h\notin\langle g\rangle$。在 $V(g)$ 的任一环境分次 $B$ 上，取实现 $h$ 的算子 $J$，规范化到 $J^2=1$。这样的算子来自唯一不可约 $g$ 扭模的同构，平方是标量。则有
\[
 2^{d_g}\mid\dim B,\qquad
 2^{\lceil b_g/2\rceil}\mid\operatorname{Tr}_B J,
 \qquad b_g=\dim_{\mathbb F_2}R_g^{\bar h}\ge d_g.\tag{4}
\]
最后一个不等式由 $(1-\bar h)^2=0$ 得到。此处 $h$ 换成 $gh$ 不改变 $b_g$。

为证明 (4)，只把扭场限制到 $V_{M_g}$，从而避免要求某个共同的标准提升。$g$ 在该子代数上是负号的提升，和标准负号提升相差一个格特征。取特征的平方根共轭即可化为标准提升。用 [Bakalov–Kac 引理 4.1–4.3 和式 (4.42)–(4.44)](https://arxiv.org/pdf/math/0402315#page=10)，对 $u\in M_g$ 在扭模上有
\[
 Y^g(e^u,z)=z^{-(u,u)/2}U_u E_u(z),\qquad
 U_u U_v\in\mathbb C^\times U_{u+v},\qquad
 U_u U_v=(-1)^{(u,v)}U_v U_u .
\]
这里 $E_u(z)$ 是只含半整数 Heisenberg 振子的正规序指数。负号扭场的等变性又给 $U_{-u}\in\mathbb C^\times U_u$，故 $U_{2u}$ 为非零标量。各 $U_u$ 可逆并保持环境分次，后一点也可由场首因子与 $e^u$ 的环境权比较得到。$J$ 共轭把 $U_u$ 送到 $U_{\bar h u}$ 的非零倍数，因其按格等距变换振子。以上恒等式只用限制后的扭场公理，亦可直接取文中定义 $U_u$ 的式子。无须 $V_{M_g}$ 的共形向量等于环境共形向量。

因此 $B$ 上有 $M_g/2M_g$ 的扭群代数作用。其中心由交换子根基 $2M_g^*/2M_g$ 的基元张成。中心基元的平方是非零标量，故可以按共同本征值分解。固定任一出现的中心特征后，代数是阶数 $2^{2d_g}$ 的非退化扭群代数，即一个 $2^{d_g}$ 阶全矩阵代数。具体地，取 $R_g$ 的辛基，提升对应的生成元并缩放到平方一，每对反交换而不同对交换，恰给出 $d_g$ 份二阶矩阵代数的张量积。得到维数断言。

$J$ 交换的两个中心块合迹为零。对被保持的块写成 $T\otimes U$，其中 $T$ 为上述矩阵代数的标准模。$J$ 诱导的矩阵代数自同构为内自同构，故 $J=A\otimes B_0$，可缩放到 $A^2=B_0^2=1$。在 $\operatorname{End} T$ 中各个 $U_u$ 所在的直线按 $R_g$ 编号，选每条线一个基元。$\operatorname{Ad} A$ 置换这些直线，固定标签上的符号由乘法构成 $R_g^{\bar h}$ 的一个特征。因此
\[
 (\operatorname{Tr}A)^2=\operatorname{Tr}(\operatorname{Ad}A)\in\{0,2^{b_g}\}.
\]
因 $A$ 为对合，迹是整数。故 $b_g$ 奇时只有零迹，偶时迹被 $2^{b_g/2}$ 整除。再乘 $\operatorname{Tr}B_0$ 并求和即得 (4)。

下面将 (4) 应用于 $F(g,h)$，这一步还须核对标号。由[子群特征标定理式 (5)](orbifold-character.md#同时构造子群扩张)和[循环标号](https://arxiv.org/html/1507.08142v3#S5)，$V(g)_{\mathbb Z}$ 限制到 $V^G$ 后正是 $M^G_{g,\chi}$ 中 $\chi(g)=1$ 的两项，各一次。确切地说，循环子群模型的非平凡磁荷、平凡电荷是唯一的非电且整权的简单模。$J$ 在两项上分别是标量，且符号相反。否则 $J$ 在整个 $V(g)_{\mathbb Z}$ 上为标量，遂由 $V^{\langle g\rangle}$ 的简单性及在此非零模上的忠实性迫使 $h$ 逐点固定 $V^{\langle g\rangle}$，与电模分解矛盾。于是
\[
 c_g:=\mathrm{CT}\,F(g,h)=\mathrm{CT}\,F(g,gh)
     =\pm\operatorname{Tr}_{V(g)_n}J .\tag{5}
\]
这个符号无需指定，(4) 对两种选择都适用。

## 三个尖点的常数项

若 $f$ 为 $\Gamma(2)$ 的弱全纯权零模函数，三个尖点处展开均在 $\mathbb Z((t))$，$t=\exp(\pi i\tau)$，则三个常数项模八相同。取
\[
 \lambda=\frac{\vartheta_2(0,\tau)^4}{\vartheta_3(0,\tau)^4}
 =16t\prod_{j\ge1}\left(\frac{1+t^{2j}}{1+t^{2j-1}}\right)^8 .
\]
由 [theta 乘积](https://dlmf.nist.gov/20.5)及[变换律](https://dlmf.nist.gov/20.7)，$S,T$ 分别给出 $1-\lambda,\lambda/(\lambda-1)$，$STS$ 给出 $1/\lambda$。$\lambda$ 和 $1-\lambda$ 在上半平面都无零点和极点。$\Gamma(2)$ 的三个尖点可取 $1,S,STS$ 作用于无穷远，因为模二商群的右平移子群阶为二，指数为三。三个函数
\[
 16/\lambda,\qquad 16/(1-\lambda),\qquad 16\lambda
\]
各自在对应尖点有单极，统一展开为 $t^{-1}U(t)^8$，其中 $U\in1+t\mathbb Z[[t]]$。在其余尖点正则，展开整数且常数项为零或十六。因此可用它们正整数次幂的整数线性组合逐一减去 $f$ 的全部极部，剩下常数。对任意 $j>0$，
\[
 [t^j]U^{8j}=8[t^j](tU'/U)U^{8j}\in8\mathbb Z.
\]
这证明所述同余。

在 $G$ 的一个生成对上取 $f=F(g,h)$。由[相容变换式 (3)](orbifold-character.md)，它是上述模函数，因为 $S,T$ 在标签上的作用通过模二约化，所有展开皆为二群符号的整数和。三个尖点给出三个不同的首标签，故
\[
 c_g\equiv c_h\equiv c_{gh}\pmod8.\tag{6}
\]

## 排除奇数

记 $D=\dim V_n$，$t_g=\operatorname{Tr}_{V_n}g$，$u_g=\dim V(g)_n$。则
\[
 24\mid D,\qquad 8\mid u_g,\quad 8\mid t_g\qquad(g\ne1).\tag{7}
\]
第一项由幺模格的整电流迹得到。为核实后两项，用[临界扭迹同余](critical-sign.md) $u_g\equiv t_g\bmod24$。若 $4\mid D_g$，其中 $D_g$ 是相应二阶循环 orbifold 的临界维数，则 $2D_g=D+t_g+2u_g$ 给出 $8\mid u_g$。否则，$K_g$ 上的符号核格指数至多二，且由 (2) 的同样论证该核格的配对均为四的倍数。记 $r_g=\operatorname{rk}K_g$，遂有 $2r_g\le a_g+2\le r_g+2$。于是 $r_g\le2$，$d_g\ge12n-2$，由 (4) 的第一项仍有 $8\mid u_g$。代回 $2D_g\equiv3u_g\bmod24$ 得 $12\mid D_g$。这也重新证明了这里需要的循环情形。

由[相容平均](orbifold-character.md)，
\[
 4D_X=D+\sum_{g\ne1}(t_g+2u_g)+2\sum_{g\ne1}c_g.\tag{8}
\]
假定 $D_X$ 奇。由 (3)，$r\le2$。在格的有理表示中，每个非平凡特征恰在两个非单位元上为负，故
\[
 \sum_{g\ne1}m_g=2(24n-r).
\]
有某个 $g$ 满足 $m_g\ge16n-1$，于是 $d_g\ge m_g-12n\ge4n-1\ge3$。由 (4)–(6) 得全部 $c_g$ 均为四的倍数。因此 (7)–(8) 给出 $8\mid4D_X$，矛盾。
