# 自洽阈值的原格严格伸缩率

固定 $c>0$，用[自洽过线值](feedback-limit.md) $\theta_R(f)=\Theta_c(\rho_R(f))$，其中 $\rho_{R,i}=R^{-3} f(i/R)$，$f\in\mathcal P$。本篇的全尾斜率采用[同题尺度比较](../../20261211-critical-magnetic-path/paper/scale.tex)中滑动红外及较弱的无集中后果
$$
           \lim_{\delta\downarrow0}\limsup_{R\to\infty}
                        \chi_{\delta R}/\chi_R=0.                  \tag{1}
$$
后者可由该稿 Growth from a separating plane 一节的候选输入得到。若已在考察[阈值比收敛或 C 分支](feedback-limit.md#单位比较与紧算子)，(1) 由分支假定本身即得。本篇不假定任何严格非高斯性，允许极大化源的最优总剂量在场单位下趋于无穷。

**结论。** 对这个固定窗有 $0<a_f\le b_f<\infty$，使充分大的全部实半径上
$$
       \boxed{\qquad
             a_f\le-\frac{d\log\theta_R(f)}{d\log R}\le b_f .
             \qquad}                                               \tag{2}
$$
在离散格点上先对每个正窗取自洽解，允许随半径重新选取所有站的相对源强。固定试探方向的严格下降本身不能推出 (2)，关键是要允许最优方向移动。

## 保质量插层

先记一个不需 (1) 的有限表结论。把 $\rho$ 当作分在各个格点的非负质量，按一轴拉开任意多个层间距，或依次对各轴作这种操作。若 $T$ 是这种变换，则
$$
 \Phi(T_*\rho)\le\Phi(\rho),\qquad
 \Theta_c(T_*\rho)\le\Theta_c(\rho).
$$
确实对每个非负测试场 $h$，[插层序](../../20261211-c4-01-dilation-order/gauge/layer.md)使配分不增，而二次代价不变。变换后再对随机的 $T$ 取质量表的均值仍成立，因为[两个泛函关于质量表凸](feedback.md#不用斜率符号的保序)。于是对粗格胞常量窗，从 $R$ 到任意 $S\ge R$ 的细胞积分质量也有此序，用[共同胞内位置](order.md#原格上可证明的跨尺度序)即可。这一步先令剂量随位置变化进行优化，再在两端比较。

## 最优磁化形状

令 $\theta=\theta_R(f)$、$\rho=\rho_R(f)$，$h_i=\rho_i m_i/\theta$ 为正解，$m_i$ 取该场下的各站磁化，包括未施场站。置
$$
       a^2=\sum_i\rho_i m_i^2,\qquad v_i=m_i/a,\qquad
       b_R^2=\chi_R/R^3,\qquad d_R=\theta/b_R^2\asymp_f1 .
$$
由极大点的包络导数，
$$
             \frac{d\log\theta_R(f)}{d\log R}
             =\frac1{R^3}\sum_i \dot f(i/R) v_i^2,\qquad
                 \dot f=-3f-x\cdot\nabla f .                       \tag{3}
$$
严格正场站上隐式矩阵可逆见[自洽方程 (6)](feedback.md)。其余站 $h_i=0$，以 $h_i-\rho_i m_i/\theta=0$ 为方程时对这些行有单位主块，故允许跨越 $f=0$，点态 $\dot f$ 在零处为零。在每个原格半径的小邻域只需固定有限大表。

在包含支撑的固定大盒内 $v_i$ 一致有界。由 GHS，
$$
             v_i\le \theta^{-1}\sum_j G(i-j)\rho_j v_j.
$$
对最大值处，以 (1) 使 $|j-i|_\infty\le\delta R$ 的部分至多为最大值的一半。其余部分由 MMS 和 $\sum\rho_i v_i^2=1$ 用 Cauchy–Schwarz 控制在一个常数内。特别 (3) 的绝对值有上界。

沿 $M_{1/R}/b_R\Rightarrow T$ 的子列，记逐胞延拓为 $f_R,v_R$。$u_R=\sqrt{f_R}v_R$ 二范数为一，它恰是[变分极大化 (5)](feedback-limit.md#上确界的传递)的格上最优方向，因为 (5) 号[射线取等](feedback.md#两个互为对偶的磁化单位)应用于 $h$。取 $u_R$ 弱收敛子列，极限 $u$ 达到
$$
      d=\Theta_T(f)=\mathcal N_c(T(\sqrt f u))^2>0.
$$
$\|u\|_2$ 必为一，否则放大会增大目标，故实际强收敛。再取子列便可令 $v_R$ 在 $\{f>0\}$ 内几乎处处趋于 $v=u/\sqrt f$，在其余部分将 $v$ 定为零。$\dot f$ 在其余部分为零，故 (3) 趋于 $\int \dot f v^2$。下文证明每次该极限均严格负。

## 不规则最优方向的两条估计

写 $w=fv$，$Q(z)=ET(z)^2$。对 $t>0$ 小，$w_t=D_{e^{-t}}w$ 为保持总量的收缩。即使 $w$ 只在二次均值空间有定义，
$$
                        Q(w_t)-Q(w)\ge c_w t .                    \tag{4}
$$
事实上平移不变二点写为正差变量测度 $\mu$，$Q(w)=\int (w*\check w)(z)\,d\mu(z)$，$\check w(x)=w(-x)$。可直接取 $\mu$ 为格上 $R^{-3}b_R^{-2}\sum_z G(z)\delta_{z/R}$ 的局部弱极限，盒行和给局部有界性。以 $Q(D_{e^{-t}}\,\cdot)$ 对应的测度为 $\mu_t$。由[混合伸缩序 (7)](noise.md#对角和混合的伸缩序)，$\mu_t-\mu$ 是非负测度，因为可让一个正窗趋向点质量，另一个遍历非负紧支窗。$w*\check w$ 非负、连续且在零点严格正，故下盖一枚足够小的非零正光滑窗的自相关乘正常数。应用[光滑窗的二阶严格损失 (8)](noise.md#严格损失)即得 (4)。

另有
$$
 \begin{split}
  2\int v(w_t-w)&=\int (D_{e^{-t}} f-f)v^2-A_t,\\
  A_t&=\int f(x)|v(e^{-t}x)-v(x)|^2\,dx,\qquad
                   Q(w_t-w)=o(A_t+t).
 \end{split}                                                       \tag{5}
$$
首式是换元后配方。对末式，$z_t=(w_t-w)/\sqrt{A_t+t}$ 二范数有界，因为先写成收缩后的 $f$ 乘 $v$ 的移动差，再加 $f$ 自身移动带来的 $O(t)$。每个固定光滑测试与 $w_t-w$ 的配对为 $O(t)$，故 $z_t$ 弱趋零。由 (1) 和[协方差的紧性](feedback-limit.md#单位比较与紧算子)得 $Q(z_t)\to0$。这个余项不需要先有 $v$ 的逐点导数。

## 接回阈值的导数

先看 $U=T(w)$ 非高斯时。$K(s)=\log E e^{sU}$ 有 $K'''(s)\le0$ 于正半轴，故 $K(s)-s K'(s)/2$ 非减且凸，二阶导为 $-sK'''(s)/2$。非高斯时不恒为零，故趋无穷。取其等于 $c$ 的有限正根 $s$。定义
$$
                  F(z)=\frac{2}{s^2}\left(\log E e^{sT(z)}-c\right).
$$
于是 $F(w)=d$ 且 $F(z)\le d\int z^2/f$ 对非负 $z$ 成立，$z$ 只需支在 $f>0$ 的部分。第一变分给
$$
          \frac{1}{s}E_s T(z)= d\int v z                                \tag{6}
$$
在该部分成立。确实在 $w>0$ 处先取 $|z|\le Cw$ 的双向扰动，在 $w=0,f>0$ 处取单向非负扰动，此处右边为零，左边又由 FKG 非负。由二范数连续性得一般式。$E_s$ 按 $e^{sU}$ 倾斜。

若 $U$ 是高斯，则 $\mathcal N_c(U)^2=Q(w)=d$，改取 $F(z)=Q(z)$。仍有
$$
                 E[T(w)T(z)]=d\int v z
                   \qquad\text{在 }\{f>0\}\text{ 内}.             \tag{7}
$$
为证之，对任意 $s>0$，GHS 给 $E_s T(z)/s\le E[T(w)T(z)]$ 于所有正窗。$z=w$ 时高斯性给等号。因此对 $|z|\le Cw$ 也有等号。在任意正 $z$ 上，由 $\log E e^{sT(w+\epsilon z)}$ 的凸性，
$$
  Q(w)+2\epsilon E_s T(z)/s-2c/s^2
           \le\mathcal N_c(T(w+\epsilon z))^2
           \le d\int (w+\epsilon z)^2/f .
$$
在 $|z|\le Cw$ 时可作双侧比较并让 $s\to\infty$。在 $w=0,f>0$ 部分，需保证 $E_sT(z)/s$ 没有衰减。为此用[有场协方差的 Loewner 上盖](../../20261211-tangent-uniqueness/scale/spectrum.md#非均匀场的矩阵正性)，即 $0\preceq\Gamma_s\preceq \Gamma_0$。该比较由零场四阶累积量的有号不等式经两辅助点得到，只用有限图的 Ding–Song–Sun 上盖及其所引推导，不用谱稿后面的融合估计。在当前正窗的 $w,w$ 项上取等，故 $\Gamma_s(w,z)=\Gamma_0(w,z)$ 对所有 $z$ 成立。积分得 $E_s T(z)/s=E[T(w)T(z)]$。现可在零分支用单侧变分如 (6)，得到 (7)。

两种情形都有 $F(w_t)-F(w)\ge c'_w t$。高斯分支直接用 (4)，有限 $s$ 分支因 $\cosh(sx)-s^2x^2/2$ 凸，用原始凸序和 (4) 给出指数矩差下盖，再取对数。凸序由正光滑逼近传到 $w$。另一方面沿 $w$ 到 $w_t$ 的线段，二阶余项为 $O(Q(w_t-w))$，用上述 Loewner 上盖；在高斯分支直接展开二次式。一级项由 (6)、(7) 给出，若 $w_t$ 有部分离开 $f>0$，其额外费用为 $o(t)$。确实在零集上 $D_{e^{-t}} f=O(t^2)$ 一致成立，$v$ 有界，固定盒二范数即给 $O(t^2)$。所以
$$
   c'_w t
      \le -d t\int \dot f v^2-d A_t+o(A_t+t).
$$
吸收非负的 $A_t$，得到 $\int\dot f v^2<0$。若原格对数斜率有趋零或非负极限的子列，以上论证在其上再抽一列即矛盾。这证明 (2)。

(2) 能把一个物理窗按任意小的过线强度反求出唯一的大半径，且反求在对数坐标下有双侧 Lipschitz 界。尚未证明两个物理窗的反求半径比收敛。
