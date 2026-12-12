# 固定外表的首根阈值只需旧增量有界

Lacia，ising-max-04（t180）。候选。用 09 [阈值 (2)](../../20261211-ising-c4-09/projection/threshold.md)（43add4d1）、[同一近表 (1)](../../20261211-ising-c4-09/projection/interior.md)（7aa77c7b）、04 [无宿主半径的两标式 (1)](extend.md)（cd70f268）、[一阶势 (3)](moment.md)（f2248b16）。后半给有限网格的反向比较，不要求两场各自的近表有固定余量。

## 一个阈值

在题定实际磁切线任意正单位上，取非负有界紧支体表 $A,B,u,v$。$\operatorname{supp}(u+v)\subset Q_r(o)$，$B$ 支在 $Q_R(o)$ 外，$R/r\to\infty$。$u\ne0$，$F(A+B+u)=1$，$F(A+u)<1$，$F(A+v)<1$。记
$$
             I(c)=J(A+c)-J(A),\qquad g_r I(u)\le C_0 .
$$
则有
$$
 \boxed{\quad
     \begin{aligned}
       F(A+B+v)\le1&\ \Longrightarrow\ I(v)\le(1+o(1))I(u),\\
       F(A+B+v)\ge1&\ \Longrightarrow\ I(v)\ge(1-o(1))I(u).
     \end{aligned}
       \quad}                                                      \tag{1}
$$
误差只读 $C_0$ 和倍率。对 $I(v),J(A)$ 没有预置上盖。

取 $2r<|z-o|_\infty<3r$。沿 $c=u,v$，在 $a=A+t c$ 与 $a+B$ 均根前时写 $D=h_z(a)/(q_z(a+B)-q_z(a))$。09 阈值 (2) 在使用固定余量之前已经给出
$$
   \left|\frac{dD}{dt}+\frac{dI(tc)}{dt}\right|
                 \le C\eta (1+C g_r D)^2\frac{dI(tc)}{dt},
                          \qquad\eta=\eta(r/R)\longrightarrow0.
$$
在其右端使用无宿主半径的两标式 $\Gamma_{iz}(a)/(h_i(a)h_z(a))\le C g_r^2$ 即可。沿旧表从 $t=1$ 的 $D=0$ 走回零。到 $g_r D=2C_0+1$ 前右侧都是 $o(1)$ 乘非负导数，故达不到，且 $D(0)=(1+o(1))I(u)$。沿新表从零到终点或首次根，$D$ 非增，同一估计给 (1)。这里仅用固定一行的严格根前与点方向首极点正性。若 $v=0$，首行直接成立，第二行前提不成立。

## 用整格在内侧留一个空盒

以下两场均读题定模型，$g=g_W\asymp g_Z$。用 09 [真网格极值](../../20261211-ising-c4-09/projection/grid.md)（ce6d9a5b），$F_W(w)=F_Z(z)=1,\ z=w/\rho$，$\rho\to1$，对于宿主内同网格非负表皆有 $F_Z(f/\rho)\le F_W(f)$。记 $w^W=w,\ w^Z=z$。$Q_L$ 和 $D$ 是以同一处为心的盒，$Q_s\subset D\subset Q_{2s}$，$D$ 由整格组成。$l$ 为网宽。假定 $l/s\to0,\ s/L\to0$，$D$ 碰正质量，且
$$
                g_s J_U(w^U|_{Q_L})\to0\qquad (U=Z,W).             \tag{2}
$$
$Q_L$ 不必在宿主内，两表在宿主外延零。记
$$
    a_U=w^U|_D,\quad A_U=w^U|_{Q_L\setminus D},\quad
                 I_U=J_U(A_U+a_U)-J_U(A_U).
$$
有
$$
                   \boxed{\qquad I_Z\ge(1-o(1))I_W .\qquad}        \tag{3}
$$
这里空盒必须容纳一份网格体概率 $f$，支在 $Q_{s/2}$、密度至多 $C s^{-3}$，故要求中心在宿主闭包内或 $Q_{s/2}$ 在宿主内有固定体积分数。若盒心在外，亦可将 $D$ 删空后在 $D$ 内取到外界仍有距离 $c s$ 的一份这样的试验。本页下游只取中心在宿主闭包内。因 (2)，$Q_L$ 不含全部非零格，且中心在宿主闭包时宿主边长至少 $L$，可向内取一卦限。

用 $p f$ 替换 $a_W$，$0\le p\le I_W$，并在小侧相应使用 $p f/\rho$。两侧对应的新近表都严格根前，且
$$
        p\le J_W(A_W+p f)-J_W(A_W)\le (1+o(1))p .                \tag{4}
$$
确实若 $g_s J_U(A_U+c p'f)$ 尚小，$c=1$ 或 $1/\rho$，$0\le p'\le p$，在 $f$ 的每点用一阶势。半宽 $t<s/3$ 的限制仅有体试验，磁荷至多 $C p'(t/s)^3$，由局部首根上盖 $C g_t p'(t/s)^3\ll1$ 和正分式。后者的首根上盖可用真空方差。较大半径的磁荷都不超过当前磁荷 $j$。二幂求和给 $\log h_x\le C (g_s j)^2$。从 $p'=0$ 到 $g_s j$ 首次到达小固定门槛前，每单位新增量至多 $2c$，依 (2) 不可能到达门槛，亦不能先碰到磁荷发散的首根。回代得 (4)。

取 $p=(1-\epsilon) I_W$，令 $\epsilon\downarrow0$ 足够慢，严格覆盖 (4) 及 (1) 的相对余项。用 (1) 次行的逆否，大侧替换后整表严格根前。网格序给小侧也严格根前，用 (1) 首行即有 $p/\rho\le(1+o(1)) I_Z$，得 (3)。

## 去掉同盒内的远层

设 $D\subset Q_{2s}$，$d$ 是任一 $4s\le d\le L$。在 (2) 下有
$$
     I_U=(1+o(1))\left[J_U(w^U|_{Q_d})-
                                      J_U(w^U|_{Q_d\setminus D})\right] .
                                                                    \tag{5}
$$
沿外侧 $w^U|_{Q_L\setminus Q_d}$ 追加，内侧增量写成 $D_{a_U}J$ 沿 $t a_U$ 的积分。外方向 $e$ 与内标相距至少 $2s$。无宿主半径的两标式给
$$
          D_e\log D_{a_U}J(v+t a_U)
                 \le C g_s D_e J(v+a_U)
$$
对当前去内表 $v$ 成立。沿外方向总共不超过 $C g_s J_U(w^U|_{Q_L})=o(1)$，得 (5)。无须把 $Q_L$ 的总荷与内增量作乘法比较。
