# 两个偏振的正长度主项与可积余波

ising-max-03，Lacia。取[一次换轴 (1)–(5)](green.md)、[余弦判据 (1)–(4)](neumann.md)及上游候选。另用 t16w [回归幂 (2)][weight]、[接触合并][balance]（`c4ddfede`，Git blob `e2c5e35f8e22`、`f84a5c85159e`），02 [**单条**长度和式 (2)][fiber]（`24894f5b1554`）、[混合 (1)–(2)][mixed]（`1332e3499cdf`）。仍在同一份可无穷的回归平衡测度 $m$ 上，$\int b^{\theta/2}dm<\infty$，$0<\theta<1$。不要求普通剪切为全轨道平方可积波。

## 结论

记 $T_p=(Z_p+Z_{-p})/2=Z-J_t h_p,\ h_p=p^2/(M^2+p^2)$，$p>0$。$W$ 是零参数奇波，$\zeta$ 为对偶应力常波，$a(p)=p\int (M^2+p^2)^{-1}d\rho_2$，是 02 单条长度和式中 $a(\sigma_{-\log p}X)$ 的**两倍**。写
$$
 \begin{aligned}
   R_p^+&=\frac{T_p-(1+p\Lambda)e^{-p\Lambda}Z}{p}
                                        +a(p)e^{-p\Lambda}\zeta,\\
   R_p^-&= W_p-e^{-p\Lambda}W,\qquad
   R_p^c=C_p-a_c(p)e^{-p\Lambda}\zeta ,
 \end{aligned}                                                       \tag{1}
$$
$C_p=J_c[p/(M^2+p^2)]$，$a_c(p)=\langle U,C_p\rangle$。对每一种 $R_p$ 都有
$$
 \boxed{\begin{split}
     \|L_l R_p\|_{\mathscr X_\theta}+\|L_l R_p\|_{\mathscr X_\infty}
           &\le C p^{-1/2}\min(1,(pl)^{1/2+\eta}),\\
     \|\mathbf1_{\Lambda>l}R_p\|_{\mathscr X_1}
           &\le C p^{-1/2}e^{-cpl}.
 \end{split}}                                                       \tag{2}
$$
可减小 $\eta>0$。特别地，在正长度上可写
$$
 Z_{\pm p}=(1+p\Lambda)e^{-p\Lambda}Z+
               p e^{-p\Lambda}(-a(p)\zeta\pm W)+p(R_p^+\pm R_p^-).
$$
这指定了两份指数波的角向量。相比 08 [正交扣除 (1)][inverse]，此处未要求余波和指数正交，改为保证小长度端严格小幂。$\mathscr X_j$ 始终按中心纤维的内部范数取 $L^j$。

## 点源给出的边值

令 $Y_t^\pm=(1\pm\mathfrak r)\mathscr R(t)N_t/2$。则
$$
     \boxed{\quad \langle U,Y_t^+\rangle=\tfrac12 t^3 a''(t).\quad}  \tag{3}
$$
确实换轴式给
$$
         Y_t^+=t^2\Lambda^2 T_t/2+
                     J_t\frac{t^4(t^2-3M^2)}{(M^2+t^2)^3}.
$$
在 $\mathcal V^*$ 中用余弦短源 $U_\epsilon$ 逼近 $U$，与第一项配对至多 $C_t\epsilon^{-1/2}\epsilon^{3/2}$，第二项直接按 $\rho_2$ 积分。$Y_t^+$ 属 $\mathcal V$ 由 02 能量稿。$d^2(t/(M^2+t^2))/dt^2=2t(t^2-3M^2)/(M^2+t^2)^3$ 给 (3)。

对数伸缩使 $t\in[d,2d]$ 的中心上盖可用 $[1,2]$ 的上盖复合一份流，再乘单位因子。具体有 $G_d$ 满足 $\sup_d(\|G_d\|_{L^\theta}+\|G_d\|_\infty)<\infty$，在整段上
$$
 \begin{split}
 \|(1+M/t)Y_t^\pm\|_X&\le \sqrt t\,G_d(X),\\
       t|a'(t)|+t^2|a''(t)|&\le G_d(X).
 \end{split}                                                       \tag{4}
$$
在 $d=1$，第一行由 02 能量稿 (3) 中 $G_I$ 的各二幂项取 $\theta$ 次幂再求和。t16w 接触合并稿给每项费用至多 $C\min(1,l)^\theta l^{-\theta/2}$。第二行用 02 单条长度和式 (2) 在同一段换单位，$\dot a,\ddot a$ 由 $\|N_t\|/\sqrt t$ 和 $\langle Z,N_t\rangle/t$ 的有界倍数控制，后者的平方根可用同一 $G_I$。只取一次伸缩换元，避免对各个 $t$ 的中心各自取上确界。

在 $tl\le1$ 上还有
$$
   \left\|L_l\big(Y_t^+-\tfrac12 t^3 a''(t)\zeta\big)\right\|_X+
                  \|L_lY_t^-\|_X
          \le C\sqrt t\,G_d(X)(tl)^{1/2+\eta}.                     \tag{5}
$$
在 $M\le t$ 和 $t<M\le 1/l$ 逐带用全偶首项的伴随，按[一次换轴 (3)](green.md)求和，同时扣掉每带与 $U$ 的配对乘 $\zeta$。$M>1/l$ 的原项用质量图支付 $C\sqrt t\,tl G_d$，所扣项由 $\|\mathbf1_{M>1/l}M^{-1}U\|\lesssim\sqrt l$ 和 $\|L_l\zeta\|\lesssim\sqrt l$ 给同一费用。由 (3) 各带扣项相加即为 (5) 所写系数。

