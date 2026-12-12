# 高斯窗磁压的梯度项

在[局部磁压公式](pressure.md)和[场值分层公式](interface.md)的基础上，采用[正场质量隙](../entropy/mass.md)的候选推导及[齐次正场的切线极限](../scale/tilt.md)。本篇的结论依赖这些输入，特别是质量隙的局部环带证明。取 $\psi(x)=e^{-|x|^2}$，$A_R$ 为其原格标准差。对任意场切线 $X$ 定义
$$
 \begin{aligned}
 D_X(t)&=\int_{\mathbb R^3}\Pi_X(t\psi(x))\,dx-K_X(t;\psi),\\
 \mathcal M_X(t)&=\lim_R\frac{R}{A_R^2}M_2(t/A_R),\qquad
 M_j(h)=\sum_z |z|^j\Gamma_h(0,z).
 \end{aligned}
$$
这里 $\Gamma_h$ 为齐次场截断二点，$|\cdot|$ 为欧氏范数，极限沿给出 $X$ 的半径列。$M_j$ 中 $j$ 为固定非负整数。

**定理。** 对 $t\to\infty$，以 $L_X(t)=\Pi_X(t)^{1/3}$ 记大参数，则所有切线一致满足
$$
 \boxed{\quad D_X(t)=
   \frac{t^2}{12}\int |\nabla\psi(x)|^2\,\mathcal M_X(t\psi(x))\,dx
                       +O\!\left(L_X(t)^{7/8}\right).\quad}         \tag{1}
$$
主项与 $L_X(t)$ 同阶。因而连续高斯窗的磁压损失比[阶梯窗](interface.md)小一个 $L_X(t)$ 因子。这里 $\Pi_X$ 是各自的体压，没有假设它在不同切线间相同。后文说明这一项本身具有二点选择能力。

## 正场长度与屏蔽

对每个充分小 $h>0$ 取 $r(h)$ 使 $h A_{r(h)}=1$。$A_r$ 连续严格递增。由各上游估计，
$$
  m(h)\asymp\sqrt{q(r(h))},\qquad
  h m(h)\asymp P(h)\asymp r(h)^{-3},\qquad
  M_j(h)\asymp r(h)^j\chi_{r(h)} .                                \tag{2}
$$
特别地 $h^2 M_2(h)\asymp 1/r(h)$。对固定 $t>0$，定义 $\mathcal M_X(t)$ 的测度极限由齐次有场的协方差极限给出。更具体地，位移测度为 $(R^3/A_R^2)\sum_z\Gamma_{t/A_R}(0,z)\delta_{z/R}$，其平滑双窗配对收敛到 $X$ 所给的齐次有场协方差；采用近似单位元作一槽即可确定极限测度。质量及高阶位移矩按 (2) 一致有界，故二阶矩收敛。$\mathcal M_X$ 连续且非增，连续性由有场协方差在正紧区间连续以及高阶矩一致界，单调性由 GHS。还得到
$$
                         t^2\mathcal M_X(t)\asymp L_X(t).           \tag{3}
$$

若两种非负外场在 $Q_l(i)$ 上相同，且在该盒内均至少为 $h/2$、至多为 $h$，并在外部都至多为 $h$，则中心磁化差绝对值至多
$$
                        C m(h)e^{-c l/r(h)} .                       \tag{4}
$$
当 $l\le C_* r(h)$，两者都介于零及 $m(h)$，已足够。对更大 $l$，按 FKG 夹在外邻层全正和全负之间。将两份配置按[质量隙稿的分歧域](../entropy/mass.md)表示，内部同号时的场保留、分歧时抵消。中心磁化差的一半恰为中心到钉正分歧边界的分歧 FK 实键连通率。用该稿 (12) 的局部粗胞路径界直至半径 $l/2$，留中心半径 $r(h)$ 的小盒不参与中间环带。中心端到小盒外邻层的连通还给一个 $C\sqrt{q(r(h))}$，由同稿的不交区域乘积上盖及零场正边界估计。该路径证明只使用内部完整图表和该区实际场的逐点正下界，因此适用于这里的非齐次场，并不要求在环带外有场。这样得到 (4) 中不可省的磁化因子。

## 原格的分层

固定 $t$ 足够大，随后取 $R\to\infty$。写
$$
 \lambda=t/A_R,\quad r=r(\lambda),\quad L=R/r,\quad
 x_i=i/R,\quad f_i=\psi(x_i),\quad a_i=\lambda f_i,\quad r_i=r(a_i).
