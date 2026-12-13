# 一次换轴对零参数波的有号积分

ising-max-03，Lacia。采用本端[单点等号 (1)–(5)](impedance.md)（`ea21889a`）、02 [全偶首项 (1)][even]、[换轴 (3)][vector]、[能量上盖 (3)][spin]、[回归平衡 (1)–(2)][return]、[质量参照 (2)][kernel]及候选上游，Git blob 依次为 `03f8b99bb647`、`4c7ccc0e02be`、`14938a919826`、`25bde457a092`、`2f0b0eedf715`。固定题定 Ising 模型。$m$ 取非固定实际切线上的回归平衡测度，允许总质量无穷。

## 结论

逐条用 $W_p=J_w[M/(M^2+p^2)]$，$W=W_{0+}$ 在每个有限真长度带上读，$N_p=\nu(p)Z$，$\nu(p)=1-\mu(e^{ipx})$，令
$$
    Y_p=\mathscr R(p)N_p,\qquad U_p^-=\frac{1-\mathfrak r}{2} Y_p,
        \qquad D_p=W_p-e^{-p\Lambda}W,\qquad p>0 .
$$
这里 $\mathfrak r$ 是横反射，全部波对磁翻号为偶。记 $\mathscr X_j=L^j(dm;\mathcal K_X)$，$j=1,\infty$，$\mathcal K_X$ 为内部空间。则
$$
 \boxed{\quad
     \|D_p\|_{\mathscr X_j}\le C_j p^{-1/2},\qquad
     \int|\langle W,D_p\rangle_X|\,dm\le C/p .
 \quad}                                                            \tag{1}
$$
不要求 $W_p$ 本身在 $\mathscr X_1$。写
$$
    A_{X,p}=\int\frac{d\rho_{2,X}(u)}{u^2+p^2},\qquad
    \Delta_X(p)=2p\|e^{-p\Lambda}W\|_X^2-p A_{X,p}.
$$
取 $p$ 任意，右侧不依赖 $p$，有
$$
 \boxed{\quad
  0\le \int\Delta_X(p)\,dm(X)=
      -2\int\Re\left\langle W,\frac{1-e^{-\Lambda}}{\Lambda^2}
                                \mathscr R(1)N_1\right\rangle_X dm(X)
                <\infty .
 \quad}                                                            \tag{2}
$$
右式按正长度环的绝对和。若选到 02 能量稿中 $B=\int\langle Z,\nu(1)Z\rangle dm>0$ 的测度，则 (2) **严格大于零**。因此只要能在这类测度上证明右端去掉负号后非负，即可排除 Comparator C 失败。这里未证所需反号。

## 只对一份字符使用低质量余幂

令 $L_l=\mathbf1_{\Lambda\le l}$，$E_u=\mathbf1_{M\le u}$，取全偶首项允许的 $0<\eta<1/2$。按能量上盖，在任意紧正参数段上有同一个 $G(X)\in L^1\cap L^\infty(m)$ 使 $\|(1+M)U_p^-\|_X\le G(X)$。对 $p=1$ 有
$$
        \|L_l U_1^-\|_X\le C G(X)\min(1,l^{1/2+\eta}).             \tag{3}
$$
当 $l<1$ 时，在 $M\le1$ 直接用全偶首项的伴随，横反射负字符消去首项。在 $1\le u\le1/l$ 的二幂带用 $C(ul)^{1/2+\eta}G(X)/u$，其和由第一带控制，末段 $M>1/l$ 至多 $lG(X)$。$\Lambda=0$ 亦无所需分量。注意 (3) 对 $Y_1$ 的两种字符合计通常只给 $1/2$ 次幂。

## 参数 Green 函数

换轴 (3) 的横反射负部分恰为
$$
   U_t^-=\frac{t^3}2(\Lambda^2 W_t-\partial_t^2 W_t) .
$$
确实 $Z_t$ 的负字符为 $tW_t$，有理项的负字符为 $-J_w[t^3 M(3t^2-M^2)/(M^2+t^2)^3]$。令
$$
   g(p,t;\lambda)=\frac{e^{-\lambda|p-t|}-e^{-\lambda(p+t)}}{2\lambda}.
$$
则在每条切线上
$$
 \boxed{\qquad D_p=2\int_0^\infty g(p,t;\Lambda)U_t^-\,\frac{dt}{t^3} .\qquad} \tag{4}