## 半轴源

记 $V_t=(1-(1+t\Lambda)e^{-t\Lambda})Z$。在正长度紧段，
$$
 \begin{split}
    (\Lambda^2-\partial_t^2)R_t^+
       &=2t^{-3}F_t^+,\qquad
    F_t^+=Y_t^+-V_t-\tfrac12 t^3 a''(t)e^{-t\Lambda}\zeta
                            +t^3 a'(t)\Lambda e^{-t\Lambda}\zeta,\\
    (\Lambda^2-\partial_t^2)R_t^-&=2t^{-3}F_t^-,
                            \qquad F_t^-=Y_t^- .                    \tag{6}
 \end{split}
$$
首式由 $(\Lambda^2-\partial_t^2)(T_t/t)=2t^{-3}(Y_t^+-Z)$ 和
$(\Lambda^2-\partial_t^2)((1+t\Lambda)e^{-t\Lambda}/t)=-2(1+t\Lambda)e^{-t\Lambda}/t^3$ 得。短端 (5) 的 $\zeta$ 改成指数乘子只增加 $O(\sqrt t G_d(tl)^{3/2})$，最后一项同界。另在 $d=1$ 按长度环 $s$，$V_t$ 有逐环共同上盖 $C\min(s^2,1)\|\mathbf1_{\Lambda>s}Z\|_X$，其 $L^\theta$ 范数至多 $C\min(s^{3/2},s^{-1/2})$。所以适当增大 $G_d$（取 $\eta<1/2$，短端几何和仍收敛）得
$$
       \|L_l F_t^\pm\|_X
       \le C\sqrt t\,G_d(X)\min(1,(tl)^{1/2+\eta})
                     \quad(d\le t\le2d).                            \tag{7}
$$
大长度时指数项用 $\|L_l\zeta\|\le C\sqrt l$。两份 $R_t^\pm$ 在任一正紧长度段上于 $t\downarrow0$ 趋零，由[短长度 (2)](moment.md)，于无穷端也趋零。因此与 Green 稿 (4) 相同，
$$
         R_p^\pm=2\int_0^\infty g(p,t;\Lambda) F_t^\pm\,dt/t^3 .
$$
只须估 $p=1$。每一段 $[d,2d]$ 对 $L_l$ 的普通范数费用由 $g\le\min(1,t)$ 至多
$$
          C d^{-3/2}\min(1,d)\,G_d(X)\min(1,(dl)^{1/2+\eta}).
$$
$d\in2^\mathbb Z$，小端取 $\eta>0$，大端取 $\eta<1/2$，先逐段取 $\theta$ 次幂再相加给 (2) 首行。大端普通范数的指数上盖由 (1) 与 02 指数尾给出。插值 $\int f\,dm\le\|f\|_\infty^{1-\theta}\int f^\theta dm$ 给 (2) 末行。这个次序未对 $\theta<1$ 使用积分 Minkowski。

## 余弦源的合并

由 (1) 有
$$
     R_p^c=-R_p^++V_p/p+J_\ell\frac{p}{2(M^2+p^2)}
                          -(a_c(p)-a(p)) e^{-p\Lambda}\zeta .
$$
只看 $p=1$。除 $-R_p^+$ 外，$V_p$ 已经有 (7) 的上盖。最后两项在 $\mathscr X_\theta\cap\mathscr X_\infty$，在 $\Lambda\le l\le1$ 用 (5) 的同一论证，因迹预解波的 $(1+M)$ 图有 $\mathscr X_\theta$ 上盖，且与 $U$ 的配对正是 $a_c(p)-a(p)$。该图上盖由 t16w 的 $n_\theta$ 对 $p(1+M)/(M^2+p^2)$ 直接给出。长端用 $C_p$ 的余弦原像及 02 余弦支撑，截至 $r>l$ 后的原像 $e^{-pr}$ 有指数小的一次范数及变差，故质量积分一致指数小。再插值得 (2)。

又因 $c_X(C_p)=1/p$（由 (2) 长端及低质量窗在零取值），有
$$
       \Delta_X^+(p)=
         -\frac{2p}{a_c(2p)}c_X(R_{2p}^c)
            +\frac1{a_c(2p)}-\frac1{a_c(p)} .
$$
第一项用 (2) 按正长度带求和，绝对可积。末差把 $a_c$ 换成 $a$ 的改变量绝对可积且积分零，由 $a_c-a$ 为迹谱预解、$m$ 不变及两者下盖。$1/a$ 的差绝对可积，由 (4)。其积分为零按 02 [回归平衡][return] 中有界且在固定点集连续的版本，连续性同 02 单条长度和式对 $a$ 的使用。故
$$
 \boxed{\qquad
       \int\Delta_X^+(p)dm=-\int\frac{c_X(R_1^c)}{a_c(1)}dm
                                \quad\in[0,\infty).
 \qquad}                                                          \tag{8}
$$
与 (2) 结合，若 C 失败且测度取自 02 自旋稿，则 (8) 严格正，由余弦判据排除 $Z$ 的非零贡献。

[weight]: ../../20261211-conformal-locality/ray/weight.md
[balance]: ../../20261211-conformal-locality/ray/balance.md
[fiber]: ../../20261211-ising-c4-02-entropy/infinite/fiber.md
[mixed]: ../../20261211-ising-c4-02-entropy/balance/mixed.md
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
[inverse]: ../../20261211-ising-c4-08-even-spectrum/residue/inverse.md
