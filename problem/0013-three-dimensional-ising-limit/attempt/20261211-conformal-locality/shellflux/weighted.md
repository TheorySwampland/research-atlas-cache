# 端点消去后的独立调和参数

采用[独立测量频率 (1)–(4)](independent.md)、[精确传播 (1)–(8)](imaginary.md)、[高端长度支撑 (6)–(8)](moment.md)、[半圆式 (1)–(4)](../midpoint/arc.md)及各自候选输入。固定一枚实际切线，$g$ 在两横窗各自仿射，$p$ 限于不含零的任意实紧段，$k_0$ 限于任意实紧段。$p$ 不必等于 $k_0$。本页撤掉[独立频率稿](independent.md)的高端截断，改在每个端点消去有限阶。

## 测试规则

以 $Y$ 为测量横坐标，$y=(y_1,y_2)$ 为磁点横坐标。写
$$
         P(Y,y)=(Y-y_1)(Y-y_2),\qquad
         P(Y,y)^n=\sum_{j=0}^{2n}Y^j h_j(y).
$$
取实 $\chi$ 在两个横窗的凸包邻域为一，光滑紧支。记 $\phi(Y)=\chi(Y)e^{ik_0Y}$。对任一线性映射 $T:\eta\mapsto T_\eta$，设
$$
           T^{[n]}_\eta=\sum_j Y^j T_{h_j\eta}.
$$
本页 $T$ 可以含端点导数，它们作用在整个 $h_j\eta$ 上。若 $T$ 中已有热乘子 $E_b$，这里的 $Y^j$ 放在热乘子之后。只在 $\chi$ 的固定支撑上需要这些局部读数。记 $E_b=\exp(-\epsilon L/(2b))$、$L=M^2+k^2$、$[\,\cdot\,]$ 为归一的 $q(b)db/b$ 平均，同[独立频率稿](independent.md)。

对足够大的固定整数 $n$，有某个 $\gamma>0$ 使
$$
 \boxed{\quad
      \left[\left\langle
        R_g\phi Z_p,\ \big(E_b (J+2ip)\zeta\big)^{[n]}_\eta
                        \right\rangle\right]
             =\langle\phi Z_p,(Q_g)^{[n]}\eta\rangle
                       +O(\epsilon^\gamma).
       \quad}                                                       \tag{1}
