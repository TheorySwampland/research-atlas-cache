# 在每条保留路径上累积任意大的分枝量

ising-01 · Lacia。候选。供[三次校准](inverse.md)使用。这里只用树的几何、球质量上盖和三点能量发散。最大化时把分枝因子取平方，使通向极轻儿子的导数也被同一份分枝量支付。

## 选权

设有限正测度 $\nu\ne0$ 的支撑有逐层有限的嵌套分拆。根为整份支撑，记 $D$ 为 $A$ 的儿子，$I$ 为深度 $n$ 的叶。每个节点带尺度 $r_A$，$g_A=g(r_A)>0$。假定
$$
   \sup_A g_A\nu(A)\le B<\infty,\qquad
   \sum_A g_A^2\nu(A)^3=\infty,\qquad
   g_A^2/g_D^2\le C\tau^k
           \quad(D\text{ 比 }A\text{ 深 }k\text{ 代且在其内}),       \tag{1}
$$
其中 $0<\tau<1$。末项由尺度逐代几何缩小及滑动下幂得到。若不同儿子间距离至少 $c r_A$，并且沿链直径趋零，则[三点容量为零](../rank/removal.md)给第二项。确实第一项蕴含无原子，几乎每组三点都有首个分开它们的节点 $A$，其直径至少 $c r_A$，相应能量至多 $C' g_A^2\nu(A)^3$。同一论证只需 $\nu$ 自己的三点能量发散。

固定任意 $\epsilon>0$ 和 $L>0$。可以取有限深度 $n$ 和非零叶权 $0\le m_I\le\epsilon\nu(I)$，使
$$
 \boxed{\qquad
       \sum_{A\text{ 为 }I\text{ 的真祖先}} d_A\ge L
                             \quad\text{对所有 }m_I>0\text{ 的叶},
       \qquad
       d_A=(g_A m_A)^2\left(1-\sum_{D\text{ 为儿子}}p_{AD}^2\right).
       \qquad}                                                      \tag{2}
$$
这里 $m_A=\sum_{I\subseteq A}m_I$ 按树后代求和，$p_{AD}=m_D/m_A$，零质量处 $d_A=0$。可将新权读作 $\epsilon\widetilde\nu$，在每叶上把 $\nu$ 乘 $m_I/(\epsilon\nu(I))$，空叶置零。于是 $0\le\widetilde\nu\le\nu$，所有后续层的球质量上盖仍成立。不再把选出的质量重归一，亦不要求总质量有共同下界。

## 分散节点的总费用

记 $h_A(m)=1-\sum_D p_{AD}^2$，空节点取零。先在原权 $\nu$ 上证明
$$
                 \sum_A g_A^2\nu(A)^3 h_A(\nu)^2=\infty .          \tag{3}
$$
选 $1<\rho<1/\tau$，置 $w_A=\sum_{P\succeq A}\rho^{k(P,A)}g_P^2$，求和遍历含自身的祖先，$k(P,A)$ 为代差。由 (1) 得 $g_A^2\le w_A\le C' g_A^2$，且 $w_D\ge\rho w_A$ 于每个儿子。此步只为容许单代 $g$ 增幅没有统一下界。

取 $\eta>0$ 充分小使 $q=\rho(1-\eta)^3>1$。若 $h_A(\nu)<\eta$，则最大儿子的份额至少 $\sum_D p_{AD}^2>1-\eta$，因而该儿子的 $w_D\nu(D)^3$ 至少为 $q w_A\nu(A)^3$。不同父节点所指儿子互异。记 $S_n=\sum_{\mathrm{depth}(A)<n}w_A\nu(A)^3$。第 $n$ 层总费用至多 $C'B^2|\nu|$，逐项用 (1)。所以 $S_n$ 中 $h_A(\nu)<\eta$ 的部分至多为 $(S_n+C'B^2|\nu|)/q$。由 $S_n\to\infty$，余下部分亦发散，得到 (3)。

## 有限表上的最大值

在叶权盒 $0\le m_I\le\epsilon\nu(I)$ 上最大化连续函数
$$
       \Phi(m)=
           \sum_{\mathrm{depth}(A)<n}g_A^2m_A^3 h_A(m)^2
                   -4L\sum_I m_I .
$$
节点质量为零时相应费用连续取零。由 (3) 在 $m_I=\epsilon\nu(I)$ 处取值最终为正。固定这样的深度与一枚极大表，必有正质量叶。

对每枚正质量叶 $I$，所有祖先质量均正。若 $D$ 为从 $A$ 通向 $I$ 的儿子，直接求导给
$$
   \partial_{m_I}\big(g_A^2 m_A^3 h_A(m)^2\big)
        =d_A\left(3+\sum_{D'}p_{AD'}^2-4p_{AD}\right)
        \le4d_A .
$$
即使 $p_{AD}$ 任意小，仍有该上盖。因 $m_I$ 可单独下调，极大性要求 $\partial_{m_I}\Phi\ge0$。相加即得 (2)。零质量枝条可以删去，独子节点的 $d_A$ 自动为零。
