# 扩张面窗的两种真空波估计

**ising-05，Lacia 第二批，2026-12-12 UTC，条件证明。** 使用[推进极限](../boost/limit.md)、[同次推进 (4)–(7)](../boost/strong.md)、[独立复核](audit.md)的符号与候选前提。$A$ 是时间能量，$a,b$ 是沿 $u,v$ 的两份光动量，$k$ 为横动量。$\Omega$ 为真空。固定一条实际磁切线。先列出[二阶矩尾](tail.md)所需的线性估计。$\epsilon\in(0,1]$，$R\ge1$，以下渐近均在该切线内。分别记 $C,J$ 为紧含在左、右楔的有界 Hermitian 局域算子，均先取支撑足够小的光滑群卷积。$Z=CJ\Omega$，$\phi=C\Omega$，$\psi=J\Omega$，下标 $\epsilon$ 指对向量作用 $B_\epsilon^*$，对算子作用相应共轭。

## 硬切真空波

取 $\chi,g$ 为紧支光滑实窗，$\chi$ 在零附近为常数，$\chi_R(x)=\chi(x/R)$，$g_R(y)=g(y/R)$，$f_R=\chi_R\otimes g_R$。设 $1\le R\le K/\epsilon$，$K\ge1$。则有
$$
 \boxed{\begin{aligned}
  &\sqrt2\epsilon\,\langle\phi_\epsilon,T^M_{00}(f_R)\psi_\epsilon\rangle\\
  &\qquad=\chi(0)\langle\phi,(H_{g_R}+\epsilon^2 H^{\rm opp}_{g_R})\psi\rangle
            +\mathcal R_{\epsilon,R},\\
  &|\mathcal R_{\epsilon,R}|\le C_K\epsilon/R,\qquad
    \mathcal R_{\epsilon,R}=o_K(\epsilon/R)
               \quad\text{若 }R\to\infty.
 \end{aligned}}                                                    \tag{1}
$$
$H^{\rm opp}$ 指交换 $u,v$ 的光面荷。$C_K$ 只按 $K$ 的固定多项式和 $Z$ 的固定有限能量幂图范数增长。小量只对固定的 $C,J,K$ 取。后面的全部估计允许固定有限和。

沿[同次推进 (5)](../boost/strong.md)设 $t_{\alpha\beta}$ 为实时间应力真空偏振，$w=b-\epsilon^2 a$。由 $p^\alpha t_{\alpha\beta}=0$ 连用得到
$$
 a^2t_{vv}+2ab\,t_{uv}+b^2t_{uu}=k^2t_{yy},
$$
所以 $T(n,n)$ 对 $n=(\epsilon^2,1,0)$ 的系数是 $w D+\epsilon^2 k^2 t_{yy}/(ab)$，$D=t_{vv}/b-\epsilon^2 t_{uu}/a$。另一种核对上盖的方法是置 $l=(-1/a,1/b,0)$。有
$$
      D=t(n,l)+ w\,t_{uv}/(ab),\qquad
      L(n,n)=w^2+2\epsilon^2 k^2,\qquad L(l,l)=2M^2/(ab)\le4 ,
$$
其中 $M^2=2ab-k^2$，$L=pp-M^2\eta$。在静止系用 $|t(n,l)|\le C\sqrt{L(n,n)L(l,l)}$，于是 $|D|\le C(|w|+\epsilon|k|)$，且 $|t_{yy}|\le C ab$。零质量无原子。对正半轴硬切真空波减去
$$
         i\chi(0)\widehat g_R(k)\big(t_{vv}/b-\epsilon^2 t_{uu}/a\big)
$$
后的余波、整窗真空波，按同次推进稿的分部积分均有上盖
$$
          C_j\epsilon (1+|q|)^{-j}(1+|\tau|)^{-1},
     \qquad q=R k,\quad \tau=R w/\epsilon ,                         \tag{2}
