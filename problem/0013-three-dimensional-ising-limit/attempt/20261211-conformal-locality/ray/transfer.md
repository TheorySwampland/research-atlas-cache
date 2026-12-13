# 两个指数比较的质量图与复参数

Lacia。题定模型的每一实际切线。沿用 03 [实轴扣除 (1)–(7)][subtract]、[余弦变分 (1)–(4)][cos]、[正弦变分 (1)–(5)][sin]及 02 [逐条图 (1)][energy]、[指数包络 (3)–(4)][envelope]与所列候选。为统一零长度约定，可取 02 [无原子][atom]。本页按单纤维估计，无需先取平均。

记 $H=M^2,\ \mathcal V=\operatorname{Dom} M$，取 $\|(1+M^2)^{1/2}v\|$ 范数。记
$$
 \begin{gathered}
     P(X)=\sum_{n\in\mathbb Z} e^{-\delta|n|}
                        \sqrt{b(\sigma_n X)},\qquad
     \langle t\rangle_\delta=\max(t^\delta,t^{-\delta}),\\
     C_p=J_c[p/(M^2+p^2)],\qquad W_p=J_w[M/(M^2+p^2)],\\
     J_c=J_t+J_\ell/2,\qquad U=J_c1,\qquad
     a_c(p)=\langle U,C_p\rangle,\qquad
     a(p)=\int p/(M^2+p^2)\,d\rho_{2,X}.
 \end{gathered}
$$
$\delta$ 取充分小正数，$\zeta$ 是首项 $c$ 的代表，$W$ 是 $W_p$ 在 $p\downarrow0$ 的局部极限。对每个紧集 $K\Subset\{\Re p>0\}$ 有
$$
 \boxed{\begin{aligned}
  \|C_p-a(1)e^{-p\Lambda}\zeta\|_{\mathcal V}
       +\|W_p-e^{-p\Lambda}W\|_{\mathcal V}
                     &\le C_K P(X),\\
  |a_c(p)-a(1)|+|a(p)-a(1)|
                     &\le C_K P(X).
 \end{aligned}}                                                     \tag{1}
$$
上式的**差**在图中全纯，允许在紧集内取任意固定次导数。特别是 03 的两份非负差在实正紧段上均满足
$$
               0\le\Delta_X^+(p)+\Delta_X^-(p)\le C_K P(X)^2 .       \tag{2}
$$
$\Delta^-$ 表该端正弦变分稿的 $\Delta$。此处没有把 $W_p$ 本身放入 $\mathcal V$。

## 半轴源在图中的估计

按 03 实轴扣除 (6)–(7)，$R_t^+,R_t^-$ 分别取该稿 (1) 的偶、奇余波。用 $N_t=\nu(t)Z$，$Y_t^\pm$ 表 $\mathscr R(t)N_t$ 的两种横反射投影，$V_t=(1-(1+t\Lambda)e^{-t\Lambda})Z$。写
$$
 \begin{aligned}
    F_t^-&=Y_t^-,\\
    F_t^+&=Y_t^+-V_t
            -\tfrac12 t^3 a''(t)e^{-t\Lambda}\zeta
            +t^3a'(t)\Lambda e^{-t\Lambda}\zeta .
 \end{aligned}
$$
取 $L_l=\mathbf1_{\Lambda\le l}$，存在 $\eta>0$ 使 $0<\delta<\min(\eta,1/2)$ 时
$$
 \boxed{\quad
 \begin{aligned}
    \|L_l F_t^\pm\|&\le C \sqrt t\,\langle t\rangle_\delta P(X)
                              \min(1,(tl)^{1/2+\eta}),\\
    \|M F_t^\pm\|&\le C t^{3/2}\langle t\rangle_\delta P(X).
 \end{aligned}\quad}                                                \tag{3}
$$
第一行的 $\eta$ 可用全偶首项允许的任一充分小数。只须在 $t\asymp1$ 证明，然后按 02 的包络不等式换单位。此时 $\|Y_t^\pm\|_{\mathcal V}\le C P(X)$，因为换轴与质量交换，02 逐条图 (1) 用
$\langle Z,\Re\nu(t)Z\rangle\le C P(X)^2$，由各长度环的 $\min(1,\Lambda^2)$ 上盖求和。$|a'|+|a''|\le C P(X)$ 用该端[单条长度和式 (2)][fiber]。指数窗乘 $\zeta$ 的图界用 03 余弦变分 (4)。

为控制 $V_t$ 的图，令 $f(\lambda)=1-(1+t\lambda)e^{-t\lambda}$。有
$$
         \|M(f(\Lambda) Z)\|^2=\|f'(\Lambda) Z\|^2\le C P(X)^2
                                          \qquad(t\asymp1).
$$
先取光滑长度窗将 $f$ 限于正紧段。$Z$ 在该处用 02 [调和截断][harmonic]的 $J_t H_0(\epsilon M)$ 代替，$H$ 作用后支在长度 $O(\epsilon)$。长度型双交换给等式。去两端截断时 $f=O(\lambda^2)$ 于零，$|f|\le1$ 于无穷，环上 $Z$ 范数至多 $C l^{-1/2}\langle l\rangle_\delta P(X)$。故截断列及其差都由同式在图中收敛，导数项也可求和。以上给出第二行。第一行按 03 实轴扣除 (5)，在 $L_l$ 短端扣掉 $\langle U,Y_t^+\rangle\zeta=t^3a''(t)\zeta/2$，以 $CP(X)$ 代该稿单位段的 $G_1$。从 $\zeta$ 换成 $e^{-t\Lambda}\zeta$ 的价为 $C l^{3/2}P(X)$，$V_t$ 在该处至多付 $C l^{3/2-\delta} P(X)$，故得 (3)。

