# 无需历史前提的长段对数下盖

Lacia，ising-07。采用[有限时间 Jensen (1)–(4)](jensen.md)、[相反指数 (1)](opposite.md)、10 [实磁源 (4)、(7)](../../20261211-ising-c4-10-replica-coupling/orbit/green.md)、t16y [变化起点与历史 (1)–(2)](../../20261211-scale-rigidity/sphere/history.md)和各自所引候选链。与 10 [前缀积分 (5)–(6)](../../20261211-ising-c4-10-replica-coupling/orbit/logarithmic.md)同样保留全部实际切线，本页只要求控制一份对数量，即使在提取弱极限时也不先要求固定权的正次幂有界。

## 量和结论

用 $n_Y(t)=\int e^{-tm^2}d\rho_Y(m)$，$m_Y(p)$ 为 10 的无穷远源非增密度。沿同一条实际切线 $Y$，令
$$
 \begin{gathered}
    T_Y(p)=4 n_Y(1/(4p))m_Y(p)\quad (p\ge3),
           \qquad T_Y(p)=1\quad(0<p<3),\\
    f_Y(t)=\log(1+T_Y(e^t)),\qquad
    X_t=Y_{[e^{-t/2}]} .
 \end{gathered}
$$
在 10 的单位中 $T_Y(p)$ 与其 $\mathcal T_Y(p)$ 一致可比，因 $n_Y(1/(4p))\asymp K_Y(1/\sqrt p)/\sqrt p$，可直接按磁质量幂分档。则
$$
    \boxed{\quad
        \liminf_{L\to\infty}\ \inf_Y\
                \frac1L\int_0^L f_Y(t)dt \ \ge\ \log 2.
       \quad}                                                       \tag{1}
$$

若沿任一 $L_j\to\infty$ 及可变化的 $Y_j$，对应的平均趋于 $\log2$，则对每个只含非固定实际切线的紧集 $K$，
$$
       \frac{|\{t\in[0,L_j]:(Y_j)_{[e^{-t/2}]}\in K\}|}{L_j}
                                                   \longrightarrow0 .
                                                                    \tag{2}
$$
因此存在一枚尺度固定切线当且仅当 (1) 取等。不能从 (2) 略去在长段上占比趋零的例外，故此命题与完整 C 有区别。末节给另一份检验。

## 对数历史的作用

固定 $0<\eta<1$，置
$$
     k(l)=\eta(1+l)^{-1-\eta},\qquad
     S_Y(t)=\int_0^\infty k(l) f_Y(t-l)dl .
$$
若 $S_Y(t)\le B$，则对所有 $l\ge0$，
$$
          f_Y(t-l)\le C_B (1+l)^{(1+\eta)/2} .                     \tag{3}
$$
确实用非增密度和磁滑动幂，对 $v\ge0$ 有
$$
        f_Y(t-l-v)\ge f_Y(t-l)-C_0(1+v).
$$
越过 $e^{t-l-v}=3$ 也成立，因为 $m_Y$ 在 $[3,\infty)$ 有共同上盖，$n_Y(1/(4p))\lesssim p^{\beta-1/2}$ 于 $p\ge3$。故若 $A=f_Y(t-l)$ 大于固定常数，在 $l$ 右边长度 $c A$ 的区间值至少为 $A/2$。这样 $A^2\le C B(1+l+A)^{1+\eta}$，分 $A\le1+l$ 与否即证。

特别对每个 $\epsilon>0$，
$$
       \sup_{0<x\le1} x^\epsilon T_Y(e^t x)\le C_{B,\epsilon}.
$$
这给 10 的入口所需历史积分，也给 t16y 的变化起点条件，归一因子取一。关键是 $(1+\eta)/2<1$，因而不需要 $B$ 很小。

记 $d(X)=d_{1/2,1/4}(X)$ 为[有限 Jensen 稿 (4)](jensen.md)所用的连续二点读数。对任意 $t_j\to\infty$、$S_{Y_j}(t_j)\le B$、$(Y_j)_{[e^{-t_j/2}]}\to X$，有
$$
  \liminf_j f_{Y_j}(t_j)
      \ge \log\left(1+\frac{n_X(1/4)}{G_{1/2,X}(1/4)}\right)
      \ge\log(1+e^{-d(X)})\ge\log2-\tfrac12 d(X).
                                                                    \tag{4}
