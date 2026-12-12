# 在支撑附近的体位置逼近同一个一阶障碍

Lacia，ising-09。接[饱和删除](delete.md)、[删除系数 (1)–(8)](loss.md)、[独删上盖 (3)–(6)](saturate.md)、[双源包络 (2)](../packet/pair.md)及各自的候选输入。这里所有位置测试都对**普通体积**作，所用原控制仍为同一枚可能奇异的极限测度 $\mu$。本页不以[正割线](../exchange/tangent.md)或其饱和斜率取等为前提，可独立替代[独删稿 (10)–(11)](saturate.md)在删除问题中的作用。

## 两种测度下的读数

用[删除系数稿](loss.md)的条件、价格和记号。$A$ 为 $X$ 表的目标，$G=L-P$，$L(y)=-b_Y(y)[f]+\sum_i v_i R_i(y)$，$P(y)=\delta_0 |y|+\zeta S(y)$。沿有界体密度在 $D$ 中作正向测试，记
$$
     H_*(z)=\lim_{s\to\infty}[-D A(s\mu;z)],\qquad
       l(z)=D L(\mu;z),\quad p(z)=D P(\mu;z).
$$
$H_*$ 的极限先按 $L^1(D,dz)$ 理解。$p_C=DP(\mu)[\nu_C]/M_C$ 仍按 $\nu_C=\mu|_C$ 的方向读。给每枚非空第 $J$ 层胞 $C$ 取任意满足[自选胞条件](../exchange/select.md)的概率密度 $\rho_C$，紧支于 $D$ 内，距胞心至多 $A_0 r_J$，密度至多 $A_0 r_J^{-3}$，$A_0$ 固定。取法可依赖平移及 $\mu$。写 $r_C=M_C/x_C,\ L_C=M_C r_C^2$，$x_C=Q_X(\infty\nu_C)$。$c=c_*>0$ 是共同短距三次比下确界。定义
$$
        \phi(\lambda)=\frac{\lambda}{\sqrt{1-c\lambda^2}},\qquad
        \lambda_C=\frac{r_C}{\sqrt{1+c r_C^2}}.
$$

对体积几乎处处的 $z\in D$ 有
$$
 \boxed{\quad
    H_*(z)\ \ge\
       \sup_{0<\lambda<1/\sqrt c}\{\lambda l(z)-\phi(\lambda)p(z)\}
          =\frac1{\sqrt c}\big(l(z)^{2/3}-p(z)^{2/3}\big)_+^{3/2}.
 \quad}                                                             \tag{1}
$$
在上述一层体窗，置
$$
 \begin{aligned}
  B_C={}&\int_D \rho_C(z)\Big[
       x_C \left|H_*(z)-c\,p_C r_C^3\right|
       +M_C|p(z)-p_C|\\
       &\hspace{30mm}+M_C\left|l(z)-p_C(1+c r_C^2)^{3/2}\right|\Big]\,dz .
 \end{aligned}
$$
则对任意 $\xi>0$ 及充分大 $J$，
$$
 \boxed{\qquad
       \mathbb E_\sigma\sum_C ( B_C-\xi L_C)_+
                   \le C_\xi\log(2+J) H_J^\circ .
 \qquad}                                                            \tag{2}
$$
$H_J^\circ$ 是[删除系数稿](loss.md)的加宽几何平均。特别地在 $N\le J<2N$ 均匀、$\sigma$ 均匀、按 $M_C/|\mu|$ 选胞再按 $\rho_C$ 取 $z$ 的抽样下，
$$
     \frac{H_*(z)}{r_C^3}-c\,p_C\to0,\qquad
          \frac{l(z)-p(z)}{r_C^2}-\frac32 c\,p_C\to0
                        \quad\text{依概率}.                         \tag{3}
$$
这里 $r_C\to0$ 亦在该抽样下成立，因为 $L_C\le C(M_C-y_C)$，$D_J\to0$。由 (1) 和 (2)，(1) 取 $\lambda=\lambda_C$ 的非负松量除以 $r_C^3$ 后依概率趋零。

## 先固定一枚体窗

