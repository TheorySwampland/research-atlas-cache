# 另一光向能量的分离估计

**第三批，候选条件证明。** 用[反对称余量 (1)、(9)](current.md)、[共同图 (2)](lorentz.md)、本端[推进图 (2)](../action/graph.md)，及 t16x [交换差 (1) 和图估计](../../20261211-ising-kac-fold/path/commute.md)、[有序乘积 (1)–(3)](../../20261211-ising-kac-fold/path/product.md)的候选输入。特别要用 $\|A L_f(1+A)^{-2}\|<\infty$ 于光滑紧支 $f$，不只用一次乘积的普通范数。全在任意一枚实际磁切线上工作。

## 测试与单位

沿用[共同图稿](lorentz.md)的符号。取 $\psi$ 为固定 Poincaré 光滑向量，$u=B_\epsilon^*\psi$，$0<\tau=\sqrt2\epsilon\le1$，
$$
     M_0=A-n\ge0,\qquad B_\epsilon M_0 B_\epsilon^*=\tau a,\qquad
     T_f=\tau B_\epsilon L_f B_\epsilon^* .
$$
$M_0$ 不是面标记。写 $\mathcal V=\operatorname{Dom}\sqrt A$。以下取实面权，内积右线性，配对取实部。凡所用权均为光滑紧支函数或仿射函数或它们的和。在仿射权上用实际生成元 $L_{Y_i}=B_i$，$L_1=A$。设
$$
 \begin{aligned}
   B(f,g)&=\tau^2\Re\langle L_g u,M_0 L_f u\rangle
                       =\tau\Re\langle \sqrt a\,T_g\psi,\sqrt a\,T_f\psi\rangle,\\
   Q(g,f)&=\tau^2\Re\langle L_g u,[M_0,L_f]u\rangle,\\
   P(f,g)&=\tfrac12(Q(f,g)+Q(g,f)).
 \end{aligned}                                                       \tag{1}
$$
$B$ 为对称非负二次型。按所引图界，各项有意义，$Q$ 为一份双交换差的一半。另有
$$
  \begin{aligned}
   B(f,g)-Q(g,f)&=\tau^2\Re\langle L_g u,L_f M_0 u\rangle,\\
   Q(g,f)-Q(f,g)&=\tau^2\Re\langle M_0 u,[L_g,L_f]u\rangle .
  \end{aligned}                                                      \tag{2}
$$
最后交换差用弱配对。第二式只需 $M_0 u$ 的光滑性。

尺度 $d$ 的单位窗指以 $d$ 换元后支在固定有界区内、有限阶光滑范数有共同上盖的实窗，允许任意平移。在下文用到的阶数足够大时固定即可。所引图估计允许固定共同支撑上这样的半范数。也可用闭图定理，从任意固定光滑窗的算子估计得到有限阶依赖。换元后仍须对切线一致，此处用所引稿的共同壁臂、统一条件矩和局部应力上盖。具体到 $[A,L_f]$，其证明只需该稿 (2)–(6) 的刚体线性项与二次余项，均由固定片上有限阶导数控制。由单位换元，若 $t=\min(d,\tau)$，有
$$
 \|L_f u\|\le C t^{-1},\quad \|A L_f u\|\le C t^{-2},
 \quad\|D L_f u\|\le C t^{-3/2},\quad
 \|L_f M_0u\|\le C\tau t^{-1}.                                    \tag{3}
$$
确实在新单位下两生成元分别为 $d A,d L_f$，$A^j u=O(\tau^{-j})$，$A^j M_0u=O(\tau^{1-j})$，第三式用二次插值。$B_i u$ 亦有 $O(\tau^{-1})$ 普通范数及 $O(\tau^{-3/2})$ 物理梯度上盖，因其共轭在 Lorentz 代数内的系数至多 $O(\epsilon^{-1})$。

## 分离双交换差

若 $f,g$ 是同一尺度 $d$ 的两个单位窗，支撑距离有 $c d$ 下界，且相对距离上盖 $C d$，则
$$
 \boxed{\quad |P(f,g)|\le C\tau^{p-1}d^{-p}\qquad(d\ge\tau).\quad}   \tag{4}
$$
此外，若 $d\ge1$，$f$ 支在中心 $o$ 周围的固定倍 $d$ 片，$\chi$ 为同尺度单位窗，在此片及其 $c d$ 余量内为一，$g=1-\chi$ 或
$g=(Y_i-o_i)(1-\chi)/d$，则 (4) 仍成立。后一版本的常数可再乘 $C(1+|o|)$。

先说明所用一重交换差上盖。两权在 $d$ 单位下均紧支，或其中一枚为上述两种外权时，速度相消。对任意 $w\in\mathcal V$，由[三阶余量 (1)](current.md)换元，
$$
      |\langle w,[L_g,L_f]u\rangle|
       \le C d^{-p}t^{p-1}\|Du\|
                     \big(\|Dw\|+t^{-1/2}\|w\|\big).               \tag{5}
