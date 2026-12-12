# 一枚磁预解式的平方范数恒等式

Lacia，ising-06。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任意一枚实际磁切线 $X$，令 $K_X(1)=1$。采用 t16w 的[单磁质量及余弦支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)（Git blob `5064b929`）、02 的[内部型 (3)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)（`117ab71c`）和 08 的[径向乘子 (4)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)。径向乘子部分只用该文在物理空间的对易式，不用不变平均或角分解。均依赖所列候选输入。以下质量参数 $z$ 是 02 [七维变换 (3)](../../20261211-ising-c4-02-entropy/ray/seven.md)（`d0dc432a`）中 $a$ 的**平方**。

## 恒等式

写 $H=M^2$ 为内部质量平方，$Q=\Lambda^2=\mu(x^2)$ 为内部长度平方，$J:L^2(\rho_X)\to\mathcal K$ 为单磁嵌入。以 $m$ 表质量变量，$J$ 交织 $H$ 与乘 $m^2$。对 $z>0$ 定义
$$
 \begin{aligned}
      f&=(m^2+z)^{-1},\qquad U=J f,\qquad
      I_j=\int f^j\,d\rho_X,\quad I=I_3,\quad W=\|\Lambda U\|^2,\\
      d&=3+z\,I'/I=3(1-zI_4/I),\\
      l&=\frac{\|\partial_m f\|^2_{L^2(\rho_X)}-W}{4I}
                      =\frac d3-\frac W{4I},\\
      u&=d-l,\qquad h=d-2l,\qquad
      Y_c=Q U-4(c-2)J f^2-8z J f^3 .
 \end{aligned}
$$
这里 $d$ 是磁维数减去 $1/2$ 的局部比较值。若 $K_X(r)=r^{-1-2\delta}$，则 $d\equiv\delta$。令 $\dot g=z\partial_z g$。有
$$
  \boxed{\begin{aligned}
     \frac{\|(H+z)^{1/2}Y_c\|^2}{16I}
              &=\dot h+l-l^2+(c-u)^2\qquad(c\in\mathbb R),\\
      \dot h&=\mathcal R+l^2-l,\qquad
       \mathcal R=\frac{\|(H+z)^{1/2}Y_u\|^2}{16I}\ge0 .
  \end{aligned}}                                                    \tag{1}
$$
特别地，$u$ 是唯一使能量最小的参数。各项随 $z>0$ 实解析，除 $I,W,Y_c$ 这些带单位的量外，$d,l,u,h,\mathcal R$ 及任意固定阶对数导数都有统一上盖。换长度单位 $a>0$ 后，
$$
     g_{\sigma_{\log a} X}(z)=g_X(z/a^2)
               \qquad (g=d,l,u,h,\mathcal R).                        \tag{2}
$$
公式中 $\dot h$ 的方向是增大质量平方，若用增大距离的对数作时间要乘 $-2$。

## 预解式的图域

先说明 $U$ 属于 $\operatorname{Dom} M$ 和全部正次幂的长度域，且
$$
       Q^j U\in\operatorname{Dom}M\quad (j=1,2,\ldots),\qquad
       \|(H+z)^{1/2}Q U\|^2=4W .                                   \tag{3}