$$
先取 $0<a\le\Lambda\le b<\infty$。$W_t$ 在此带 $t\downarrow0$ 时有极限 $W$，大端普通范数趋零。先在有限参数区间取两端 Dirichlet Green 函数，再趋向半轴，正下端的边值贡献 $e^{-p\Lambda}W$。下文证明右边的全范数绝对收敛，故也可在紧带以支配收敛去掉两端。$W_t$ 在零长度上为零，由 02 换轴 (1) 和 $\mu(x^2)=\Lambda^2$；$W$ 同理。

设 $\mathcal U_a$ 是 02 [换轴导数稿][speed] 的几何伸缩，包含中心移位，是 $\mathscr X_j$ 的等距。在正长度表示 $(\mathcal U_a f)(\lambda)=a^{-1/2}f(\lambda/a)$，实际中心不必与 $\lambda$ 独立。于是
$$
   U_t^-=\sqrt t\,\mathcal U_{1/t}U_1^-,
   \quad W=t^{-1/2}\mathcal U_{1/t}W.
$$
第二个等号按局部意义，也由 $W_t=t^{-1/2}\mathcal U_{1/t}W_1$ 及端点极限得到。为避免变量混淆，代换回 (4) 时，乘子在 $\mathcal U_{1/t}$ **里面**读 $\lambda/t$，即
$$
             g(p,t;\lambda/t)=t\,g(p/t,1;\lambda).
$$
令 $r=p/t$。则 (4) 的普通绝对积分在 $\mathscr X_j$ 中由
$$
    2p^{-1/2}\int_0^\infty r^{-1/2}
                   \|g(r,1;\Lambda)U_1^-\|_{\mathscr X_j}\,dr       \tag{5}
$$
控制。对 $\lambda\in[l,2l]$，有 $0\le g(r,1;\lambda)\le g(r,1;l)$，由
$g=\frac12\int_{|r-1|}^{r+1}e^{-\lambda v}dv$。于是
$$
    \int_0^\infty g(r,1;l)\,dr=\frac{1-e^{-l}}{l^2},
    \qquad
    \int_0^\infty r^{-1/2}g(r,1;l)\,dr
           \le C\begin{cases}l^{-1/2},&l\le1,\\l^{-2},&l>1.\end{cases}
$$
第二式在 $l\le1$ 用 $g\le \min(r,1)e^{-l|r-1|}$，在 $l>1$ 分 $r<1/2$ 与其余。结合 (3)，按 $l\in2^{\mathbb Z}$ 求和给 (5) 有限。逐条的上盖同样成立，使用换算后 $G$ 的共同上界。

## 读出非负差

将 (4) 与 $W$ 配对，先在长度环上按中心绝对积分，取 $r=p/t$。此时伸缩内外两个波的系数相消，参数积分成为 $dr/p$。每个换元后长度环的绝对费用由
$$
    \frac Cp \sqrt l\min(1,l^{1/2+\eta})\frac{1-e^{-l}}{l^2}
$$
控制，因为 $\|L_{2l}W\|_X\le C\sqrt l$。故可求和、换序及去掉长度截断，得 (1) 及
$$
      p\int\langle W,D_p\rangle_X dm
               =2\int\left\langle W,\frac{1-e^{-\Lambda}}{\Lambda^2}
                                          U_1^-\right\rangle_X dm . \tag{6}
$$
移动的二幂端点最多把每层切为两段。即使把绝对值放在每份积分内，上面的双重求和估计仍成立。

最后对每条切线有 $\langle W,W_q\rangle_X=A_{X,q}$，可先取 $W_a$ 替 $W$，用质量公式送 $a\downarrow0$，另一侧用局部强收敛与 $W_q=(Z_q-Z_{-q})/(2q)$ 的指数尾。故
$$
       \Delta_X(p)=-2p\Re\langle W,D_{2p}\rangle_X
                        +2p A_{X,2p}-p A_{X,p}.
$$
末差按 02 质量参照稿中 $\dot a\in L^1$ 且 $\int\dot a\,dm=0$ 沿固定有限段积分，属于 $L^1$ 且积分零。用 (6) 给 (2)。$W$ 为横反射负字符，故最终可将 $U_1^-$ 写回 $Y_1$。单点等号说明 $\Delta_X(p)=0$ 时正长度上的 $Z_X=0$，会使该中心在 $B$ 的贡献为零，得到严格性。

[even]: ../../20261211-ising-c4-02-entropy/tile/even.md
[vector]: ../../20261211-ising-c4-02-entropy/balance/vector.md
[spin]: ../../20261211-ising-c4-02-entropy/balance/spin.md
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
[kernel]: ../../20261211-ising-c4-02-entropy/infinite/kernel.md
[speed]: ../../20261211-ising-c4-02-entropy/infinite/speed.md