$$
这里两权按新单位读，外权亦然。$d^{-p}t^{p-1}=d^{-1}(t/d)^{p-1}$ 的一次长度来自两笔物理梯度。平移中心时仿射部分在新坐标是相对该中心的一次权，按群的平移协变，未在 (5) 的常数中加入中心位置。对于外权 $g$，(3) 最前和第三个上盖也成立，常数可乘 $C(1+|o|)$，用仿射减紧支，及 $d\ge1$ 即得。

取一枚同尺度的紧支单位窗 $h$，在 $f$ 附近为一，和 $g$ 的支撑有 $c'd$ 的余量。先处理 $Q(g,f)$。分解
$$
     [M_0,L_f]=[L_h,L_f]+[L_{1-h},L_f]-i L_{\partial_x f}.
$$
第二项与 $L_g u$ 的配对按 (5) 直接上盖。第三项的实部由 $[L_g,L_{\partial_x f}]$ 的配对除以二控制。乘回 $\tau^2$，第二项至多 $C\tau^{p-1}d^{-p}$，第三项再小 $O(\tau/d)$ 倍。第一项有
$$
 \begin{aligned}
 \Re\langle L_g u,[L_h,L_f]u\rangle
    &=\Re\langle L_f u,[L_h,L_g]u\rangle
                   -\Re\langle L_h u,[L_f,L_g]u\rangle .
 \end{aligned}                                                       \tag{6}
$$
右边各交换对均互隔，按 (5) 和 (3) 给相同上盖。最后由 (2)、(5) 取 $w=M_0u$，得 (4)。外权的未截区域不要求与内片各点的相对距离有固定上盖，因 (5) 已含外尾。

核对 (6) 的定义域。紧支时 $L_j u\in\operatorname{Dom}A$，将两个外部 $L$ 向输入移即可。$g$ 含仿射权时，$L_g u$ 仍在 $\operatorname{Dom}A$。$L_g L_f u$ 或 $L_g L_hu$ 只需 $\mathcal V^*$ 意义。确实按[共同图稿](lorentz.md)的预测延拓，在光滑槽配对上有
$$
          L_g L_j u=L_j L_g u+[L_g,L_j]u\in\mathcal V^*,
                                                \quad j=f,h ,
$$
末项用 (5)。紧支及常数部分已经可作用，故只剩一份实推进生成元的转移。设 $B_i z$ 在光滑测试意义有 $\mathcal V^*$ 代表，$z\in\mathcal V$。推进群在 $\mathcal V$ 和其对偶上均强连续，由能量锥及共轭后能量至多乘 $e^{|s|}$。在光滑槽上积分微分式，得到 $e^{is B_i}z-z$ 在 $\mathcal V^*$ 中为 $i e^{itB_i} B_i z$ 的积分，光滑槽在 $\mathcal V$ 稠密。对两枚这样的 $z$ 用群的酉性和该差商，即可在配对中转移 $B_i$。取 $z=L_f u,L_h u$，得到 (6)。此处不要求 $L_f u$ 属于 $B_i$ 的普通算子域。

## 极小片的尾

为把 (4) 用于贴对角分布，还要有 $d<\tau$ 的局部版本。取中心 $o$，第一权在距中心固定倍 $d$ 内，第二权也在此范围或为 $1-h$。若二者支撑仍互隔 $cd$，则 (5) 可将 $\|Du\|$ 换为
$$
      m_d(o)=\|(1+|Y-o|/d)^{-\ell}D u\|,\qquad 1<\ell<2p-1 .
$$
证明只需[三阶余量 (8)](current.md)取 $\omega=(1+|Y|)^{2\ell}$ 于新单位。紧区费用不变。远处只有 $Y$ 在半径 $r\gg1$ 的环、$Z$ 位于固定紧片的情形要另算。权在此不含仿射项，对每一 $Y$ 只用固定数目的单位 $Z$ 片，故同稿 (4) 给 $C r^{-p} h_r$。用其 (5) 及面积，单环费用改为
$C s^{-\rho} r^{2+2\ell-4p}$，仍可和。同稿 (9) 按此权用 Cauchy 即得。

两枚单位窗均紧支时，对 (6) 和其它项分别使用这个改进。取 $t=d$，$d<\tau$，则
$$
 \boxed{\quad
             |P(f,g)|\le C\tau^2 d^{-5/2}m_d(o) .
 \quad}                                                            \tag{7}
$$
第二项及 (6) 由 $d^{-1}m_d(o)$ 乘 $O(d^{-3/2})$。平移动量的那项多出 $1/d$，但测试换成 $u$，其 $\|D u\|+d^{-1/2}\|u\|\le C d^{-1/2}$。也可将 $f,g$ 互换重算，避免 (2) 中的常数。对固定密度网格 $o_j$，因 $2\ell>2$，
$$
                 \sum_j m_d(o_j)^2\le C\|Du\|^2\le C/\tau .
                                                                    \tag{8}
$$
后文只在 $d<\tau$ 用 (7)–(8)。以上对称分离估计尚未在重叠区域给出光向能量的上盖。
