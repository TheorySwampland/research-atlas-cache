# 真实长度低带的跨切线有限自旋逼近

ising-max-03，Lacia。2026-12-12 UTC。沿用[筛选传递 (1)–(2)](transfer.md)的模型、记号及全部候选前提。按 12 [有限自旋交 (1)–(7)][finite]（Git blob `bb8b5d8b90b8`）的同轴比较，在极限切线改变一份辅助长度。末节用[单轴乘积 (1)–(3)](../shell/product.md)（`29b5db0c`）。

## 两种一致性

正质量内部空间中写
$$
       L_X(r)=\mathbf1_{\Lambda_X\le r},\qquad
       P_X(r,j)=\operatorname{Proj}
          \big(\operatorname{ran}L_X(r)\cap
                          \operatorname{ran}\mathbf1_{|S_X|\le j}\big).
$$
$X_i\to X,\ r_i\to r>0,\ j_i\to\infty$ 时，对每个内部强列 $w_i\to w$ 均有
$$
              \boxed{\qquad P_{X_i}(r_i,j_i)w_i
                           \longrightarrow L_X(r)w
                       \quad\text{内部强收敛。}\qquad}              \tag{1}
$$
另有算子范数版。记 $J=MS$，$T,K<\infty$ 固定，$0<r_0<r_1<\infty$，则
$$
        \boxed{\quad
          \lim_{j\to\infty}
           \sup_{X,\,r\in[r_0,r_1]}
             \|\mathbf1_{M\le T,\,|J|\le K}
                         (L_X(r)-P_X(r,j))\|=0 .
          \quad}                                                     \tag{2}
$$
上确界取题定模型的实际切线，也可各自限制至翻号奇或偶。只要求有界质量及质量乘自旋，普通自旋在小质量处可以任意大。由取伴随，同样可将两个截断的次序对调。

## 目标空间上的谱族

固定任一收敛切线列和自由超滤子。在**目标**内部空间中定义 $\mathcal D_s$ 为以下向量的闭包。它有沿此滤子的内部强代表，每项真长度至多 $s$ 且有某个与 $i$ 无关的有限静止自旋上界。向量相加时取上界较大者。于是 $\mathcal D_s$ 是递增闭线性空间，保持楔内部共轭 $\mathfrak j$，并有
$$
         \mathcal D_s\subset\operatorname{ran}L_X(s),\qquad
              \cos(tM)\mathcal D_s\subset\mathcal D_{s+|t|}.
                                                                    \tag{3}
$$
分别由[筛选传递首节](transfer.md#强副本的外变量)与逐项余弦传播得到。定义 $\mathcal K_*=\overline{\bigcup_s\mathcal D_s}$。它约化 $M$。

每个 $v\in\mathscr B^\circ$ 的全部固定总角、固定 Laurent 系数 $w_{\epsilon,l',q}$，乘 12 稿允许的任意半径 $s$ 的 Gevrey 质量窗后都在 $\mathcal D_s$。事实上由[筛选传递 (2)](transfer.md#有限阶系数在变动切线上的传递)每个固定筛阶截断已有符合定义的代表，再在目标空间按 12 [Casimir (4)–(5)][sieve] 送筛阶无穷。这第二步不需要对 $i$ 一致的级数余项。照有限自旋稿 (2) 前的系数复原，每枚 $v\in\mathscr B^\circ$ 均在 $\mathcal H_e\otimes\mathcal K_*$。具体先在正紧质量段撤去质量窗，该段的系数在 $\mathcal K_*$，以质量标量乘子求和仍在其中。固定总角的实壳绝对展开及各总角正交和还原 $v$。由[筛选传递 (1)](transfer.md#可强逼近的共同带)，$\mathscr B^\circ$ 稠密，故 $\mathcal K_*=\mathcal K_X$。

取自伴长度 $\Lambda_*$ 的右连续低带为 $\bigcap_{\epsilon>0}\mathcal D_{s+\epsilon}$，令
$Q_*=b(Y^2+\Lambda_*^2)$。由 (3)，$\Lambda_*$ 满足有限自旋稿 (2)，并且上段已给出该稿 (3) **逐个系数**所用的全部支撑。于是对 $v\in\mathscr B^\circ$、同一反向波 $v^\natural$，该稿 (3) 的两份单向 Tomita 图仍成立。为标明调用范围，这里只在目标切线上用该稿的虚拟楔和半圈。质量余弦传播只用 (3)，外 $Y$ 与内部 $\Lambda_*$ 强对易。每个固定系数先以宽 $h$ 的质量窗置于 $\Lambda_*\le h$。该稿 (5) 的复热估计、放回横频和纵动量正则化的闭图步骤以及恢复全级数的上盖只用这些支撑和目标切线上的全角公式。故可直接用该稿 (6) 在 $\mathscr B^\circ$ 上得到 $q_v^*(n)\le d(v)^2$。此处 $q_v^*(n)$ 为 $Q_*$ 的上谱端，$d(v)$ 为同一反向波的能量增长率。没有把辅助长度推广为实际的多方向协变量。

$\mathscr B^\circ$ 对固定推进封闭。故对其元素再用该稿 (7) 之前沿同轴推进取极限，得 $q_v^*(n)\le q_v(n)$，右边用真实 $Q_n$。由[筛选传递 (1)](transfer.md#可强逼近的共同带) 得 $\mathbf1_{Q_n\le l}\le\mathbf1_{Q_*\le l}$。反向由 (3) 的包含及 $b,Y$ 的联合谱积分。按 $b>0$ 的外分解得 $\Lambda_*=\Lambda_X$。所以
$$
          \operatorname{ran} L_X(s)
                   =\overline{\bigcup_{u<s}\mathcal D_u}
                    \qquad(s>0),                                   \tag{4}
$$
用到了真长度无正原子。在此过程中并未把 $X_i$ 上一份固定有限自旋交投影的极限认作 $X$ 上相同阶数的交投影。

## 从逼近转为强收敛

若 $w\in\operatorname{ran}L_X(r)$，按 (4) 在 $\mathcal D_u$、$u<r$ 内以规定的强代表逼近，固定精度后 $j_i$ 最终大于所需上界，$r_i>u$。由强列的距离传递得
$\|(1-P_{X_i}(r_i,j_i))w_i\|\to0$。若 $w\perp\operatorname{ran}L_X(r)$，只用 $P_{X_i}(r_i,j_i)\le L_{X_i}(r_i)$ 即可。因为 $L_{X_i}(r_i)$ 在强列上收敛到 $L_X(r)$，在正门槛无原子处以连续函数夹取。分解 $w_i$ 得 (1)。此论证可在任意坏子列上再取自由超滤子，故适用于普通极限。

若 (2) 失败，选坏列使 $X_i\to X,\ r_i\to r$，取
$$
   u_i=(L_{X_i}(r_i)-P_{X_i}(r_i,j_i))v_i,\qquad \|v_i\|\le1 .
$$
则 $\Lambda_i\le r_1$ 于 $u_i$，由 (1) 它在内部强副本上弱零。给定固定外波，张量后的弱零由[外部偏内积传递](transfer.md#强副本的外变量)得到。按[投影乘积 (3)](../shell/product.md#内部低质量低角速率与真长度的乘积)，所取联合低带上的全部范数趋零，矛盾。没有用质量锐截断沿切线强连续。

[finite]: ../../20261212-ising-12-scale-flow/finite.md
[sieve]: ../../20261212-ising-12-scale-flow/casimir.md
