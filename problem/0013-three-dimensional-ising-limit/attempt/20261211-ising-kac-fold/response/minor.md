# 六站逆二点与单腿磁响应

本页为候选证明，含一项有限整数验证。借用 06 端的[同边微分估计 (2)–(4)][glue]及[五站稿 (1)][five]作对照。这里从缺边情形的条件均值出发，再对所有边同时推进。全程不取格极限。

## 结论与范围

取有限二体铁磁 Ising 图，键 $J_{ij}\ge0$ 有限，站自旋取 $\pm1$，实场权重为 $\exp(\sum_{i<j}J_{ij}\sigma_i\sigma_j+\sum_i h_i\sigma_i)$。记 $C_h$ 为截断二点，$D_h=C_h^{-1}$，$m_h=E_h\sigma$。则

$$
 \boxed{\qquad -(D_h)_{xy}\ \ge\ J_{xy}\quad(x\ne y)\qquad}       \tag{1}
$$

成立于下列范围。

* 零场，**全图**至多六站。
* 非负场，**全图**至多五站。此外 $D_hm_h\ge h$ 逐项成立。

第二条由把正场接到同一个零场鬼点得到。确实增广图的二点矩阵和逆矩阵分别为
$$
  \begin{pmatrix}1&m_h^{\mathsf T}\\ m_h&C_h+m_h m_h^{\mathsf T}\end{pmatrix},
 \qquad
  \begin{pmatrix}
  1+m_h^{\mathsf T}D_hm_h&-m_h^{\mathsf T}D_h\\
      -D_hm_h&D_h
  \end{pmatrix}.
$$
少站情形可补孤站。06 端的[五站结论][five]允许任意隐藏站。这里并未达到任意六枚**可见**站的结论。六站块可作为[两端粘接][glue]的输入。

## 缺边时的行列式

先给出一般 $m+2$ 站的恒等式，$m\ge2$。固定 $x,y$ 间无边，余站为 $S=\{1,\ldots,m\}$，记 $a_i=J_{xi}$、$b_i=J_{yi}$。用 $s_1=1$ 代表整体翻号的一对状态，记代表集为 $\Omega$。给定 $S$ 的条件下，$\sigma_x,\sigma_y$ 独立，均值分别为 $\tanh(a\cdot s),\tanh(b\cdot s)$。令
$$
 w(s)=e^{\sum_{i<j\in S}J_{ij}s_i s_j}\cosh(a\cdot s)\cosh(b\cdot s),
 \qquad W=\sum_{s\in\Omega}w(s).
$$
由于所有二点积均为翻号偶量，零场二点 $G=C_0$ 有
$$
 \det G_{(S,x),(S,y)}
 =W^{-m-1}\!\sum_{\substack{A\subset\Omega\\ |A|=m+1}}
 \exp\left(\sum_{i<j\in S}J_{ij}\sum_{s\in A}s_i s_j\right)
 F_A(a)\,F_A(b),                                                   \tag{2}
$$
其中 $F_A(a)$ 为各行是 $(s^{\mathsf T}\cosh(a\cdot s),\,\sinh(a\cdot s))$ 的方阵行列式。两份行列式中 $A$ 采用同一顺序。证明是将子矩阵写成两表 $(s,\tanh(a\cdot s))$ 与 $(s,\tanh(b\cdot s))$ 的加权交叉积，按 Cauchy–Binet 展开，每份双曲余弦系数乘进对应行。

左端等于 $-(D_0)_{xy}\det G$，故只要右端非负。记 $S_A$ 为行是 $s^{\mathsf T}$ 的 $(m+1)\times m$ 矩阵。令 $v_e=e^{2J_e}-1$。沿末列多线性展开，
$$
 2^{m+1} F_A(a)=\sum_{\epsilon\in\{\pm1\}^{m+1}}
        \det[S_A,\epsilon]\exp(a\cdot S_A^{\mathsf T}\epsilon).