$$
有 $L\asymp L_X(t)$ 于所取子列的充分晚处。令 $d_i=1+|x_i|$，固定 $0<\delta\ll1$，选 $l_i=\lfloor\delta R/d_i\rfloor$。当 $|z|_\infty\le l_i$，
$$
   f_{i+z}\ge(1-C\delta) f_i,\qquad
   r_i^{-1}\le C r^{-1}e^{-c|x_i|^2}.                              \tag{5}
$$
后式与 $z$ 无关，直接用 $A_{r_i}/A_r=1/f_i$ 和滑动上幂界。

用[分层精确式 (1)](interface.md)。第 $i$ 站的贡献为
$$
                D_i=\int_0^{a_i}[m(s)-m_i(a\wedge s)]\,ds.
$$
在该积分中把 $Q_{l_i}(i)$ 外的实场直接补到 $s$，得到 $D_i^0$。由 (4) 及 (5)，
$$
 0\le D_i-D_i^0
    \le C\int_0^{a_i} m(s)e^{-c l_i/r(s)}\,ds
    \le C\min\{ r_i^{-3},(1+l_i)^{-3}\}.                            \tag{6}
$$
最后按 $r(s)$ 的二幂层求和，每层由 (2) 的压力上盖支付一个层径的负三次方，再乘指数衰减。以 $1/8,7/8$ 对两个上界作几何插值，(5) 给出
$$
                       \sum_i(D_i-D_i^0)
                            \le C L^{3/8}\delta^{-21/8}.            \tag{7}
$$

剩下只要把小盒内的每个 $a_j\wedge s$ 升到 $s$。只在 $s\ge(1-C\delta)a_i$ 时有变化，且此时整个原格上的场在 $(1-C\delta)a_i$ 与 $a_i$ 之间。由 GHS 夹住协方差、再积分，
$$
 \begin{aligned}
       T_i(1)&\le D_i^0\le T_i(1-C\delta),\\
 T_i(b)&=\frac12\sum_{|z|_\infty\le l_i}
                   (a_i-a_{i+z})_+^2\,\Gamma_{b a_i}(0,z).
 \end{aligned}                                                     \tag{8}
$$

## 二阶项与高斯积分

在 (8) 的求和范围，对 $b\in[1/2,1]$ 有
$$
    (a_i-a_{i+z})_+^2
       =\frac{\lambda^2}{R^2}(-\nabla\psi(x_i)\cdot z)_+^2
                   +O\!\left(\delta\,a_i^2 d_i^2 |z|^2/R^2\right).
$$
这是因为一阶项绝对值至多 $C a_i d_i |z|/R$，二阶余项至多该上盖乘 $C\delta$，取正部是 Lipschitz 的。由 (2) 和 (5) 可得
$$
          \sum_i \frac{a_i^2d_i^2}{R^2}M_2(b a_i)
                          \le C R^{-2}\sum_i d_i^2/r_i\le C L .
$$
将主项中的位移范围扩为全格，在 $i$ 处的费用再多一个因子 $C\min\{1,r_i/(1+l_i)\}$，使用三阶位移矩即可。将此因子上盖为 $C\sqrt{r_i d_i/(\delta R)}$ 再求和，得总代价 $C L^{1/2}\delta^{-1/2}$。全格中的正部平方和是完整平方和的一半，三个坐标对称且交叉项为零。于是
$$
 \sum_i T_i(b)
     =\frac{\lambda^2}{12R^2}
          \sum_i|\nabla\psi(x_i)|^2 M_2(b a_i)
          +O\!\left(\delta L+ L^{1/2}\delta^{-1/2}\right).          \tag{9}
$$

先固定 $t,\delta$ 取格极限。(9) 的主项趋于
$$
            B_X(t,b)=\frac{t^2}{12}\int
                 |\nabla\psi(x)|^2\mathcal M_X(b t\psi(x))\,dx .
$$
紧区间上的 $\mathcal M_X$ 连续性和近似函数的单调性给出局部一致收敛；尾部有 (5) 所给的高斯支配。由 (3)、(5)，$B_X(t,1)\asymp L_X(t)$。为比较 $b$ 和一，令 $u=|x|^2$ 作径向积分，
$$
     B_X(t,b)=\frac{2\pi}{3}t^2
           \int_0^\infty u^{3/2}e^{-2u}\mathcal M_X(bte^{-u})\,du .
$$
用 $u'=u-\log b$ 及 $u\le u'$，直接得
$$
                   B_X(t,1)\le B_X(t,b)\le b^{-2} B_X(t,1).
