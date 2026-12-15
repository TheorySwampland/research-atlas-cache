# 固定熵截断方差的变分对偶

沿用[截断方差稿 (1)、(6)–(7)](pressure-variance.md)的 $S_c$、$\mathcal S=S_c^2$、$P,C,T,D,\eta$。对任意有限铁磁图、有限组非零非负窗 $V_i$，写 $V(h)=\sum_i h_i V_i$。$p_c$ 仍为 $\lambda_c\tanh\lambda_c$。有
$$
 \boxed{\qquad
       p_c\le\tfrac12
       \quad\Longrightarrow\quad
       y\longmapsto \mathcal S(V(\sqrt y))\text{ 在正锥上凹}.
       \qquad}                                                      \tag{1}
$$
这一结论涉及已按相对熵重新调场后的方差。求二阶导数须处理四阶截断矩，不能只用固定场的二点上盖。

## 单站磁化谱的支撑

把方向 $h>0$ 缩放到 $H=V(h)$ 自身已满足 $J(h)=c$。记 $m_i(s)=E_{s h} V_i$。则
$$
                 m_i'''(1)+(4P-1)m_i''(1)\le0
                       \qquad(0<P\le1/2).                           \tag{2}
$$
先由[半平面表示 (7)](pressure-matrix.md)，有概率测度 $\mu_i$ 使
$$
           m_i(s)=m_i(1)\int_0^1\frac{s}{1-u+u s^2}\,d\mu_i(u).
$$
对非负窗只需把各站表示按各自的正磁化加权相加。这里有更强的支撑界
$$
                        \operatorname{supp}\mu_i\subset[0,P/2].    \tag{3}
$$
为证，令 $Z(s)=E_0e^{sH}$。对 $A(s)=Z'(s)/Z(s)=\sum_i h_i m_i(s)$，表示测度是 $\mu=\sum_i h_i m_i(1)\mu_i$，总质量 $P$。在圆盘 Poisson 表示中，对应虚轴 $s=it$ 且 $Z(it)\ne0$ 的任意开弧没有质量。事实上 $A$ 在该开弧解析延拓且实部为零，取内圆上的实部乘连续紧支测试再趋向边界即可。因此除去对应无穷的 $u=0$，支撑只能落在 $u=(1+t^2)^{-1}$，其中 $it$ 是 $Z$ 的纯虚零点。有限点处零点孤立。若其重数为 $n\ge1$，$A(s)$ 在 $it$ 的留数为 $n$，而核 $s/(1-u+u s^2)$ 的留数为 $1/(2u)$。测度中该点的质量为 $2nu\le P$。每个 $h_i m_i(1)$ 都正，得 (3)。

在 $s=1$，核的二阶、三阶导数是 $-6u+8u^2$ 和 $-6u+48u^2-48u^3$。按 (2) 合并得到
$$
             -8u[3P-(5+4P)u+6u^2].
$$
方括号在 $0\le u\le P/2$ 递减，右端为 $P(1-P)/2\ge0$，故得 (2)。

## 四阶矩阵和行和的配合

以下用矩阵表示 $\Gamma,T,D$ 在 $V_i$ 表上的值。由[双副本展开 (3)](pressure-entropy-feedback.md)，矩阵
$$
   N=\left.\frac{1}{Z(1)^2}\frac{d^2}{ds^2}
                 [Z(s)^2\Gamma_{s h}]\right|_{s=1}
         =D-4P T+(4P^2+2C)\Gamma                                   \tag{4}
$$
逐项非负并半正定。此处 $T_{ij}=-\kappa_3(H,V_i,V_j)$，$D_{ij}=\kappa_4(H,H,V_i,V_j)$。$D h$ 恰好是 $m_i'''(1)$，$T h$ 恰好是 $-m_i''(1)$，所以 (2) 给出逐行上盖
$$
                    N h\le (4P^2+2C)\Gamma h-T h .                  \tag{5}
$$
这一步只需控制行和，不要求 $D$ 本身的符号。