$$
第二步在 $X$ 不固定时严格。首步确实可先取达到下极限的子列，再按 (3) 及变化起点稿提取同一初值。令 $R=e^{t_j}$，$X_j=(Y_j)_{[1/\sqrt R]}$，则
$$
       n_{Y_j}(1/(4R))=\frac{n_{X_j}(1/4)}{\sqrt R K_{X_j}(\sqrt R)} .
$$
用 10 实磁源 (4) 在 $q=1$ 的下盖，接[相反指数 (1)](opposite.md)的第二步即可。此处只在 $X$ 内部计算 $G$，不用它对变化切线的连续性。末步是凸函数在零的切线。

## 长段

由 (4) 与紧性，对 $S_Y(t)\le B$ 的全部时刻，
$$
       p_Y(t):=f_Y(t)-\log2+\tfrac12 d(X_t)
                                       \ \ge\ -o_B(1)\quad(t\to\infty).
$$
若再有 $X_t\in K$，则充分晚后右边可改为某个 $\epsilon_{K,B}>0$。两者均可反设取列并提取收敛的起点，直接与 (4) 矛盾。全部时刻都有 $p_Y(t)\ge-C_1$。

可只考虑 $L\to\infty$、$\int_0^L f_Y(t)dt\le C_2 L$ 的列。由 Tonelli，
$$
        \int_0^L S_Y(t)dt\le(C_2+\log2)L .
$$
因此 $S_Y>B$ 的比例至多 $(C_2+\log2)/B$。先固定 $B$，送 $L\to\infty$，再送 $B\to\infty$，得 $p_Y$ 在长段上的下平均非负。$d$ 是有界连续函数 $J$ 的沿流导数，故 $\int_0^L d(X_t)dt=2(J(Y)-J(X_L))$ 有共同上盖和下盖。这证明 (1)。

若 (2) 不成立，在一列上出现比例至少 $a>0$ 的 $K$。先固定 $B_0$ 足够大，使满足 $X_t\in K$ 且 $S_Y(t)\le B_0$ 的时刻比例至少 $a/2$。除去有限起段即有 $p_Y\ge\epsilon_{K,B_0}$。在余段用另一枚独立 $B\ge B_0$，如上一段次序送极限。则下平均至少 $a\epsilon_{K,B_0}/2$，排除取等。若没有任何固定点，取 $K$ 为全体实际切线即可。反过来固定点处 $T_Y(p)\to1$，由 10 实磁源 (7) 和纯幂时 $n_Y$ 的直接 Gamma 积分得出。

## 固定起点的完整判据

定义连续二点量
$$
      \bar d(X)=\int_0^\infty k(l)d(X_{[e^{l/2}]})\,dl .
$$
则
$$
 \boxed{\quad
     \text{完整 C}\quad\Longleftrightarrow\quad
     \liminf_{R\to\infty} S_{X_{[\sqrt R]}}(\log R)\le\log2
                      \quad\text{对每枚 }\bar d(X)\le0\text{ 的实际切线}.
       \quad}                                                       \tag{5}
$$
充分性只需在 (5) 中下极限有限时取一列。令 $Y=X_{[\sqrt R]},\ t=\log R$，则
$$
      S_Y(t-l)\le (1+l)^{1+\eta} S_Y(t)\qquad(l\ge0).
$$
故每个固定 $l$ 在 (4) 有所需上盖，而它的起点正是 $X_{[e^{l/2}]}$。若 $X$ 非固定，这些线也都非固定。于是用 Fatou 及 (4) 的严格性，(5) 中的下极限严格大于 $\log2-\bar d(X)/2$。这里严格性也可直接在非负可测的逐点下极限与连续函数之差上取积分。$\bar d$ 是有界连续函数 $\int k(l)J(X_{[e^{l/2}]})dl$ 的沿流导数，故如有限 Jensen 稿 (4) 的回归论证，若 C 失败必有非固定 $X$ 使 $\bar d(X)\le0$，矛盾。反向在固定点用 $f_Y(t)\to\log2$ 及该线上有界性即可。本页仍无 (5) 指定的上盖。