$$
只取 $S_A$ 满列秩的 $A$，只保留行列式非零的 $\epsilon$。此时 $S_A$ 中两列及任一列与 $\epsilon$ 的内积均在
$\{-(m-1),-(m-3),\ldots,m-1\}$ 中，因为没有两列相同或互反。于是从 (2) 提取共同正因子
$$
     W^{-m-1} 2^{-2(m+1)}\prod_{e\ne xy} e^{-(m-1)J_e}
$$
后得到每个变量次数至多 $m-1$ 的整数多项式。定义
$$
  U_A(\alpha)=\sum_{\epsilon}\det[S_A,\epsilon]
       \prod_i \binom{(m-1+(S_A^{\mathsf T}\epsilon)_i)/2}{\alpha_i},
 \qquad
  V_A(\delta)=\prod_{i<j\in S}
       \binom{(m-1+\sum_{s\in A}s_i s_j)/2}{\delta_{ij}} ,
$$
其中 $\epsilon$ 只取上述保留项。则原多项式在 $x$ 邻边次数 $\alpha$、$y$ 邻边次数 $\beta$、内部边次数 $\delta$ 上的系数为
$$
               \sum_A U_A(\alpha)U_A(\beta)V_A(\delta).             \tag{3}
$$

## 六站的整数证书

$m=4$ 时，对 (3) 枚举所有次数。程序见[纯整数验证](certificate.py)，使用 Python 标准库。命令为 `uv run --no-project python -B certificate.py`。枚举 $\binom85=56$ 个 $A$、每个 $A$ 上全部 $32$ 个末列，按 Leibniz 公式计算余子式。向量 $U(\alpha)$ 只有 $158$ 种取值，$V(\delta)$ 只有 $1137$ 种。遍历所有无序的 $U$ 对及所有 $V$，共 $14\,281\,857$ 项，**每项非负**。

为说明整数核验的压缩，程序将各份 $V$ 依次作为同一基数 $B=2^{34}$ 的数位。由行数和最大绝对值，(3) 的模至多 $8\,455\,716\,864<B/2$。给每位加 $B/2$ 后均无跨位进借，故检查所有位置的最高位是否皆为一，即逐项检查 (3) 非负。全部使用任意精度整数。由 $v_e\ge0$ 得 (1) 的缺边情形。这里不声称 $F_A(a)F_A(b)$ 对每个 $A$ 都非负，也不声称直接用 $J_e$ 展开配分的余子式系数非负。

## 从缺边同时推进到任意直接键

这里证明一般的升级步骤。对固定站数 $n$，设已知**每一张**图在每一对无边站上均有 $-(D_0)_{xy}\ge0$。由此推出 (1) 的零场版。下文省略下标零。只在固定紧键盒 $0\le J_e\le M$ 上工作，常数可依赖 $M,n$。

对某一边 $xy$，固定其它键，令 $s=G_{xy}$。将 $x,y$ 作两端，余站 $S$ 对两端的条件均值为 $p\sigma_x+q\sigma_y$，$p,q$ 逐项非负且不随该边强度改变。令 $R$ 为余站扣去此预测后的协方差矩阵。按[两端粘接 (2)–(4)][glue]的分块与四标比较，
$$
 \begin{aligned}
  -(D)_{xy}&=s/(1-s^2)-F,\qquad F=p^{\mathsf T}R^{-1}q,\\
  \alpha&=R^{-1}p=-D_{Sx},\qquad
  \gamma=R^{-1}q=-D_{Sy},\\
  F'&=-\alpha^{\mathsf T}R'\gamma,\qquad
  -R'_{ij}\le2q_i p_j .                                           \tag{4}
 \end{aligned}