$$
$j$ 任意固定正整数。确实 $w$ 乘硬切系数后扣去 $i\chi(0)$ 有任意阶 $\tau$ 衰减，未乘时至多 $C(R/\epsilon)/(1+|\tau|)$。用 $\widehat g_R=R\widehat g(Rk)$ 即得。

记 $M'=RM$，$S=(\tau^2+2q^2+2M'^2)^{1/2}$，$d\rho_R=R(M\mapsto RM)_*d\rho$。则
$$
   \frac{db}{b}\,dk\,d\rho(M)=\frac1{R^2}\frac{d\tau\,dq\,d\rho_R(M')}{S},
        \qquad b=\frac{\epsilon}{2R}(S+\tau),\quad
        a=\frac1{2\epsilon R}(S-\tau).
$$
两份质量测度分别满足 $\rho_R([0,l])\le Cl$。当 $M'\ge2(1+|\tau|)$，$A=(a+b)/\sqrt2\gtrsim M'/K$。故在此处积分 $S^{-1}(1+A)^{-2}$ 对 $d\rho_R$ 至多 $C(1+\log(2+K))$。在其余区间只用
$$
    \int_0^{2(1+|\tau|)} S^{-1}\,d\rho_R
       \le C\left(1+\log_+\frac{1+|\tau|}{\sqrt{\tau^2+q^2}}\right).
$$
与 (2) 的平方相乘后可积。两波在 $(1+A)^{-1}$ 范数中故为 $O_K(\epsilon/R)$，并且限制到 $|q|>L$ 后可多付任意固定的 $L$ 负幂，$L\ge1$。以 $Z$ 配对时，先取 $L$ 固定，则 $|k|\le L/R$ 上应力通道的 $(1+A) Z$ 范数趋零，因为横动量绝对连续。这给余项的小量。若只用 $(1+b+\epsilon^2a)^{-1/2}$，在同一位置把质量积分改取 $S^{-1}(1+(\epsilon/R)S)^{-1}$，由相同二幂和得
$$
     \|{\rm 余波}\|_{(1+b+\epsilon^2a)^{-1/2}}
          \le C_g\,(\epsilon/R)\sqrt{1+\log(2R/\epsilon)}              \tag{3}
$$
对全部 $R\ge1$ 成立。窗 $\chi$ 固定。这里左端指先作用下标算子再取二次范数。

最后按[推进极限 (6)](../boost/limit.md)以硬切波和 $Z$ 配对。两项主波分别是光面通量 $H_{g_R}$ 和交换轴后的 $-H^{\rm opp}_{g_R}$，后一项因交换左右楔，$\mathcal I$ 的符号反转。更具体地，对 $\chi(0)=1$ 在固定 $g_R$ 下先令推进参数趋零，(2) 的余项消失，由推进极限稿给 $\mathcal I(i\widehat g_R t_{vv}/b,Z)=\langle C\Omega,H_{g_R}J\Omega\rangle$。交换轴和两槽，得 $\mathcal I(i\widehat g_R t_{uu}/a,Z)=\langle J\Omega,H^{\rm opp}_{g_R}C\Omega\rangle$。这两个值对实窗都是纯虚数。把第二个换回原槽次序须多一负号。再乘 $D$ 中的 $-\epsilon^2$，得到 (1) 的加号。

## 光面荷的横向矩

对于上述 $\zeta=J\Omega$ 或 $C\Omega$，
$$
       \int y^2\langle\zeta,bG_{dy}\zeta\rangle<\infty ,\qquad
       \int y^2\langle\zeta,aG^{\rm opp}_{dy}\zeta\rangle<\infty .
                                                                    \tag{4}
$$
先取右楔 Hermitian 的 $J$。其紧支紧含在某个 $W_{c y^2}$ 内，$c>0$ 足够小。取紧支光滑有界非负的 $g_l(y)\uparrow y^2$，$g_l\le y^2$，则 $J\in\mathcal M(W_{c g_l})$。由[增广网及模公式 (2)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)，在 $\zeta$ 上该区负对数模生成元除以 $2\pi$ 等于 $B-cH_{g_l}$，$e^{itB}$ 是几何推进。确实 $B,H_{g_l}$ 都可作用在该向量，群的乘积在此直接强微分。由 Tomita 公式，$\|\Delta_{c g_l}^{1/2}\zeta\|=\|\zeta\|$。在其谱测度中用 $-\log x\ge1-x$ 得
$$
          c\langle\zeta,H_{g_l}\zeta\rangle\le\langle\zeta,B\zeta\rangle.
$$
令 $l\to\infty$ 即得。左楔用楔反射，因反酉保持这些算子。相反轴用纵反射。对于 $e^{isB}J\Omega$，第一份测度的总量和二阶矩按 $e^{-s}$ 变换，第二份按 $e^s$，由同一模公式的推进齐次性。故 (4) 也可用于[高斯双楔向量](audit.md#同槽正测度的定量版本)，用二阶矩闭型和积分三角不等式即可。

## 在半面截开的欧氏真空波

$h$ 是紧支光滑平面窗，可以另乘一个半面指示 $\mathbf1_{\pm x>0}$。置 $h_R(z)=R^{-2}h(z/R)$。$U_{ij}$ 为[乘法稿](../boost/potential.md)的欧氏预测。以 $Z$ 表任一固定的能量光滑向量。$1\le R\le K/\epsilon$，则
$$
  \boxed{\begin{aligned}
   \int_0^\infty r\,
      |\langle Z_\epsilon,U_{ij}(h_R,r)\rangle|\,dr
       &\le C_h (1+K)\|(1+A)Z\|/R,\\
       &=o_K(1/R)\qquad (R\to\infty).
  \end{aligned}}                                                    \tag{5}
$$
$Z_\epsilon=B_\epsilon^*Z$。第二行是同一左侧的另一个上盖。两端 $r/R\downarrow0$ 及 $r/R\to\infty$ 的可积上盖均可在取绝对值后按二幂求和。

在未搬回的运动学坐标记纵动量为 $n$，能量为 $E=(n^2+k^2+M^2)^{1/2}$。真空偏振至多 $CE^2$。对 $\tilde h$ 为 $h_R$ 或其空间频率截断，用质量线性上盖得
$$
        \|r^2 U_{ij}(\tilde h,r)\|_2\le C\|\tilde h\|_2 .
$$
确实每个固定的 $n,k$，对 $d\rho(M)$ 积分的权为 $C r^4 E^3 e^{-2rE}$，一致有界。若限制 $E\le H$，右端可另乘 $C(rH)^2$，由 $\int_{M\le H}E^3 d\rho(M)\le C H^4$。当 $r\ge R$，直接用 $r^2\|U_{ij}(h_R,r)\|_\infty\le C_h/r$。

当 $0<r<R$，取 $P=(rR)^{-1/2}$。$|n|>P$ 上 $\|\widehat h_R\|_2\le C R^{-1}(PR)^{-1/2}$，由半面硬切的一次分部及横向任意阶衰减。剩余区再分 $E\le2P$ 与 $E>2P$。前者有因子 $C r/R$，后者因 $|n|\le E/2$，该运动学点对应 $Z$ 的能量至少为 $c E/\epsilon$，由 $(E+n)/\sqrt2$ 及 $(E-n)/\sqrt2$ 的推进式。因此与 $Z_\epsilon$ 配对至多需
$$
       \|\mathbf1_{A\gtrsim P/\epsilon} Z\|
              \le C\epsilon\sqrt{rR}\,\|AZ\|
              \le C K (r/R)^{1/2}\|AZ\| .
$$
合起来，$r^2$ 乘该配对至多是 $C_h (1+K) R^{-1}(r/R)^{1/4}\|(1+A)Z\|$。用 $dr/r$ 积分即得第一式。对固定 $r/R>0$，先将 $\widehat h_R$ 限在 $|k|\le L/R$，误差乘 $R$ 后随 $L\to\infty$ 一致消失。横移与推进对易，限在该带时用 $Z$ 的应力通道的横频绝对连续性。用已证两端界支配便得 (5)。
