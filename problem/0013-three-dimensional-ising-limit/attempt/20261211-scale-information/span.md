# 真实场倾斜后的未截断二点差张成零对角迹类

ising-c4-04，Lacia。模型和归一化如 [强场压强稿](pressure.md)。取任意实际切线 $X$ 和单位开立方 $D$，记 $H=L^2(D;\mathbb R)$，$K$ 为该盒协方差。把零场律按 $\exp X(h)$ 倾斜并归一，$h\in H$。以 $m_h,C_h$ 表倾斜磁化和截断协方差，定义
$$
        D_h=C_h+m_h\otimes m_h-K .
$$
在实对称迹类上定义 $\operatorname{diag} U\in L^1(D)$ 使 $\int b\,\operatorname{diag} U=\operatorname{Tr}(M_b U)$ 对有界乘子 $M_b$ 成立。这是迹类到 $L^1$ 的收缩，先在秩一核上逐项相乘再按核范数延拓。

**命题。** 在下列候选输入下，
$$
     \boxed{\ \overline{\operatorname{span}}\{D_h:h\in H\}^{\,\|\cdot\|_1}
            =\{U=U^*\text{ 迹类}:\operatorname{diag} U=0\} .\ }      \tag{1}
$$
这里 $\|\cdot\|_1$ 表迹范数。只取 $h=t(\mathbf1_E\pm\mathbf1_F)$，$E,F$ 为正距的轴向小立方，$t$ 走任意固定趋于无穷的正序列，已经足够。其对偶形式是对有界实自伴算子 $A$，
$$
               \operatorname{Tr}(A D_h)=0\quad\text{对所有上述 }h
                \quad\Longleftrightarrow\quad A=M_b,\ b\in L^\infty(D).
                                                                    \tag{2}
$$
[二次磁窗投影下界](../20261211-tangent-uniqueness/rigidity/quadratic.md) 在原格给出加权二次范数中的强制性。本页拓扑为普通算子迹范数，证明用两个强实场的符号互换。

## 输入与强场平台

用 t13s [共同磁化稿 (1)、(2)](../20261211-tangent-uniqueness/rigidity/conjugate.md)，只需其单切线部分，
$$
 \begin{gathered}
       K-C_h\text{ 为迹类},\qquad
       \operatorname{diag}(K-C_h)=m_h^2,\\
       C_{|h|}\preceq C_h,\qquad C_{|h|}\preceq K .
 \end{gathered}                                                     \tag{3}
$$
$\preceq$ 是半正定序。特别 $\operatorname{diag}D_h=0$。还用 [强场稿 (4)](pressure.md)、[接线臂](../20261211-tangent-uniqueness/core/wired.md) 和 [任意实场交叉比 (3)](../20261211-tangent-uniqueness/box/posterior.md)。所有上游仍按工作稿使用。

令 $u(t)=a_X'(t)$。由凸性、GHS 和式 (4) 的增长，
$$
           a_X(t)\le t u(t)\le 2a_X(t),\qquad u(t)\to\infty .
$$
对任一固定的分片常值 $f$，取值 $0,\pm1$，各片为有限枚长方体的布尔组合，则
$$
                         m_{t f}/u(t)\ \longrightarrow f
                                      \quad\text{于 }H .             \tag{4}
$$
给出两条估计。先有 $|m_{t f}(x)|\le C u(t)$ 几乎处处。用单调性夹在正、负盒场之间，再用 [强场稿 (5) 的证明](pressure.md#强场压力的一致连续性) 的站磁化上盖。其次，在一枚离片边界固定距离 $\delta$ 的内部小球上，磁化与同样平台上任何平移位置的值至多相差 $C_\delta$，与 $t$ 无关。具体地，在原格取以考察站为心、半径 $c\delta R$ 的盒。只要该盒内的实场相同，改变外面的实场后，中心均值差以正负边界之差上盖，再由实场差比较去掉共同场，故未归一站差至多 $C g_{\delta R}$。除以 $g_R$ 后上盖为 $C_\delta$。整数平移使任两内点的局部平台对齐，取格极限时可在任两小球内先对任意非负光滑权作平均。由此得到几乎处处的同一界。

零平台可直接与零场比较。正平台可比到 $D$ 的正均匀场中离边界 $\ge\delta$ 的所有点，负平台再用翻号。均匀正场在 $D$ 内的平均恰是 $u(t)$，而边界带体积 $O(\delta)$，受前一上盖。先令 $t\to\infty$ 再令 $\delta\downarrow0$ 即得 (4)。此处 (4) 是对整列的结论，不要求强场标量比值已收敛。

## 两枚平台互换符号

令 $e=\mathbf1_E,f=\mathbf1_F$，写 $m_\pm,C_\pm,D_\pm$ 对应于 $t(e\pm f)$。则 $C_- - C_+\succeq0$，且
$$
         \|C_- - C_+\|_1=\|m_+\|^2-\|m_-\|^2=o(u(t)^2)
$$
由 (3)–(4) 及 $ef=0$。因此
$$
          \frac{D_+-D_-}{2u(t)^2}
                       \longrightarrow e\otimes f+f\otimes e
                                      \quad\text{于迹范数}.          \tag{5}
$$
核范数控制来自两份磁化各自的强收敛和有序协方差之差的迹。若只用逐项二点上盖，则尚不能对任意有界算子取迹。

若 $A$ 在 (2) 左边的湮没条件成立，(5) 给 $\langle e,A f\rangle=0$。用矩形网格细分和 $L^2$ 逼近，得到对任意不交可测集的两个指示成立。确实可先用内紧集近似，再在正距下作小立方逼近。于是对任意 $E$，$A\mathbf1_E$ 在 $E$ 外消失，对补集同理，因而 $A\mathbf1_E=\mathbf1_E A\mathbf1_D$。算子范数界给 $A\mathbf1_D\in L^\infty$，即 (2)。反向用 (3)。最后实对称迹类的连续对偶为有界实自伴算子，Hahn–Banach 分离给 (1)。

## 一个用途

若 $A$ 为任意有界实算子，且每个支在 $D$ 内部的有界 $b$ 都满足
$$
                         \operatorname{Tr}(M_b A D_h)=0             \tag{6}
$$
对所有上述 $h$，则 $A$ 为乘法算子。将 (5) 代入，取 $b$ 等于其中一个小立方的指示，即单独消去另一项，得到有序的 $\langle e,A f\rangle=0$。再照上段即可。见 [有限信息量的线性变形](score.md)。
