# 根比碰合的平方根尺度及其极限形状

在[双极点稿](pole.md)的假设之外，采用[两块酉矩阵 (1)–(5)](scatter.md)及其 01 端[带标矩阵](../../../20261211-c4-01-dilation-order/polar/marker.md)前提。下式把[对数下盖](rate.md)加强到二点的平方根。前一证明无需带标矩阵。

## 临界窗口

先固定一枚实际切线 $Z$，简记 $K=K_Z(R)$，$f,g$ 为固定非零光滑紧支非负体窗，$g_R=\tau_{R e_1}g$。沿 $R\to\infty$，取
$$
       0<\delta=\delta_R\to0,\qquad K\le\delta^2,\qquad
       K/\delta^2\to p\in[0,1],\qquad
       \theta=\pi/2-\lambda\delta,\quad \lambda>0 .
$$
这里 $\delta$ 表角度单位。用 $D_R(t)=E_Z(f+t g_R)-E_Z(f)-E_Z(tg)$ 的割面延拓；存在性由[正谱公式 (1)](split.md)的两次原函数。按[双极点稿 (5)](pole.md#对两团谱分别求边界首项)以 $\alpha_i,\beta_j$ 表两窗正根高度，$a_i,b_j$ 表磁荷权重。对任一 $c>0$，
$$
 \boxed{\begin{aligned}
  \lim_{R\to\infty}\Re\!\left[e^{-\mathrm i\theta}
                     D_R(c e^{2\mathrm i\theta})\right]
     &=\frac{\pi}{2}\sum_{\beta_j=c\alpha_i}(a_i+c b_j)
          \left[1-\left(1+\frac{p\,c\alpha_i^2 a_i b_j}
                                      {4\lambda^2}\right)^{-1/2}\right].
 \end{aligned}}                                                     \tag{1}
$$
因此若 $p>0$，极限严格正当且仅当 $c$ 恰好为某对根之比。$p=0$ 时极限为零。每个固定比值至多把一枚根配给另一窗的一枚，故右边绝对可和。特别没有用高根间距来分离相近而不相等的比值。

## 从割面到实剂量的积分

简写 $z=s e^{-\mathrm i\theta}, w=c s e^{\mathrm i\theta}$，$q_f(z)=Q_Z(z f)$，$q_g(w)=Q_Z(wg)$。由换元和全纯性，
$$
   e^{-\mathrm i\theta}D_R(c e^{2\mathrm i\theta})
       =\int_0^\infty
             \{q_f(z)+q_g(w)-Q_Z(z f+w g_R)\}\,\frac{ds}{s^2}.
                                                                    \tag{2}
$$
确实先取 $\theta$ 纯虚，按正实剂量换元，线性扣项精确相消。两边在 $|\Re\theta|<\pi/2$ 全纯。紧子集上的大 $s$ 用[酉稿](scatter.md#对转逼近虚轴时的上盖)的粗界或正实部正规族，小 $s$ 用零附近的全纯性和一次项消去。后者在 $R$ 大时有共同的 $O_c(s^3)$，理由见下节 (3)。对 (1) 的变动角度，大剂量不可直接用固定紧子集，现由[酉稿 (5)](scatter.md#大剂量尾)对括号内三个实部分别积分，$s>T_*$ 至多付 $C_{c,\lambda}(1/T_*+\delta)$。在充分小的 $s$ 上，上述一致三阶上盖与下节 (3) 的点态极限给出实部积分趋零。

## 一次碰合

写 $M_f(z)=E_{\rm prob}\exp(zZ(f))$，$N_f(z)=\mathcal L_Z(\exp(z Z(f)))$，其它窗及两团整体用同一记法。在 $z,w$ 的任意固定复紧集内，有
$$
 \begin{aligned}
   M_{12}(z,w)&=M_f(z)M_g(w)+K N_f(z)N_g(w)+o(K),\\
   N_{12}(z,w)&=N_f(z)M_g(w)+M_f(z)N_g(w)+O(K).                   \tag{3}
 \end{aligned}
$$
这是 t16y [多盒稿 (1)–(2)](../../../20261211-scale-rigidity/response/addition.md#多盒公式)的未除分母式，逐个读数拆实虚部。各团 $L^1$ 范数在复紧集上由固定窗 Wick 界控制。奇偶分解在该稿中对任意读数均可用。格上先给每团固定尺度小盒，再按磁单位除去原格系数，用 $d^2\asymp K,\ P/d^2\to0$ 即得 (3)。尤其共同小复圆盘内 $M_{12}$ 远离零，$N_{12}$ 有界，给出 (2) 所用的奇次 Taylor 余项。

固定闭正实剂量段，两端避开所有 $\alpha_i,\beta_j/c$。除有限个根邻域，此段上三份磁荷实部一致趋零。若 $s=\alpha$ 只对应一窗的根，则用局部坐标 $s=\alpha+\delta x$。在 $x$ 的任一紧集，(3) 后取商表明乘 $\delta$ 后的两团磁荷与有根窗的磁荷趋同，因为另一窗分母离零且 $\lambda>0$。第二窗单独有根时同理。

设 $\alpha=\alpha_i,\ \beta=\beta_j=c\alpha$。两份有理射线项在 $-\mathrm i\alpha,\mathrm i\beta$ 的留数分别是
$$
                A=a_i\alpha^2/2,\qquad B=b_j\beta^2/2 .
$$
故 $N_f(-\mathrm i\alpha)=A M_f'(-\mathrm i\alpha)$，第二端有同式。两导数非零。对有界 $x$，
$$
 \begin{aligned}
          z+\mathrm i\alpha&=\delta(\lambda\alpha-\mathrm i x)+O(\delta^2),\\
          w-\mathrm i\beta&=c\delta(\lambda\alpha+\mathrm i x)+O(\delta^2).
 \end{aligned}
$$
在 (3) 除去两个分母导数的积，分母除 $\delta^2$ 的极限为 $c(\lambda^2\alpha^2+x^2)+pAB$，分子除 $\delta$ 的极限为 $Ac(\lambda\alpha+\mathrm i x)+B(\lambda\alpha-\mathrm i x)$。因此
$$
     \delta\Re Q_Z(z f+w g_R)
                  \longrightarrow
             \frac{(A+B/c)\lambda\alpha}
                         {x^2+\lambda^2\alpha^2+p AB/c}.           \tag{4}
$$
单窗两项之和的实部乘 $\delta$ 给相同公式、取 $p=0$。在每枚根旁固定足够小的邻域里，乘 $\delta$ 后的单根实部由 $C/(1+x^2)$ 上盖，其余解析项至多 $C\delta^2$，因为虚轴上为纯虚。这可直接由局部简单极点分解得到。[酉稿 (4)](scatter.md)将两团实部上盖于这两窗固定倍加 $C\delta^2$，所以在 $|x|>M$ 处归一后的贡献上极限至多 $C/M$。这也证明单窗碰根时确实无残量。

在 (2) 取实部，单个双根邻域贡献为
$$
       \frac{\pi(A+B/c)}{\alpha^2}
       \left(1-\frac{\lambda\alpha}
           {\sqrt{\lambda^2\alpha^2+pAB/c}}\right).
$$
先固定剂量段求和，再按前节高端尾和小端控制扩张，得到 (1)。

## 反向谱的两种符号

恢复[双极点稿](pole.md)的记号，令 $k_R=K_X(R)+K_Y(R)$，
$m_R=\rho_{X;f,g_R}-\rho_{Y;f,g_R}$。若 $X\ne Y$，对[分离稿 (4)](resonance.md#只需一对窗)给出的同一对窗，有 $c_0>0$ 使
$$
 \boxed{\quad
      \min_\pm\int(1+u)^{-3}\,d(m_R)_\pm(u)
                         \ge c_0\sqrt{k_R}
                  \qquad(R\text{ 充分大}).
       \quad}                                                       \tag{5}
$$
证明取 $\delta=\sqrt{k_R},\lambda=1$。在任一给出 $K_X/k_R\to p$ 的子列上，若 $p\ge1/2$ 则取 $c=c_X$，否则取 $c=c_Y$。由 (1) 两场在这两处的读数之差的绝对值最大者有共同严格正下盖，只须保留相应第一对根。故此下盖在全尾成立。另一方面按[谱差的二次原函数](pole.md#正实轴上的有限差分)，取 $t=c e^{2\mathrm i\theta}$，对两场的 $D_R$ 之差有上盖
$$
       C_{f,g,c}\left(k_R+
                    \delta^{-1}\int(1+u)^{-3}\,|dm_R(u)|\right).
$$
用 $t=1,2$ 的实值上盖 $O(k_R)$ 控制仿射项，其余用 $|t+u|\gtrsim_c\delta(1+u)$。故总变差至少为 $c_0\delta$。按[对数稿首段](rate.md#损失至少多一份对数)的正权差分，两部分分别达到此阶，证毕。

在[原格判据 (4)](rate.md#固定格模型上的充要条件)中，将 $A_R$ 分母 $K_r(R)+K_s(R)$ 换成其平方根，并去掉外面的 $\log R$，仍是完整 C 的充要条件。还可将 $g$ 限在预定可数表，只要求每个光滑紧支概率窗都能由其中一列在共同紧支下光滑逼近。确实在上述入选窗处，先把两律的 $\alpha_i,\beta_j$ 截到有限高度。截断水平避根。对任意共同紧支的逼近，$\sum_{\beta_j>L} b_j\le C/L$，第一窗亦同，由[单窗谱尾](pole.md#对两团谱分别求边界首项)的同一硬荷上盖。因两个待用比值留在正紧区间，若配对里一根越过截断，另一根也至少为其固定倍。故在 (1) 的右侧，所有这些项统一小于先前正下盖的四分之一，只须先取足够高的截断。有限个根及其权重沿逼近连续，理由是特征函数、远端分子和它们的频率导数都在复紧集一致收敛，且所用根简单。于是让 $c_X,c_Y$ 各自跟随相应第一根比值，另一律有限表仍无相同比值，第一根项仍给出足够的正下盖。固定此时的一枚逼近窗即可在全尾重复 (5) 的证明，无需交换 $g$ 逼近与 $R$ 趋远。实际原格上的一致上盖或次序仍未得到。