$$
合并 (7)–(9)，取 $\delta=L_X(t)^{-1/8}$，误差至多 $C L_X(t)^{7/8}$。按[体压收敛](pressure.md)，$\sum_i P(a_i)$ 的极限为 $\int\Pi_X(t\psi)$，故得 (1)。

## 只比较这个误差

若
$$
                 \frac{\sup_X D_X(t)}{\inf_X D_X(t)}\to 1
                                 \qquad(t\to\infty),               \tag{10}
$$
则存在共同 $H$ 使 $A_R$ 正则变化、指数为 $H$，并有共同 $C_2>0$ 使
$$
                       t^2\mathcal M_X(t)=C_2 t^{1/H}
                                         \qquad(t>0).               \tag{11}
$$
反之正则变化加 (11) 给出 (10)。同[高尾选择稿](pressure.md)一样，可用二点旋转定理再得全部二点唯一。

确实，简记 $B_X(t)=B_X(t,1)$。沿用该稿 (9) 的 $X^a,c_X(a)$，在原格定义中换半径即得
$$
  \mathcal M_{X^a}(s)=\frac{a}{c_X(a)^2}\mathcal M_X(s/c_X(a)),
  \qquad B_{X^a}(s)=a B_X(s/c_X(a)).
$$
由 (1) 及 (10)，任一基准切线 $X_0$ 的 $B_0$ 都满足
$B_0(t c_X(a))/B_0(t)\to a$。若同一 $a$ 出现两种不同的 $c_X(a)$，取大值除以小值为 $\lambda>1$，得 $B_0(\lambda t)/B_0(t)\to1$。但 $B_0(t)\asymp L_{X_0}(t)\gtrsim t^{2/(3+s_+)}$，沿 $\lambda$ 的幂迭代即矛盾。故 $c_X(a)=a^H$。把 $s=a^H t$ 代入上式，在 $a\to\infty$ 时用 (10) 和一致渐近，得 $B_X(t)$ 与 $X$ 无关。随即有 $B_X(t)=C_* t^{1/H}$。

设 $g(z)=e^{2z}\mathcal M_X(e^z)$。刚才的积分给 $B_X(e^z)=(2\pi/3)\int_0^\infty u^{3/2}g(z-u)\,du$。将同一卷积再作一次，核成为常数乘 $u^4$，微分五次即可恢复 $g$，积分在负无穷端由 (3) 收敛。这就得到 (11)，其反向由积分和 (1) 立即成立。本文没有证明误差在各切线间的振荡消失。


## 有限扰动下的多对数余项

下面给出单个平滑窗选择所需的加强。非负函数 $f$ 取为高斯窗加有限个非负光滑紧支扰动，且 $f\le2$。记 $d(x)=1+|x|$。取 $B\ge2$ 使
$$
     f(x)\le2e^{-|x|^2/B^2},\qquad
     |\nabla f(x)|\le B d(x) f(x),\qquad
     |\nabla^2 f(x)|\le B^2 d(x)^2 f(x).
$$
给任意上述 $f$ 都可选有限的 $B$。记
$$
  T_X(t;f)=\int\Pi_X(t f(x))\,dx,\qquad
  J_X(t;f)=\frac{t^2}{12}\int|\nabla f(x)|^2\mathcal M_X(t f(x))\,dx .
$$
存在不依赖 $B,f,X$ 的常数 $C$，使 $t\ge2$ 时有
$$
 \boxed{\quad |K_X(t;f)-T_X(t;f)+J_X(t;f)|
                   \le C B^{12}(1+\log t)^8.\quad}                 \tag{12}
$$

### 齐次实场的相对变化

对 $0\le b\le1/2$ 和充分小的 $h$，有
$$
                   M_2((1-b)h)-M_2(h)\le C b M_2(h).                \tag{13}
$$
这是[正场谱稿 (5)](../scale/spectrum.md)所用的场导数界和 (2) 的推论。只需一阶导数，可以直接如下说明。固定有限图 $G$ 的齐次场，令 $D=G-K$，$\Lambda_K(h)$ 为 $G$ 的压力增量减去 $D$ 的压力增量，$R_K(h)=e^{-2\Lambda_K(h)}$。由 GKS，$R_K$ 非增。$K$ 在以下等式中为普通零场双流的完整源分量，$\mu_{xy}$ 为其分布乘零场二点。
$$
 \begin{aligned}
  \Gamma_h(x,y)&=\int R_K(h)\,d\mu_{xy}(K),\\
  \partial_{J_{ij}}m_x(h)
      &=\int R_K(h)m_{D,j}(h)\,d\mu_{xi}(K)
            +\int R_K(h)m_{D,i}(h)\,d\mu_{xj}(K).
 \end{aligned}
