# 紧质量窗下的迹响应与两端的严格余幂

ising-max-03，Lacia。固定题定模型。$m$ 沿用[联合核](border.md)的同一回归测度，允许总量无穷。用本端[一次位置矩 (1)](moment.md)、[两字符 (4)–(5)](subtract.md)，t16w [质心窗][origin]、[固定旋转图 (1)][graph]、[多项式换槽 (4)–(5)][oscillation] 及 02 [正长度 (1)–(3)][zero] 和各自候选上游。后三份 t16w 稿 Git blob 分别为 `393b964b0057`、`00a5913da3a0`、`5d82ee5ef720`。不预设任意光滑质量窗有双楔的旋转图上盖。

## 结果

记 $\nu(q)=1-\mu(e^{iqx})$，$J_\ell$ 表逆质量迹，$\zeta$ 为全偶首项 $c_X$ 的局部代表。对 $f\in C_c^\infty(0,\infty)$ 定义
$$
             \mathcal P(f)=\int c_X(\nu(1)J_\ell f(M))\,dm(X).
$$
这是真实迹槽，未把应力方向 $U=J_t1+J_\ell1/2$ 当成 $J_\ell1$。存在 $\epsilon>0,N<\infty$，使任意 $f$ 支在 $[1/2,2]$ 时
$$
 \boxed{\quad
       |\mathcal P(f(\cdot/L))|
          \le C_m\|f\|_{C^N}\min(L^\epsilon,L^{-2-\epsilon}),
                         \qquad 0<L<\infty .
 \quad}                                                            \tag{1}
$$
相同的指数适用任意固定正紧段。这里是先取中心积分再估绝对值。尤其 $L^{-2}$ 的系数在紧质量窗上恰为零。该消去不对 $M^2$ 乘一个在零点非零的低通窗作此声称。

## 对偶波的质心幂

令 $A_l=\mathbf1_{l<\Lambda\le2l}$。有某 $\alpha>0$ 使
$$
          \|\mu(\mathbf1_{|x|\le tl})^{1/2} A_l\zeta\|_X
                     \le C\sqrt l\,t^\alpha\qquad(0<t\le1).        \tag{2}
$$
给出从 t16w 质心窗的 $Z$ 换成 $\zeta$ 所需的图。按单位取 $l=1$，用其振荡稿 (6) 前的
$$
        v_n=J_t h_{1/n}^{\,j}\Big/\int h_{1/n}^{\,j}\,d\rho_2,
          \qquad h_u(M)=u^2/(u^2+M^2).
$$
则 $\|\mathbf1_{\Lambda\le2}(v_n-\zeta)\|\lesssim n^{-\eta}$。令 $g,\varphi,\chi_0$ 如质心稿，$g\asymp\min(1,x^2)$，$f_t(x)=t\varphi(x/t)\chi_0(x)$。以 $G=\mu(g)$，$F=\mu(f_t)$，该稿的乘子下盖为
$$
        [F,[\mathcal J,G]]\ge\mu(\mathbf1_{|x|\le t})G-Ct ,
                  \qquad\mathcal J=MS .
$$
在 $v_n$ 上取期望。与 $J_\ell$ 不同，此处还要收 $\mathcal J v_n$。双交换展开后，两项由 $\|F\|\le C t$、$\|G\|\le C$ 和 $\|\mathcal J v_n\|\le C n^k$ 支付，另两项用
$$
   \|(1+M^2)^{-r/2}\mathcal J G v_n\|\le C n^k,\qquad
   \|(1+M^2)^{r/2} Fv_n\|\le C n^k t^{1-r}
$$
其中 $1/2<r<1$ 固定，$k$ 只须有限。第一式正是 t16w 固定旋转图对 $J_t$ 的结论，第二式由普通范数和质量图插值，$f'_t$ 一致有界。弱交换式的使用同其振荡稿 (4)。故该非负乘子 $\mu(\mathbf1_{|x|\le t})G$ 在 $\zeta$ 的单位环上期望至多 $C(n^{2k}t^{1-r}+n^{-\eta})$，选 $n$ 为 $t^{-1}$ 的充分小正幂即可。

若 $G$ 在此环小于 $cR^{-2}$，则 $\mu(x^2\mathbf1_{|x|>R})\ge1/2$，取 $c$ 足够小。由一次位置矩稿 (1)，这份 $\zeta$ 谱质量为 $O(R^{-\epsilon_1})$，$\epsilon_1>0$。其余部分至多付 $C R^2$，再取 $R$ 为 $t^{-1}$ 的充分小正幂即得 (2)。

## 质量窗和单位换算

对任一偶 Schwartz $\psi$ 满足 $\psi(0)=0$，令 $w=J_\ell\psi(M)$。有
$$
     \|A_l w\|_{\mathscr X_1}+\|A_l w\|_{\mathscr X_\infty}
             \le C_{k,m}\mathcal S_{N_k}(\psi)(1+l)^{-k},
                  \qquad c_X(w)=0 .                               \tag{3}
