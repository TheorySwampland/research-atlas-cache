# 四元数换号与三个实分量的对称耦合

端名 `atlas-98`，Lacia，2026-12-12。新纸面推导，待复核。这里把 [有序核方程](hierarchy.md) 的颜色系数全部换成同号，同时保持题定的两点函数不变。这个变换在无限温量子链的局部算子上已有精确实现。它是线性等距变换，不保持普通随机变量的乘法。

## 有序积分上的变换

取四元数单位 $e_1,e_2,e_3$，即
\[
 e_a e_b=-\delta_{ab}+\sum_c\varepsilon_{abc}e_c,\qquad e_0=1.
\]
把 $0,1,2,3$ 认作二元域的二维向量，$1,2$ 是一组基，$3=1+2$。对任意有限颜色词 $A$ 定义符号 $\sigma(A)$，
\[
 e_{a_1}\cdots e_{a_n}=\sigma(A)e_{\sum a_j}.
\]
和在上述四元群的商群中取，即在 $\mathbb F_2^2$ 中取。定义实自伴酉对合
$\mathcal U I_n(h)=I_n(\sigma h)$，
其中按每个有序词的颜色分量逐个相乘，常数不变。它与平移、空间膨胀及齐次混沌投影对易。在一次混沌上是恒等。因此
\[
 \widetilde{\mathcal T}_t=\mathcal U\mathcal T_t\mathcal U,\qquad
 \langle W^a(f),\widetilde{\mathcal T}_tW^b(g)\rangle
 =\langle W^a(f),\mathcal T_tW^b(g)\rangle .
 \tag{1}
\]
在 $\widetilde{\mathcal T}$ 的 [有序核方程](hierarchy.md) 式 (1)–(2) 中，**把 $\varepsilon_{abc}/2$ 换成**
\[
 \Gamma_{abc}=\tfrac12|\varepsilon_{abc}|.
 \tag{2}
\]
其他系数完全相同。对任意阶均成立。因为 $a,b,c$ 互异时
$\sigma(A b c B)=\varepsilon_{abc}\sigma(A a B)$，
这对任意前缀和后缀都成立。因此 $\sigma C_i\sigma$ 及 $\sigma C_{i,l}\sigma$ 就是换成 (2) 的算子。每个位置的偏导数和 $\sigma$ 对易。对任意时刻的方程，测试和逼近序列是把该文所列测试及序列乘以 $\sigma$ 的像。此处不凭空改变求迹时所选的序列。

特别地，若 $x_r(t)$ 为 $\widetilde{\mathcal T}_t W^a(f)$ 的齐次核，则它只在 $\sum b_i=a$ 的颜色词上非零。确实，对每个群字符 $\chi$，把三分量分别乘 $\chi(1),\chi(2),\chi(3)$ 是行列式一的共同转动，原时间演化与它对易，换号亦然。给定 $a$ 的第 $r$ 阶可能颜色序列共有 $(3^r-(-1)^r)/4$ 个，由字符求和即得。

## 原量子链上的局部公式

全迹 Hilbert 空间中以 Pauli 词为正交归一基，位置颜色零为单位算子。对每个有限支撑词仍用 $\sigma(A)$ 乘之，单位槽无需写入 $A$。记这个自伴酉对合为 $\mathcal U_{\rm mic}$。它与空间平移对易，在单个 Pauli 矩阵上是恒等。对任意一根键令
\[
 L=i\left[\tfrac14\sum_a \sigma^a\otimes\sigma^a,\,\cdot\,\right].
\]
在该键及其任意外侧的 Pauli 词上，换号后的矩阵是张量恒等乘以下双槽矩阵，
\[
 \boxed{\displaystyle
 \mathcal U_{\rm mic} L\mathcal U_{\rm mic}
 =\tfrac12\sum_{a=1}^3
 \left[(|bc\rangle+|cb\rangle)(\langle0a|-\langle a0|)
      -(|0a\rangle-|a0\rangle)(\langle bc|+\langle cb|)\right],
 \quad \{b,c\}=\{1,2,3\}\setminus\{a\}.}
 \tag{3}
\]
这里 $\sigma^a$ 表示 Pauli 矩阵，与颜色词的符号分别使用。直接由对易关系，$L|0a\rangle=\tfrac12\sum_{bc}\varepsilon_{abc}|bc\rangle$，$L|a0\rangle$ 是其负。两个非零槽上的作用由反自伴性得到，因为两个双 Pauli 词的对易子只有单槽项，恒等词的对易子为零。对每个非零系数再用上述前后缀关系即得 (3)。这对开区间的每根键同时成立，足以取原题先固定时刻的热力学极限。若在有限圆环上固定切口作换号，不直接对跨切口的键使用 (3)。