先取切向 $b$ 即 $h^\top\Gamma b=0$，写 $w_i=b_i^2/h_i$，$B=V(b)$，$W=V(w)$。由[方差二阶式 (6)](pressure-variance.md#正锥上的凸性)，
$$
 \begin{aligned}
   D_B^2\mathcal S(H)
     &=(2+\eta-4P^2-2C)b^\top\Gamma b
               -(4+\eta-4P)b^\top T b+b^\top N b\\
     &\le (2+\eta-4P^2-2C)w^\top\Gamma h+w^\top N h\\
     &\le (2+\eta)w^\top\Gamma h-w^\top T h
        =D_W\mathcal S(H).                                        \tag{6}
 \end{aligned}
$$
第一步不等号用 $T\succeq0$、$\Gamma,N$ 逐项非负及加权平方差，系数由 $C\le P\le1/2$ 和 $\eta\ge0$ 保证非负。第二步用 (5)。写 $F(h)=\mathcal S(V(h))$，则 (6) 为
$$
                   b^\top D^2 F(h)b\le\sum_i \frac{\partial_i F(h)}{h_i} b_i^2 .
$$
由二次齐性，两边相减所得矩阵作用于 $h$ 为零。因此由任意 $b$ 减去适当的 $h$ 倍数，即可去掉切向限制。该矩阵不等式正好是平方变量的凹性，证明 (1)。若各窗之间截断二点严格正，$C<P$ 使 (6) 第一行中的 $\Gamma$ 系数严格正，加权平方差于非径向严格。有限表在自由耗尽极限的凹性由[固定熵的根与协方差传递](pressure-entropy.md#单位的导数恰为截断二点的边缘)获得。

## 变分读数的反演

设 $\rho_i>0$，定义
$$
         \Psi_c(\rho)=\max_{h\ge0,\ h\ne0}
                      \frac{S_c(V(h))^2}{\sum_i h_i^2/\rho_i}.
$$
则 $p_c\le1/2$ 时
$$
         \boxed{\quad S_c(V(x))^2
                  =\inf_{\rho>0}\Psi_c(\rho)\sum_i x_i^2/\rho_i .
                  \quad}                                           \tag{7}
$$
事实上 (1) 给每个 $x>0$ 处的齐次切平面。取 $1/\rho_i=\partial_i F(x)/(2x_i)$，由[方差一阶式 (6)](pressure-variance.md#正锥上的凸性)这些量为正，切平面保证 $\Psi_c(\rho)=1$ 且在 $x$ 取等。一般 $x\ge0$ 可由 $x+\epsilon\mathbf1$ 逼近。

当各窗位于同一连通分量且各对截断二点严格正时，最大方向唯一且为正。正性由补小源的一阶增益，唯一性由 (6) 在非径向严格。把所选方向调到 $J(h)=c$，一阶方程为
$$
          2\Psi_c(\rho)h
            =D_\rho[(2+\eta)\Gamma-T]h.                           \tag{8}
$$
矩阵 $(2+\eta)\Gamma-T$ 逐项非负，由 $T_{ij}\le2P\Gamma_{ij}$ 可见。故 $2\Psi_c$ 是经 $D_{\sqrt\rho}$ 两侧加权后的主特征值。(8) 的最大方向与[纯协方差反馈 (8)](pressure-entropy-order.md#纯截断协方差反馈)一般需要区分。后者使熵逆剂量的平方商最大，而这里只有倾斜方差的商最大。将前者的方向代入本篇的变分式，仅能直接得 $\alpha_c(\rho)\le\Psi_c(\rho)$。

## 原格的精确插层序

取 $p_c\le(5-\sqrt{17})/2$。在这个范围，$S_c$ 对非负源凸且保序，故 $\Psi_c$ 对 $\rho$ 凸。确实 $S_c$ 是一族非负支撑线性型的上确界，先在固定线性型上极大化，得到一族 $\sum_i\rho_i l_i^2$ 的上确界。零权站删去。

对 $1/R$ 格胞上常值的紧支有界非负 $f$，记 $\rho_{R,z}=\int_{(z+Q)/R} f$，以格站自旋为行。任意实 $S\ge R$ 有
$$
                      \Psi_c(\rho_S)\le\Psi_c(\rho_R).               \tag{9}
$$
由[共同胞内位置的插层映射](order.md#原格上可证明的跨尺度序)，对每一份确定的插层，任意试探方向连同 $\rho_R$ 一起移到新站表。[方差的凸序 (3)](pressure-variance.md)给分子不增，分母不变，故最大商不增。再对推前的表取平均即为 $\rho_S$，由凸性得 (9)。两端都已允许重新选择所有试探系数。增键时也有对应的单调性，直接对固定方向用同一个 (3)。

也可在任意两个固定物理窗 $f,g$ 组成的二行表上观察 $\Psi_c(a,b)$，$a,b>0$。令 $a\downarrow0$ 或 $b\downarrow0$ 分别得到单窗截断方差。故按[方差判据 (4)](pressure-variance.md)，在所有二行表上用同一参照单位比较 $\Psi_c$ 已能识别 C。这里没有把有限行表上的 (7) 自动推广到无穷维的空间权极限。站表的 (9) 还没有给出不同形状之间的收缩量比较。