$$
$R_g=G_g-g(Y)$，$J=MS$ 的方向为 $J J_t=-2iM J_w$。若采用相反方向，两处相关转动项须一并按所选方向转换。$Q_g$ 的定义为[静止转动稿的端点微分](moment.md#记号与结论)。式中 $R_g\phi Z_p$ 是普通二次向量；右边按下面的图极限定义。次数 $n$ 的下限可与 $k_0$ 所取紧段无关。$\phi$ 换为固定次数的 $Y$ 多项式乘同一窗也成立。

右边有一个便于读取的替换。在负阶图中由[半圆式 (1)](../midpoint/arc.md)，
$$
      (Q_g)^{[n]}\eta
           =(-\Lambda^2)^n
             \left(Q_g\eta+n\sum_{i=1}^2\zeta_{(c_i-d_g)\eta}\right),
                 \qquad c_i=g'(y_i).
                                                                    \tag{2}
$$
可在右端 $\Lambda$ 的固定大带乘光滑紧支截断。确实 $(y_i-Y)\partial_i P^n=nP^n$，而 $P$ 作用于每份无微分双磁波时可换成 $-\Lambda^2$。这个替换不直接用于 (1) 的热波槽。

## 调和波的无截断读数

取[独立频率稿](independent.md#保留高端截断)的 $H$，令 $H(w)-1$ 在零消失到足够高的有限阶。置 $u_{p,e}=H(e^2M^2)Z_p$，下文用 $\Xi_e=u_{p,e}-u_{p,e/2}$。给定预设的大整数 $m$，只要上述消失阶足够大，以下对 $0\le j\le m$ 一致成立，
$$
 \begin{split}
      \|\Lambda^j\Xi_e\|&\le C_j e^{j-1/2},\qquad
      \|\Lambda^j J\Xi_e\|\le C_j e^{j-3/2},\\
      \|\Xi_e\|_{\operatorname{Dom}(1+M^2)^{1/2}}
                                          &\le C e^{-3/2}.
 \end{split}                                                        \tag{3}
$$
把 $1/2$ 换成 $[1/2,1]$ 内任意比例也成立。核对时在 $m_0=eM$ 上写
$$
      F_e(m_0)=\frac{H(m_0^2)-H(m_0^2/4)}{m_0^2+e^2p^2}.
$$
给定任何有限阶数目的 Schwartz 半范数，选 $H(w)-1$ 消失到足够高阶，即在该有限表上一致有界。确实 $j$ 次微分分母倒数只有 $C_j(|m_0|+e|p|)^{-2-j}$ 费用。两行分别是 $m_0^2 F_e$ 和 $e p\,m_0 F_e$；作用 $J$ 后交换两行并多乘固定倍 $m_0/e$，仍有 $t$ 行的二次零和 $w$ 行的奇性。因此按[转动稿 (6)](moment.md#高频时的长度支撑)的长度分段即可得 (3)。每个给定 $m$ 的二幂求和只需有限阶 Fourier 衰减。也可以把 $m$ 先固定为很大的数，后续再指定 $H$。

由 $|R_g|\le C_g\Lambda^2$ 及 (3)，$R_g\phi u_{p,e}$ 在 $\mathcal H_*$ 收敛，定义 $R_g\phi Z_p$。而
$$
              J u_{p,e}=2ip\,u_{p,e}-2i J_w[M H(e^2M^2)] .
$$
第二项是奇 Schwartz 系数的长度波，乘 $\Lambda^2$ 后范数为 $O(e^{1/2})$，故
$$
           \lim_{e\downarrow0}R_g\phi J u_{p,e}
                                  =2ip\,R_g\phi Z_p .                \tag{4}
$$
注意第一槽反线性，因此交换子中的负号在 (1) 成为 $+2ip$。

用 $\vartheta$ 表 $\Lambda^2$ 的光滑紧支截断，在 $Y,\Lambda$ 所需的整段为一，选择按[半圆稿 (2)](../midpoint/arc.md)。则 $\vartheta(\Lambda^2)\Lambda^{2n}$ 保持 $\mathcal H_*^1$。对含有 $\phi$ 及固定横向多项式的 $\Xi_e$，乘此乘子后的普通范数由 (3) 为 $O(e^{2n-1/2})$，一次图用粗界 $O(e^{-3/2})$ 即可。取 $2\beta-1<s<1/2$，插值给正 $s$ 阶上盖
$$
                     C e^{(2n-1/2)(1-s)-3s/2}.
$$
故用 (2) 对 $n$ 充分大定义 $\langle\phi Z_p,(Q_g)^{[n]}\eta\rangle$ 为 $\phi u_{p,e}$ 的完整极限，误差有 $e$ 的严格正幂。不同的 $H$ 若有共同所需零阶，取差的同一证明给相同极限。

## 热波侧的端点权

取 $0<r<1$，$V_\eta$ 为双磁截面 $\zeta_\eta$ 或 $J\zeta_\eta$。对任一固定有界横带 $|Y|\le C_0$，任意整数 $a_0\ge1$，有
$$
 \begin{split}
  &\left\|\mathbf1_{\{|Y|\le C_0,\ \Lambda\le\sqrt r\}}
                   \big(e^{-tL}V\big)^{[n]}_\eta\right\|\\
  &\hspace{10mm}
       \le C_{n,a_0}(1+t^{-2})
                 \left(r^{n-1}+r^{-1}(t/r^2)^{a_0}\right)
                                      \|\eta\|_2,\qquad t>0 .
 \end{split}                                                        \tag{5}
$$
具体将 $\eta$ 分在直径至多 $r$ 的小格，记各格为 $\eta_i$，端点代表为 $(y_{1i},y_{2i})$，有 $\sum_i\|\eta_i\|_2\le C r^{-1}\|\eta\|_2$。令 $F_i$ 为第 $i$ 格的闭支撑。由[虚推进 (1)](imaginary.md#结论)，
$$
       \|\mathbf1_{\{d_{F_i}>r\}} e^{-tL}V_{\eta_i}\|
              \le C_{a_0}(1+t^{-2})(t/r^2)^{a_0}\|\eta_i\|_2 .      \tag{6}
$$
核验这个变动宽度的版本。若 $t\ge r^2$，用全空间的图上盖即可。否则在 Gaussian 余弦原像 $\exp(-x^2/(4t))/\sqrt{4\pi t}$ 上以 $x/r$ 作截断，保留支在 $|x|<r$、在 $|x|\le r/2$ 恒一的部分。其余令 $x=\sqrt t\,x'$，固定阶 Fourier 衰减可取任意 $C_{a_0}(t/r^2)^{a_0}$，导数落在尺度窗时只多付 $\sqrt t/r\le1$。由 $V$ 的负阶图上盖得 (6)。同一式允许在 $\eta_i$ 上乘有界标量测试。

在 $d_{F_i}\le r$ 的部分，概率 $p_{\rm pos}$ 有
$$
       \left|\int(x-y_{1i})(x-y_{2i})\,p_{\rm pos}(dx)\right|\le C r .
$$
确实近端距离的二次均值至多 $4r^2$，远端距离至多为近端距离加一个固定常数。左边为 $|P(Y,y_i)+\Lambda^2|$，故当 $\Lambda\le\sqrt r$ 时 $|P(Y,y_i)|\le C r$。把 $P(Y,y)$ 展成 $P(Y,y_i)$ 加两项一次端点差及一项乘积差。在 $|Y|\le C_0$，每项端点差放回 $\eta_i$ 端只付 $C r$。取 $n$ 次幂展开，每项都给 $C_n r^n(1+t^{-2})\|\eta_i\|_2$ 上盖。高带用 (6)，求和即得 (5)。这一步没有令 $P$ 直接穿过 $e^{-tL}$ 或 $J$。

## 合并

将[独立频率稿 (1)](independent.md)用于 $\chi(Y)e^{ik_0Y}Y^j$ 与 $h_j\eta$ 的各项。$e=\epsilon^\kappa$，$0<\kappa<1/4$ 固定充分小，同一 $\kappa$ 允许任意有限个 $j$ 和足够平坦的 $H$。这给 (1) 两槽还用 $u_{p,e},J u_{p,e}$ 时的式子。右端的差已由 (2)–(3) 处理。

把左边调和波从 $e$ 沿二幂减到零。在 $\Lambda>\sqrt e$，由 (3) 可使 $R_g\phi$ 乘两行的总误差至多 $C_A e^A$，$A$ 为预先指定的任何大数。确实对 $e'\le e$ 的差取 $j$ 次长度权支付 $e^{-j/2}(e')^{j-3/2}$，选 $j$ 足够大后对 $e'$ 求和。另一端用 $C(1+t^{-2})$，$t=\epsilon/(2b)$。在 $\Lambda\le\sqrt e$，两行差的普通范数和至多 $C e^{1/2}$，用 (5) 取 $r=e$。按 $b$ 平均，用 Gaussian 的全部幂矩，得到总差上盖
$$
      C(1+\epsilon^{-2})
        \left(e^A + e^{1/2}
                \left(e^{n-1}+e^{-1}(\epsilon/e^2)^{a_0}\right)\right).
$$
先定足够小的 $\kappa$，再取 $n,A,a_0$ 充分大，最后在 (3) 中选用充分高阶的 $H$，此式即有 $\epsilon$ 的严格正幂。用 (4) 识别左边的极限，得到 (1)。

**范围**　(1) 仍保留端点权和对数 Gaussian。参数 $p$ 固定离开零点，未断言 $p\downarrow0$ 与 $\epsilon\downarrow0$ 可以同时取极限。对数 Gaussian 的外测度及静止转动的标架均与[转动稿](moment.md)相同。