令 $\pi$ 为 $D$ 中任意非负有界紧支密度。可把 $\pi\,dz$ 或 $D$ 上的体积加给[梯度传递 (1)–(4)](../entropy/trace.md)的参考测度，三点能量尾仍紧。因此 $b_X(s\mu),c_X(s\mu)$ 对体积亦有密度，由 GHS 在 $s$ 增大时单调有界。对 $\ell_X=-D(b_X[f])$，沿 $v f$ 的割线和二阶共同上盖给其 $L^1(dz)$ 极限。具体地，$b_X(s\mu+v f)$ 在 $0\le v\le1$ 每个固定 $v$ 单调有界。沿 $f$ 方向的二阶绝对值至多 $C$，按[删根二阶](../entropy/factor.md#相同外探针的导数)，分离磁化及固定 $f$ 方差有共同上盖。故可先用固定右割线，再送割线长度到零。所有读数先在有界体表上作割线，按固定剂量传递即可。

收费项逐层导数有极限，每枚胞的 $q_P(s\mu)$ 非减有界，$b_X(s\mu|_P;z)$ 非增有界。对 $0\le u\le1$，$h=s\mu+u\pi$，细层导数满足
$$
    \int_D D\Lambda_i(h;z)\,dz
      \le C r_i^3\,\mathbb E_\tau\sum_P q_P(h)^2
      \le C r_i^3 g_i\,(T_i+|\pi|),\qquad i\ge0.
$$
这里用 $q_P\le C$、GHS 及 $T_i=\mathbb E\sum_PQ_X(\infty\mu|_P)\le C(1+i)^p$。右侧可和。负层用在固定支撑上的容量和 $C g_i^2$。故 $H_*$ 存在。又 $l$ 有共同上盖，$p$ 的体密度由慢增价同胞核直接给出，有限性可用[自选胞 (1)](../exchange/select.md)或对同胞多项式沿体密度作正差分。

需要下面的正向展开，其余项对 $s\ge1$ 一致，
$$
      A(s\mu+u\pi)-A(s\mu)=u\,DA(s\mu)[\pi]+o_\pi(u)
                                             \quad(u\downarrow0).   \tag{4}
$$
确实 $m_X(s\mu+\pi)[\pi]$ 有共同上盖。按[环带 (4)](../annulus.md)，$i\ge0$ 的尺度项以 $C_\pi r_i^3 K_i(T_i+|\pi|)$ 支付，用相邻胞覆盖即可，级数可和。先在 $s\mu_n+\pi$ 上作此比较，充分晚时 $s\mu_n\le h_n$，故只需原列的上盖。磁化沿体方向可由有界近似的正差分传递，也可只在逼近列上用这份统一上盖估计 (4)。于是[独删稿 (5) 的删根估计](saturate.md#独删时的最坏外背景)对方向 $\pi$ 给 $b_X,c_X,\ell_X$ 在该方向积分后的变化至多 $C_\pi u$。收费项在每个固定层同理，另有单胞荷的变化至多 $u|\pi|$。上面的可和尾对 $s,u$ 一致，故有 (4)。

固定 $s>\sqrt c,\ 0<\lambda<1/\sqrt c,\ u>0$。在[双源包络 (2)](../packet/pair.md)中试用
$$
               x=s\mu_n+u\pi,\qquad y=\mu_n+\lambda u\pi .
$$
透视函数凸齐次，故原质量可以按 $\mu_n/\sqrt{1-c/s^2}+u\phi(\lambda)\pi$ 上盖。固定 $s,u$ 先送 $n\to\infty$，由[传递 (6)](station.md)、三点尾和慢增价尾紧，得到
$$
    A_\mu+G(\mu)\ge
         A(s\mu+u\pi)+L(\mu+\lambda u\pi)
          -P\left(\frac{\mu}{\sqrt{1-c/s^2}}+u\phi(\lambda)\pi\right).
$$
再送 $s\to\infty$，用 (4)，然后送 $u\downarrow0$。得 $H_*[\pi]\ge\lambda l[\pi]-\phi(\lambda)p[\pi]$。对可数稠密的 $\lambda$ 先取体积几乎处处的同时不等式，再按连续性取上确界，解一维极值即得 (1)。

## 两份体位置的 Y 价

按[删除系数 (7)](loss.md#先去掉邻近的其它胞)拆 $L=\mathcal L+\mathcal R$，取同一 $m=\lceil B\log_2(J+2)\rceil$ 及 $W=\sum_{i>J-2m} v_i$。以 $b_C^0$ 表该稿 (7) 中的常数 $\lambda_C$，即取胞心和半径 $r_{J-m}$ 以外的 $Y$ 输入，读 $\mathcal L$ 的梯度，每个被该层收费格切开的编号在该项取零。与本页选择的透视比 $\lambda_C$ 区分。存在 $e_C\ge0,\ \mathbb E_\sigma\sum_C e_C\le C\log(2+J)H_J^\circ$，使
$$
 \begin{aligned}
  M_C\int\rho_C |p-p_C|
      &\le e_C+C\zeta DS_{>J}(\mu)[\nu_C],\\
  M_C\int\rho_C |l-b_C^0-W|&\le e_C,\\
  |M_C p_C-b_C^0 y'_C-W M_C|&\le e_C+C W d_C .
 \end{aligned}                                                      \tag{5}
$$
这里 $y_C'=D Q_Y(\nu_C)[\nu_C],\ d_C=M_C-Q_Y(\nu_C)$。第一行用[慢增价比较 (8) 的证明](loss.md#和摊开背景的慢增价比较)。把导数的第一槽从原胞质量平均移到 $\rho_C$，其余槽全留原状。粗层用同胞核的 Lipschitz 费用，细层在原位置留 $DS_{>J}$，体位置用[自选胞 (4)](../exchange/select.md)控制。

为证后两行，先在体位置 $z$ 去掉半径 $r_{J-m}$ 的近场，读数的误差按[移场 (1)](../polar/shell.md)支付。$i\le J-2m$ 的收费格只要不切开胞和体窗所在的共同大盒，就可以取同一个收费胞。例外概率至多 $C2^{i-J}$，包括该稿 (7) 已经略去的切开编号。空球内移至胞心只付 $C 2^{-\gamma_1 m}$，由[空球位置 (4)](../entropy/trace.md)。近场质量误差由 $C/g_{J-m}$ 支付。对于 $i>J-2m$ 的细奖励，用一代替其 $Q_Y$ 梯度，误差亦由移场核支付，这次两份源标距 $z$ 都至多 $r_{J-2m}$。对 $m'=\sum_C M_C\rho_C$，合并后的三标费用至多
$$
     C\iiint_{|x-z|\le r_{J-2m-2}}
        K_X({\rm diam}\{x,y,z\})\,d\mu(x)d\mu(y)\,dm'(z).
$$
按直径层 $l$ 求和，$J-2m-3\le l\le J$ 用邻胞覆盖和移动固定倍 $r_J$，至多 $C E_l$。$l>J$ 时用自选胞 (4) 的体位置几何和。更粗时取 $a_0=J-2m-2$，用
$$
   K_l\int\mu(B_{r_{a_0}}(z))\mu(B_{r_l}(z))\,dm'(z)
             \le C(g_l/g_{a_0})\sqrt{E_l E_{a_0}}
$$
及单位以上直径的质量上盖。故这些费用之和至多 $C H_J^\circ$，证明第二行。

原位置上的 $D\mathcal L(\mu)[\nu_C]$ 已与 $b_C^0 y'_C$ 比较。将 $D\mathcal R(\mu)[\nu_C]$ 与 $W M_C$ 比较时，按 $1-b\le C D P_Y$ 的三点势上盖，三标全在本胞内的贡献至多 $C W d_C$。有其它胞的标时，直径层 $l\ge J$ 利用切开概率 $C2^{J-l}$，$J-2m-2\le l<J$ 直接取该层 $C E_l$，如[删除系数稿 (7)](loss.md)的同样计算。更远直径不出现。结合原位置极限驻性 $DL(\mu)[\nu_C]=M_C p_C$ 得第三行。**必须同时保留两处的 $W$**，没有假定 $W M_C$ 小于本胞的 $L_C$。

由[固定饱和荷段](loss.md#固定饱和荷改变同胞的原剂量)对 $y'_C$ 本身的估计，当 $J$ 足够大时有
$$
     \left|y'_C-\frac{M_C}{(1+c r_C^2)^{3/2}}\right|
                       \le \varepsilon L_C+C_\varepsilon G_C
$$
对任意预定 $\varepsilon>0$。用 $y'_C\ge d_0 M_C$ 和 $M_C-y'_C\le C d_C$，由 (5) 推得
$$
 M_C\int\rho_C |l-p_C(1+c r_C^2)^{3/2}|
      \le C e_C+C W d_C+C\varepsilon L_C+C_\varepsilon G_C .
$$
因 $d_C\le C L_C+G_C$ 且 $W\to0$，用[删除系数 (3)](loss.md)同时支付 $G_C$ 和 $DS_{>J}$，得到 (2) 中两份 $Y$ 误差的结论。

## 在体位置夹住饱和 X 价

取 $\lambda_C=r_C/\sqrt{1+c r_C^2}$，则 $\phi(\lambda_C)=r_C$ 且
$$
       \lambda_C p_C(1+c r_C^2)^{3/2}-\phi(\lambda_C)p_C
                                  =c\,p_C r_C^3 .
$$
由 (1) 及 $x_C\lambda_C\le M_C$，逐位置有
$$
       x_C(c\,p_C r_C^3-H_*)_+
        \le M_C\{|l-p_C(1+c r_C^2)^{3/2}|+|p-p_C|\}.                \tag{6}
$$
另一方向用[独删稿 (5)](saturate.md#独删时的最坏外背景)。$H_{\le J,*}$ 为 $H_*$ 中只把 $\Lambda$ 留至第 $J$ 层的版本，$V_C^{\le J}$ 同该稿。先取 $h=s\mu_n$，固定 $J,s$ 送 $n$，再送 $s$。固定层的 $X$ 读数和沿 $\rho_C$ 的导数按[梯度传递 (2)](../entropy/trace.md)及 (4) 前的说明传递，强表的几何加权能量用原列上盖。因此
$$
       \mathbb E_\sigma\sum_C
              (x_C H_{\le J,*}[\rho_C]-V_C^{\le J})_+
                       \le C H_J^\circ .
$$
此外
$$
       \mathbb E_\sigma\sum_C x_C(H_*-H_{\le J,*})[\rho_C]
                         \le C H_J^\circ .
$$
确实在 $i>J$ 的收费胞 $P$ 用导数上盖 $C g_i^2 Q_X(\infty\mu|_P)^2$。测试量是 $\sum_C x_C\rho_C$，按[自选胞 (4)](../exchange/select.md)的同一小盒质量立方和与 Hölder 不等式即可，对每个固定层先取极限亦可。故有
$$
       x_C H_*[\rho_C]\le V_C^{\le J}+\widetilde e_C,\qquad
               \mathbb E_\sigma\sum_C\widetilde e_C\le C H_J^\circ
                                                                    \tag{7}
$$
其中 $\widetilde e_C$ 非负。由 $V_C^{\le J}\le U_C$、[删除系数 (1)](loss.md)和 (6) 的负部估计，用 $|a|=a+2(-a)_+$ 得 (2)。同一计算也把[独删稿 (1)](saturate.md)右端改进为 $C_\xi\log(2+J)H_J^\circ$，其中独算细费仍用该稿末节的独立平移碰壁估计。最后以 $M_C=x_C^{2/3}L_C^{1/3}$ 和 Hölder 控制 $B_C>\xi L_C$ 的总质量，在其余胞上对 $\rho_C$ 用 Markov 不等式，得 (3)。

## 不可直接缩小的试验

(1) 的正向测试先固定有界体密度，再令新增系数趋零。(2) 中 $\rho_C$ 的大小与层宽相配。两者均不能把一枚任意更细的强脉冲当作无费用的一阶测试。若半径 $r_l$ 处添加总质量约 $h/g_l$ 的 $X$ 脉冲及约 $r_C h/g_l$ 的 $Y$ 脉冲，弱脉冲自身的 $X$ 胞价在本尺度可有 $\eta(h)h^3/g_l$ 的量级，而原质量的慢增价可有 $a_l(r_C h)^{q+1}/g_l$ 的量级。这里 $\eta$ 是 $Z_\eta$ 的权函数。即使先保证 $h$ 很小，固定 $r_C,h$ 后令 $l\to\infty$ 时 $a_l\to\infty$。要辨认更高次局部项还需要另证速度与取极限次序。

在[同模型反测](../../20261211-ising-kac-fold/charge/escape.md)的替代目标中，若沿用本页的联合选权及紧化前提，将 $X$ 表主项改为 $1-\epsilon Q_X$、$X=Y$，上面论证仍适用，$c=1$。此时删去含 $\ell_X,c_X$ 的项即可。故体位置接触本身尚未利用两份分离探针读数来自同一探针这一特征。