$$
这里 $\mathcal S_{N_k}$ 为有限 Schwartz 半范数。短端用 02 [混合 (1)][mixed]。长端取偶余弦原像，积分为零。截在 $[0,l]$ 的输入，其 $J_\ell$ 像在 $\Lambda>l$ 只给积分乘 $-2Z$ 及固定变换常数，由正长度稿 (1) 的短窗版本。该积分由尾积分控制，后者及原像在 $r>l$ 的一次范数和变差均任意幂小。以 $M\le1$ 和 $M>1$ 分别用一次范数及变差除以 $M$ 即得 (3) 范数式。同一估计逐切线允许常数，故可逐长度环用全偶首项求和。$E_u w$ 在 $u\downarrow0$ 为 $O(u^{5/2})$，而 $E_u U$ 有 $\sqrt u$ 下盖，得到 $c_X(w)=0$。对紧支离零的 $f$ 一律用偶延拓。

$M$ 和横频率同次，$J_\ell,J_t$ 的单位因子相同且在 $c_X$ 中抵消。由不变性，对每个 $r>0$，
$$
    \mathcal P(f(\cdot/L))
           =\int c_X(\nu(r/L)J_\ell f(M/r))dm .                     \tag{4}
$$
直接取 $r=1$ 就有加绝对值进中心积分的 $O(\min(1,L^{-2}))$，由 (3) 及 $|\nu(y)|\le\min(2,y^2\Lambda^2/2)$。这先保证所有单窗定义与后面的无穷分解有意义。

## 小质量端

在 (4) 对 $1<r<2$ 取固定光滑概率窗 $\chi$，由 (3) 去掉 $\nu$ 中的恒等。以下估计不要求 $J_\ell f$ 在固定剖面的旋转图内。在每个长度环上，位置切为 $|x|\le L^{1/2}$ 和其余，$0<L\le1$。第一份把投影的平方根给 $\zeta$，由 (2) 及 (3)，其费用至多
$$
      C\|f\|_{C^N}\sum_{l\in 2^{\mathbb Z}}
        \sqrt l\,\min(1,(L^{1/2}/l)^\alpha)(1+l)^{-3}.
$$
可减小 $\alpha<1/2$，故得 $O(L^{\alpha/2})$。其余一份把 $e^{irx/L}$ 写成 $(L/(ix))\partial_r e^{irx/L}$ 后分部一次，乘子至多 $L^{1/2}$。导数只打 $\chi$ 及 $f(M/r)$，代价由 (3) 一致控制。可先以有限位置段做再撤掉。得 (1) 第一部分。

## 大质量端的零系数

定义
$$
       \mathcal B(\psi)=
           \int c_X(\Lambda^2 J_\ell[M^2\psi(M)])\,dm
$$
于偶 Schwartz 函数。由 (3) 该泛函连续，且 $\mathcal B(\psi(\cdot/R))=\mathcal B(\psi)$，因 $M^2$ 和 $\Lambda^2$ 的倍率精确相反。在支于开轴的测试上它必为常数乘 $\int\psi(u)du/u$，可在对数变量对平移微分，故消去所有积分为零的紧支测试。取偶紧支的 $\psi$ 在零附近为一，$\psi(u)-\psi(2u)$ 是开轴测试，其积分为 $\log2$，而 $\mathcal B$ 对它为零。于是
$$
              \mathcal B(\psi)=0\qquad(\psi\in C_c^\infty(0,\infty)).
                                                                    \tag{5}
$$
事实上原泛函只剩常数乘 $\psi(0)$，因仅支在原点且伸缩不变。

在 (4) 取 $r=1$，$\zeta$ 横反射偶，$w$ 为真标量，故只取余弦。单份概率有
$$
 \left|1-\mu(\cos(x/L))-\frac{\Lambda^2}{2L^2}\right|
             \le C L^{-2-\epsilon}\mu(|x|^{2+\epsilon})
             \le C L^{-2-\epsilon}\Lambda\mu(|x|^{2+2\epsilon})^{1/2}.
$$
把末项的平方根给 $\zeta$，按[一次位置矩 (1)](moment.md)取小的 $\epsilon>0$。每环至多另付 $C l^{5/2+\epsilon}$，故由 (3) 可和。二次项取 $\psi(M)=f(M)/M^2$ 在 (5) 中消去，即得 (1) 第二部分。

[origin]: ../../20261211-conformal-locality/ray/origin.md
[graph]: ../../20261211-conformal-locality/ray/graph.md
[oscillation]: ../../20261211-conformal-locality/ray/oscillation.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[mixed]: ../../20261211-ising-c4-02-entropy/balance/mixed.md