## Green 积分

先在实轴 $p=1$，令
$$
      f_t(\lambda)=\frac12\int_{|1-t|}^{1+t} e^{-\lambda s}\,ds .
$$
对任意有界实光滑窗 $f$，一阶导数有界时，
$$
     \|M f(\Lambda)v\|
           \le C\big(\|f\|_\infty\|Mv\|+\|f'(\Lambda)v\|\big).
                                                                    \tag{4}
$$
将 $f$ 与 $\sqrt{4\|f\|_\infty^2-f^2}$ 的质量型相加，长度型双交换及第二项导数模不超过 $|f'|$ 即得。恒零窗单独处理。用 03 实轴扣除给的普通范数解
$$
                 R_1^\pm=2\int_0^\infty f_t(\Lambda)F_t^\pm dt/t^3 .
$$
当 $t\le1/2$ 时 $\|f_t\|_\infty\le t,\ |f'_t(\lambda)|\le C t e^{-\lambda/2}$。由 (3) 按长度环求和，$\|e^{-\Lambda/2}F_t^\pm\|\le C t^{1+\eta-\delta}P(X)$。因此小端被积的图范数至多
$$
         C P(X)\big(t^{-1/2-\delta}+t^{-1+\eta-\delta}\big).
$$
第二项正是求导时保留局部消项的用途。若只用全空间的普通范数，此处会丢掉可积性。$t\ge1/2$ 时 $\|f_t\|_\infty\le1,\ \|f'_t\|_\infty\le C(1+t)$，大端给 $C t^{-3/2+\delta}P(X)$。故 $\|R_1^\pm\|_{\mathcal V}\le C P(X)$，实正紧段可按换单位使用。

令 $R_p^c=C_p-a_c(p)e^{-p\Lambda}\zeta$。按 03 实轴扣除的末节，
$$
        R_p^c=-R_p^++V_p/p+J_\ell[p/(2(M^2+p^2))]
                            -(a_c(p)-a(p))e^{-p\Lambda}\zeta .
$$
迹预解波在图中为 $O_K(P(X))$，由 02 包络 (4) 的逐质量带上盖。$a_c(p)-a(p)$ 为 $O_K(P(X)^2)$。用 $a'$ 的上盖，得 (1) 的全部实轴结论。由两变分式的平方恒等式以及 $a_c(p)\asymp1$（实正紧段）即得 (2)。
## 以一个实参数传到右半面

固定实 $s>0$。令 $D_p$ 为 (1) 首行任一份差，$H_p=H+p^2$。有
$$
       D_p=\frac p s H_p^{-1} e^{-(p-s)\Lambda} H_s D_s
                                  \qquad(\Re p>s).                  \tag{5}
$$
$H_s:\mathcal V\to\mathcal V^*$，中间乘子按反对偶，$H_p^{-1}:\mathcal V^*\to\mathcal V$。两边都可先在普通范数读。正弦行对实 $p>s$ 正是 03 正弦变分 (5)。余弦行则用 $H_p C_p=pU$ 和 $e^{-(p-s)\Lambda}U=U$。须核对
$$
       p^{-1}H_p(e^{-p\Lambda}\zeta)
           =s^{-1} e^{-(p-s)\Lambda}H_s(e^{-s\Lambda}\zeta).
$$
令 $v_b=C_b/a_c(b)$，$H v_b=bU/a_c(b)-b^2 v_b$。对实 $p>s$，按长度乘子的二重交换及乘积法则，
$$
     H_p(e^{-p\Lambda}v_b)
         = \frac p s e^{-(p-s)\Lambda}H_s(e^{-s\Lambda}v_b)
                   +(1-p/s)e^{-p\Lambda}H v_b .
$$
具体地，$[H,e^{-p\Lambda}]$ 的一阶项为 $-p e^{-p\Lambda}[H,\Lambda]$，二阶为 $-p^2 e^{-p\Lambda}$，相减时一阶项抵消。也可先以 $p/s$ 为有理数，共用 $F=e^{-s\Lambda/n}$，用 03 余弦变分稿中 $F^j$ 的多项式式，再连续化，故无须给裸 $[H,\Lambda]$ 取域。$b\downarrow0$ 时指数窗内图收敛，末项在反对偶范数趋零，由 03 余弦变分 (3)–(4) 之前的逼近，故得所需等式。

对 $\Re p>s$，(5) 右边在图中全纯。指数乘子用 (4) 及其伴随，$H_p^{-1}$ 用正质量谱演算。左边由伸缩有界的局部波 $\zeta,W$ 及有理质量窗在普通范数全纯。故由唯一性得到 (5)，取 $s<\inf_{p\in K}\Re p$ 得首行。配 $U\in\mathcal V^*$ 且 $\langle U,e^{-p\Lambda}\zeta\rangle=1$ 得 $a_c$，再去掉迹预解的 $O_K(P^2)$ 得 $a$。这证明 (1)。

[subtract]: ../../20261211-ising-c4-03-even-channel/ray/subtract.md
[sin]: ../../20261211-ising-c4-03-even-channel/ray/impedance.md
[cos]: ../../20261211-ising-c4-03-even-channel/ray/neumann.md
[energy]: ../../20261211-ising-c4-02-entropy/balance/energy.md
[envelope]: ../../20261211-ising-c4-02-entropy/infinite/weight.md
[fiber]: ../../20261211-ising-c4-02-entropy/infinite/fiber.md
[harmonic]: ../../20261211-ising-c4-02-entropy/harmonic.md
[atom]: ../../20261211-ising-c4-02-entropy/infinite/atom.md
