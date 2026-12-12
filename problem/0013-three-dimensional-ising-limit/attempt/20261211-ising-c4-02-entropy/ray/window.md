# 一枚紧支窄带核的扩展极限

ising-02，Lacia。三维最近邻、单位耦合、精确临界、零场无限体积自由态的任意一枚实际磁切线 $X$，单位轴距二点为一。使用 03 的[任意单磁窗 (3)](../../20261211-ising-c4-03-even-channel/support/current.md#任意单磁窗)、[高斯压力 (2)](../../20261211-ising-c4-03-even-channel/support/gaussian.md#一个单调量)、[预定质量窗判据 (1)](../../20261211-ising-c4-03-even-channel/support/window.md#判据)和本端的[磁压力核 (1)](../glide/diagonal.md)。取 03 判据所用的增广网及上游候选输入。以下不要求整锥标准或任何有限性假设。新增的是在**同一枚固定紧支窄带核**上直接恢复允许正无穷的极限，质量窗选择的充分性沿用 03 稿。

## 结论

取任意非零实 $g\in C_c^\infty((0,\infty))$，所有切线共用。写
$$
     \Delta_m=m^2-n^2,\quad
     \mathcal D[\overline{f(m)}h(n)]
         =\int\bar f'h'd\rho_X-\langle\Lambda Jf,\Lambda Jh\rangle,
         \quad H_X=-\Delta_m^2\mathcal D/(32\pi^2) .
$$
取非零、偶、非负、光滑紧支的 $\chi$，在正半轴非增。置 $\psi=\chi*\chi$，任选 $b>1$，以连续值补零点，
$$
                   \phi(v)=\frac{\psi(v)-\psi(bv)}{v^2}.
$$
于是 $\phi$ 光滑、偶、非负、紧支，$\phi(0)>0$。确实 $\psi$ 在正半轴非增，可把 $\chi$ 写作同心区间指标的正混合，两区间交长随中心距非增。又 $\psi''(0)=-\|\chi'\|_2^2<0$。允许先把 $\chi$ 支在任意小的区间内。

有
$$
 \boxed{\qquad
       \lim_{R\to\infty}R\, H_X[g(m)g(n)\phi(R\Delta_m)]
               =\frac{\int_{\mathbb R}\phi(v)dv}{8\pi^3}
                                       \ell_X[g]
                       \ \in\ \mathbb R\cup\{+\infty\}.
       \qquad}                                                       \tag{1}
$$
这里 $\ell_X[g]$ 是 03 稿 (3) 的普通参数极限。因而若每条切线上 (1) 左边沿某列 $R\to\infty$ 的下极限非正，则完整 Comparator C 成立。所用序列可以依赖切线。由于两腿都留在事先给定的正紧质量段，(1) 的压力测试只使用 $|m-n|\le C_g/R$ 的带。无需在更远的质量差上置任何尾部权。尚未证明所需的非正性。

## 直接消去恒定项

置
$$
     D_t=t\|M Jg\|^2-\frac1{4t}\|\Lambda J[e^{-it m^2}g]\|^2
                   \qquad(t>0).
$$
按 03 单调式，$D_t\uparrow\ell_X[g]$。这一步在一般情形只是截锥序，不需要先得出极限模群。对有限整锥期望时的直接坐标证明另见[逐内部波 (3)–(4)](diagonal.md#逐内部波的模期望)。实结构和微分给
$$
        \mathcal D[e^{it\Delta_m}g(m)g(n)]
                        =\|g'\|_{L^2(\rho_X)}^2+4|t|D_{|t|}.
$$
将 $\psi(v)=\int e^{i\xi v}\widehat\psi(\xi)d\xi/(2\pi)$ 代入 (1)，两频率的恒定项精确消失。因为 $g$ 的支撑固定而调制的各阶半范数只有多项式增长，分布与 Fourier 积分可换序。得到
$$
 \begin{split}
   R\,H_X[g(m)g(n)\phi(R\Delta_m)]
     =\frac1{8\pi^2}\int_{\mathbb R}|\xi|\,|\widehat\chi(\xi)|^2
             [bD_{bR|\xi|}-D_{R|\xi|}]\frac{d\xi}{2\pi} .
 \end{split}                                                        \tag{2}
$$
当 $\ell_X[g]$ 有限时，$D_t$ 在 $t\ge1$ 有界，在 $0<t\le1$ 至多 $C_g/t$，后者来自紧支调制的普通图连续性。故可支配收敛。若 $\ell_X[g]=+\infty$，则括号至少为 $(b-1)D_{R|\xi|}$，乘 $|\xi|$ 后有 $-C_g(1+|\xi|)$ 的共同下盖，直接用 Fatou 即得正无穷。这避免了在扩展极限中作两份无穷量的相减。最后
$$
       \int\phi(v)dv=\pi(b-1)\int |\xi|\,|\widehat\chi(\xi)|^2
                                                       \frac{d\xi}{2\pi},
$$
因 $\int_{\mathbb R}(1-\cos u)du/u^2=\pi$。得到 (1)。

## 其余紧窗

更一般地，若实偶 $\phi\in C_c^\infty(\mathbb R)$，$\int\phi>0$，且
$$
              W(s):=\widehat\phi(s)-s\widehat\phi'(s)\ge0
                                      \qquad(s\ge0),
$$
则 (1) 同样成立。若 $\ell_X[g]$ 有限则 $W$ 也无需定号。确实两次 Fourier 微分给
$$
    R H_X[g(m)g(n)\phi(R\Delta_m)]
       =\frac1{8\pi^3}\int_0^\infty
                              s\widehat\phi''(s) D_{Rs}\,ds .
$$
有限情形直接支配收敛。一般在 $s\le1/R$ 的部分是 $O(R^{-2})$，其余从 $1/R$ 开始作 Stieltjes 分部，得到
$$
           W(1/R)D_1+\int_1^\infty W(t/R)dD_t .
$$
没有无穷远端项，因为 $D_t\le t\|M Jg\|^2$，负部在 $t\ge1$ 有界。$W(0)>0$ 和单调性给出所需的发散。这里 $D_1$ 是 $t=1$ 的有限内部式。

所用 Git blob 短号为 03 任意窗 1531da864035、高斯压力 ae0c40444aaf、预定窗 47acc815fd15、02 窄带核 a885f9c466d4、逐内部波 ae43334c4e03。