$$
撇指对 $s$ 求导，$ds/dJ_{xy}=1-s^2$。前三式只用分块，末式由 $\operatorname{Cov}(\sigma_x\sigma_y,\sigma_i\sigma_j)\ge |G_{xi}G_{yj}-G_{xj}G_{yi}|$ 得出。后一个绝对值不等式可用两份副本逐站给定乘积符号后，对有非零 $\sigma_i+\tau_i$ 与 $\sigma_i-\tau_i$ 的两个域分别用零场 GKS，再将两种配对相加及相减，见[06 端两站证明][marker]。

不能在此直接假定 $\alpha,\gamma\ge0$。置 $e(J)=\max_{a\ne b}(J_{ab}+D_{ab})_+$，则两向量负部均逐项至多 $e(J)$。所有矩阵及参数在紧盒上一致有界，$s$ 一致小于一。由 (4)，
$$
              F'\le 2F^2+C e(J),\qquad
           -C e(J)\le F\le s/(1-s^2)+e(J).
$$
首式把 $\alpha,\gamma$ 的负部删去再恢复，使用 $\alpha^{\mathsf T}q=p^{\mathsf T}\gamma=F$。因而
$$
     \frac{\partial}{\partial J_{xy}}(-D_{xy})
         \ge \frac{1+s^2}{1-s^2}-2(1-s^2)F^2-C e(J)
         \ge 1-C' e(J).                                            \tag{5}
$$
写 $E(t)=\sup_{\sum_e J_e\le t}e(J)$，上确界仍限于紧盒。把 $J_{xy}$ 从零升至现值，缺边假设及 (5) 给 $E(t)\le C'\int_0^t E(r)\,dr$。故 $E=0$，完成升级及六站 (1)。

## 响应的一腿乘上逆矩阵

沿[06 端的等价证明 (1)–(5)][equiv]可得到下列站数。对至多五站的零场图，
$$
     \sum_j (D_0)_{ij}[-\kappa_4(\sigma_j,\sigma_a,\sigma_b,\sigma_c)]
                                       \ge 0.                      \tag{6}
$$
当 $i\notin\{a,b,c\}$ 且三标互异时，添一枚站以等强度 $\epsilon>0$ 接这三站。新站给定原自旋的均值是三站和的正倍数减去三站积的严格正倍数。新站向原一次自旋张成空间投影的每一系数都非负，由 (1)。故三站积的投影在 $i$ 处系数非正。令 $\epsilon\to0$ 得 (6)。当 $i=a$ 时，把 $\sigma_a$ 对余站作一次回归，记系数为 $p_j\ge0$、余项为 $r$，则 (6) 左端为 $\sum_{j\ne a} p_j\operatorname{Cov}(\sigma_a\sigma_j,\sigma_b\sigma_c)/E r^2$，用 GKS。近三标重复直接展开即可。

对至多四站和任意非负实场，加鬼点后用 (6) 及本页首节分块，
$$
          -D_h\partial_{h_a}C_h\ge0,\qquad
          D_u C_h\ge I\quad (u\ge h\ge0)                           \tag{7}
$$
逐项成立。第一项也表示每个截断二点对任一磁化坐标的偏导非正，此时其余磁化坐标保持不变。第二项沿 $h+t(u-h)$ 积分，记 $D(t)$ 为该场的逆协方差，$\frac d{dt}(D(t)C_h)=(-D(t)C'(t))(D(t)C_h)$，系数矩阵逐项非负。这个顺序没有直接给出 $D_h C_u\le I$。

## 检验边界

零场六站的 (1) 可无损地经 Schur 补传到该图的任意可见子表。对**任意**大图，(2)–(3) 仍成立，但程序只验证 $m=4$。图中存在隐藏站时，去掉它们通常产生多体作用，不能直接把 $\Omega$ 换成可见站代表集并保留 (2)。本结论尚不足以给出原格两种格距的响应序。

[glue]: ../../20261211-c4-06-exterior-response/inverse/glue.md
[five]: ../../20261211-c4-06-exterior-response/inverse/five.md
[marker]: ../../20261211-c4-06-exterior-response/marker.md
[equiv]: ../../20261211-c4-06-exterior-response/inverse/equivalence.md