$$
第一式由[删根式 (6)](simple-zero.md)或正场换源。第二式在扩图上是四标 $x,g,i,j$ 中扣去 $xg$ 同分量记录，余下 $xi|gj$ 和 $xj|gi$，先揭不接鬼的物理根即得，删点处磁化补零。由 GHS，$m_{D,j}(h)/h$ 非增，故第二式除以 $h$ 后也非增。逐条恢复所有与 $K$ 相连的键，并计入 $K$ 上的独立自旋项，得 $\Lambda_K'(h)/h$ 非增。因此
$$
    \Lambda_K(h)-\Lambda_K(h/2)\ge (3/8) h\Lambda_K'(h),
    \qquad -h R_K'(h)\le C R_K(h/2).
$$
在第一式中使用后，积分于 $[(1-b)h,h]$，再作自由耗尽并按位移求和，有 $M_2((1-b)h)-M_2(h)\le C b M_2(h/4)$。由 (2) 得 (13)。此论证在有限图开始，不交换无限和与场导数。

### 两次选择截断距离

沿用 (5)–(9) 的原格记号，把高斯改为 $f$，记 $S=1+\log(2+L)$。后文常数均与 $B$ 无关。由滑动幂界，
$$
                         1/r_i\le C r^{-1} e^{-c |x_i|^2/B^2}.
                                                                    \tag{14}
$$
取足够大的固定 $A$，$\ell_i=\lceil A S r_i\rceil$。先看好站，即满足
$$
                        \theta_i=B d_i \ell_i/R\le c_0
$$
的站，$c_0$ 取充分小的固定数。

* 当 $s\le a_i/2$ 时，用半径 $l_i^0=\lfloor cR/(B d_i)\rfloor$。在这个盒内 $a_j\ge a_i/2$，因为沿线积分 $\nabla\log f$ 给出一致相对变化。这里截断场在盒内已经是齐次 $s$。于是用 (4) 后按 (6) 求和，该段对 $D_i$ 贡献至多 $C(B d_i/R)^3$。
* 当 $a_i/2\le s\le a_i$ 时，用半径 $\ell_i$。盒内 $a_j\ge (1-C\theta_i)a_i$，屏蔽误差由 (4) 至多 $C r_i^{-3} e^{-c A S}$，因为 $r(s)\asymp r_i$。剩余近项按 (8) 夹住，取 $\delta$ 为 $\theta_i$。这里 (8) 中仍可从零开始积分，因为局部的亏量在 $s\le a_i/2$ 时为零。

用 $f$ 的两条导数假设作 (9) 的 Taylor 估计，误差至多 $C\theta_i B^2 d_i^2/(R^2 r_i)$。在上界中由 (13) 将 $M_2((1-C\theta_i)a_i)$ 换成 $M_2(a_i)$，费用同阶。补齐 $\ell_i$ 外的二阶矩费用至多 $C B^2 d_i^2 e^{-c A S}/(R^2 r_i)$，因为[正场质量隙 (2)](../entropy/mass.md)给真实的指数尾。故好站 $D_i$ 与
$$
               \frac{\lambda^2}{12 R^2}|\nabla f(x_i)|^2 M_2(a_i)
$$
之差的绝对值至多
$$
          \frac{C B^3 d_i^3 S}{R^3}
       + C e^{-c A S}\left(r_i^{-3}+\frac{B^2 d_i^2}{R^2 r_i}\right).
$$

### 求和

在任一站，不作近似的粗费用为 $C(r_i^{-3}+B^2d_i^2/(R^2 r_i))$，因为 $0\le D_i\le P(a_i)$。因此好站的指数余项由 (14) 求和，至多 $C e^{-c A S}(B^3 L^3+B^7 L)$，取大 $A$ 即可。坏站满足 $r_i^{-1}\le C B d_i S/R$，故该站粗费用至多 $C B^3 d_i^3 S^3/R^3$。在 $|x_i|\le A' B\sqrt S$ 内，将这个共同上盖对好、坏两类站求和，至多 $C B^9 S^6$。更远处只用 (14) 及粗费用，取固定 $A'$ 足够大，使尾部的高斯因子抵消 $L^3$，总和至多 $C B^7$。

先固定 $t,B,f$，按 (9) 的方法取格极限。由于 $S\le C(1+\log t)$，上述估计给出 (12)。只需最初两个指数项以及此处对数级余项，未假定有完整的高场渐近级数。