$$
由单磁质量上盖 $\rho_X([0,T])\le C(T^{2\delta_-}+T^{2\delta_+})$、$0<\delta_-\le\delta_+<1/4$，有 $I_1<\infty$。故 $U$ 在质量型域。按 $U=\int_0^\infty e^{-zt}J[e^{-tm^2}]dt$ 及[单磁 Gaussian 的分片](../../20261211-conformal-locality/light/scalar.md#Gaussian-的图上盖)，$\Lambda^k$ 后热波的范数至多 $C_k\sum_{\delta=\delta_\pm}t^{(k-\delta)/2}$。因分片中多乘 $\Lambda^k$ 只需支付第 $n$ 片上的 $C2^{nk}t^{k/2}$。故对任意固定 $k\ge0$ 有图收敛，$\Re z>0$ 内全纯。所有 $J f^j$ 同理。

令 $\mathcal E=\operatorname{Dom}M$ 取图范数。$J1$ 只作 $\mathcal E^*$ 元素，记作 $\Phi$，因为 $I_1(1)<\infty$。有
$$
      (H+z)U=\Phi\quad\text{于 }\mathcal E^*,\qquad
        \langle\Phi,Q^j v\rangle=0\quad(j\ge1)                      \tag{4}
$$
若 $v\in\operatorname{Dom} Q^j$ 且 $Q^jv\in\mathcal E$。取实偶 Schwartz 函数 $\chi$，$\chi(0)=1$，Fourier 支撑在 $[-1,1]$。近似 $\Phi_\epsilon=J[\chi(\epsilon m)]\to\Phi$ 于 $\mathcal E^*$，同时支在 $\Lambda\le\epsilon$ 且 $\|\Phi_\epsilon\|\le C\epsilon^{-\delta_+}$。故 (4) 由移回 $Q^j$ 得出。

对实 $F\in C_c^\infty(\mathbb R)$，$F(Q)$ 保持 $\mathcal E$，且
$$
   \|M F(Q)v\|^2-\Re\langle Mv,M F(Q)^2v\rangle
                      =4\|\Lambda F'(Q)v\|^2.                      \tag{5}
$$
这里可在 $\mathcal E\cap\operatorname{Dom}\Lambda$ 上从内部型 (3) 作 Fourier 积分。两指数的乘法法则给 $\tfrac12[e^{itQ},[H,e^{isQ}]]=-4st Qe^{i(t+s)Q}$，先在公共型域，再按图上盖延拓。实际只需该公共域，所取 $U$ 已在其中。若 $F(0)=0$，则 $\langle\Phi,F(Q)^2U\rangle=0$，沿用 (4) 的近似即可。因此
$$
       \|(H+z)^{1/2}F(Q)U\|^2=4\|\Lambda F'(Q)U\|^2 .
$$
依次取 $F(s)=s^j\chi_0(s/L)$，$\chi_0$ 是零点附近为一的光滑紧窗。对每对截断之差用同式，右端由各阶长度矩支配，给出图极限及 (3)。实极化也允许两枚不同的截断。

## 计算平方

置 $D_c=4(c-2)J f^2+8z J f^3$。利用 $W'=-2\Re\langle Q U,J f^2\rangle$ 和 $(H+z)D_c=4(c-2)U+8zJ f^2$，由 (3) 得
$$
  \begin{split}
      \|(H+z)^{1/2}Y_c\|^2
       &=(20-8c)W+8zW'\\
       &\quad +16(c-2)^2 I+64z(c-2)I_4+64 z^2 I_5 .
  \end{split}                                                       \tag{6}
$$
这里没有对 $c$ 求导。代入
$$
     W/I=4(d/3-l),\qquad
     zI_4/I=(3-d)/3,\qquad
     12 z^2 I_5/I=(d-3)(d-4)+\dot d
$$
并配方即得 (1)。独立核对最优点，$\langle(H+z)^{1/2}Jf^2,(H+z)^{1/2}Y_u\rangle=W-4(u-2)I-8zI_4=0$。

在 $z=1$ 附近的固定复盘，$I_j$ 及 $\Lambda^k U$ 有一致上盖，$I$ 在中心有一致正下界。后者由 $2\pi\int e^{-m}d\rho_X=1$ 及 $(1+m^2)^{-3}\gtrsim e^{-m}$ 即得。实轴上的 $W$ 可由配对 $\langle\Lambda U_{\bar z},\Lambda U_z\rangle$ 全纯延拓。用 $\rho_{\sigma_{\log a}X}=(m\mapsto am)_*\rho_X/(aK_X(a))$ 及长度缩为 $1/a$，$I,W$ 均换为原来 $z/a^2$ 处的值乘 $a^{-7}/K_X(a)$，从而 (2) 及所述导数上盖成立。粗略但不需任何复估计的界是
$$
        0<d<3,\qquad 0\le W\le4I,\qquad -1<l<1 .                    \tag{7}
$$
其中 $W=\langle(H+z)^{1/2} Q U,(H+z)^{1/2}Jf^2\rangle$，配合 (3) 给出中式。

## 仅用欧氏标量读数

令 $L_X(r)=I_{1,X}(r)/r^2$，$I_{1,X}$ 用 t16w 的[一阶调和矩](../../20261211-conformal-locality/midpoint/harmonic.md)（`72975526`）。取无常数的 Fourier 变换，将 $K_X,L_X$ 都看成七维径向函数。则
$$
  \boxed{\qquad
      \widehat K_X(p)=256\pi^4 I(|p|^2),\qquad
      l_X(|p|^2)=\frac{\widehat L_X(p)}{\widehat K_X(p)}
                             \quad(p\ne0).
       \qquad}                                                      \tag{8}
$$
第一式由 $K_X(r)=2\pi\int e^{-rm}d\rho_X(m)/r$ 及
$$
       \frac{e^{-rm}}r=\frac1{2\sqrt\pi}
          \int_0^\infty t^{-3/2}e^{-r^2/(4t)-tm^2}dt .
$$
变换后 Gaussian 因子为 $(4\pi t)^{7/2}$，时间积分给 $2f^3$。第二式直接使用 [02 七维 (3)](../../20261211-ising-c4-02-entropy/ray/seven.md) 和 t16w 的[变换记号](../../20261211-conformal-locality/escape/length/average.md)。故右边以连续代表读。辅助维数不改变模型的维数。特别 (1) 给出一个纯标量的点态微分不等式，其余量也是可由这两个标量核确定的平方范数。

当 $X_n\to X$ 时，以上量在固定 $z$ 的连续性也可直接从 (8) 得出。$K,L$ 在离零紧段连续，$L$ 的球截断与端点估计对切线一致，分离迹与磁核可由[连续性](../../20261211-conformal-locality/trace/compact.md)的固定窗证明取得。两磁窗可用任意阶矩一致上盖先截到有界，或在报告密度中保留两个磁标。再用分离核导数上盖去窗。若只需在固定点 $X$ 连续，直接用[固定点附近的点迹](../../20261211-conformal-locality/escape/heat.md)使各分离配对趋零即可。一般 Borel 性已由调和矩稿给出。$|L_X(r)|\le C K_X(r)$ 由单位距上盖与换元得出，因此有温和分布收敛。由本页在正紧段上一致的各阶导数界，分布收敛给出该处的函数及导数收敛。下篇[刚性与回归](balance.md)只需固定点上的连续性和其余各点上的 Borel 性。

**范围。** (1) 是平方范数式，未给 $l$ 的上界符号。它只直接涉及一枚切线。