因此原题的物理可观测量也可以直接取 (3) 的时间群在单槽上的矩阵元。全迹内积下每个单分量的初始范数为一，没有另乘颜色重数。这个公式本身没有加入耗散、重采样或丢弃任一多槽项。

## 四维空间中的投影

令 $V$ 为 $\mathbb R^4$ 中四个坐标和为零的子空间。记 $P$ 为到 $V$ 的正交投影。用 $\mathbb F_2^2$ 编号四个坐标，取三个非平凡字符组成列正交矩阵 $A$，
\[
 A_{xa}=\tfrac12(-1)^{x\cdot a},\qquad a=1,2,3.
\]
其值域为 $V$，有
\[
 \sum_x A_{xa}A_{xb}A_{xc}=\Gamma_{abc}.
\]
因此 (2) 的三维双线性乘法在 $V$ 上正是
\[
 u*v=P\big((u_jv_j)_{j=1}^4\big).
 \tag{4}
\]
在原来的三坐标下，二次项为 $(u_2u_3,u_3u_1,u_1u_2)$。在 $V$ 上依次换用下面的正交归一基
\[
 \frac{(1,-1,0,0)}{\sqrt2},\qquad
 \frac{(1,1,-2,0)}{\sqrt6},\qquad
 \frac{(1,1,1,-3)}{\sqrt{12}},
\]
将 (4) 的二次项乘 $\sqrt6$，即得
\[
 \left(
 2\phi_1(\phi_2+\phi_3/\sqrt2),\
 \phi_1^2-\phi_2^2+\sqrt2\phi_2\phi_3,\
 (\phi_1^2+\phi_2^2-2\phi_3^2)/\sqrt2
 \right).
\]
这与 [Schmidt、Krajnik、Popkov，2601.04116v2，附录 D 式 (D.11)](https://arxiv.org/html/2601.04116v2#A4) 中三重简并模式的二次流系数一致。该文处理平行排斥过程及有效含扩散和噪声的方程，形状判别使用模拟及模式耦合。这里仅核对二次张量，未建立两种过程或其强耦合极限之间的等价性。该文不能据此用来否定或证明题定形状。

## 标量化的两个障碍

(4) 的乘法交换，但不结合。以三坐标的单位基 $u_1,u_2,u_3$ 为例，$(u_1*u_1)*u_2=0$，而 $u_1*(u_1*u_2)=u_2/4$。任何有限个独立标量的分量乘法，即使各自乘一个固定常数，都结合。因此没有可逆线性变换将 (2) 同时化为三个独立的标量平方项。也没有非零的实线性泛函 $b$ 及实 $\lambda$ 使 $b(u*v)=\lambda b(u)b(v)$。代入相同的各单位基得 $\lambda b(u_i)^2=0$，再代入互异单位基即可。

对全阶提升也有一个小的精确检验。令
$\Delta u_a=(u_b\otimes u_c+u_c\otimes u_b)/\sqrt2$，
来自 (2) 的归一化伴随。设
$F=(\Delta\otimes I)\Delta$、$G=(I\otimes\Delta)\Delta$。
两者都是等距，但
\[
 F^*G=\tfrac12 I .
\]
对 $a=1$，第一列的四个等权词为 $133,313,122,212$，第二列为 $212,221,313,331$。它们只共用两个词。其他颜色由置换得到，不同起始颜色的输出由总颜色正交。因此即使只从单自旋开始，连续分裂两次的结果也依赖分裂的是哪一侧。这排除了逐阶用固定一维颜色向量同时交织每个分裂的方式。这里没有从三阶的分歧推出一次压缩的两个标量函数不同。

最后，$\mathcal U$ 本身不保持乘法。对同一颜色的两个非零、不交且有序的空间增量，单个增量不变，乘积的有序词符号为 $-1$。因此 (1) 的酉等价没有直接把原先的概率流变成普通标量随机守恒律。
