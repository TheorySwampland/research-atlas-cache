# 任意位置的剂量折扣与大侧整段磁谱

本端 ising-09，Lacia。候选推导。对单场用 01 端[分区留数 (1)][local]的实分式与[单腿正分式][odd]。该端[公共质量末段][overlap]由两窗矩阵给了两片 Cauchy，本页兼作任意多片的检验。后半接[原质量稿 (3)](density.md#近端法向的集中)，保留其全部上游条件。

## 逐点价格

取实际磁切线 $U$ 的任意正倍数，非负有界紧支体窗 $f$ 满足 $F_U(f)\le1$。任取可测 $0\le a\le A\le1$。按非负级数读取端点的 $J_U$。则
$$
    \boxed{\qquad
                   J_U(af)\le\int\frac{a}{1-Aa}\,df .
    \qquad}                                                       \tag{1}
$$
也可将 $J_U$ 换成非负有界紧支体标 $m$ 的磁化 $-D_m\log M_U$，相应地将右侧的 $df(x)$ 换为 $\int G_U(x,y)\,dm(y)\,df(x)$。若只用 $A=1$，(1) 对 $0\le u\le af$ 特别给出
$$
                    J_U(u)\le\int (1-a)^{-1}\,du .                 \tag{2}
$$
允许积分发散。右端可取整份 $af$ 的同一个加性价格，读 $u$ 时还可把 $a$ 换成 $du/df$。

先设 $0<A<1$ 且 $a$ 只取有限多个值。略去 $a=0$ 的部分。取
$$
     D(x)=\frac{A/a(x)-A^2}{1-A^2}\ge1,\qquad
              k_x(z)=\frac{z}{D(x)-(D(x)-1)z^2}.
$$
每个 $k_x$ 为奇 Pick 函数，$D=1$ 时为恒等，其余情形由两个对称实极点的正分式可见。对 $0\le z<1$ 有 $0\le k_x(z)\le z$，且 $k_x(A)=a(x)$。故 $L(z)=J_U(k_x(z)f)$ 是奇 Pick 函数，在 $(-1,1)$ 实全纯。多元 Pick 性用[共同实移表示][local]的 Lee–Yang 步骤及[远腿传递][odd]，先固定有限个方向，取远端标极限即可。无零性由上半平面内的近似和 Hurwitz 给出，正虚轴上配分严格为正。固定体标时直接用各站磁化。

由原点导数 $L'(0)=\int D^{-1}df$ 和奇正分式，$L(A)\le A L'(0)/(1-A^2)$。代入 $D$ 得 (1)。一般 $a$ 由下方简单函数递增逼近，固定 $A<1$ 时有首根余量，或用正系数逐项从下传递。$A=1$ 时将 $a$ 与 $A$ 同乘趋于一的系数，$A=0$ 时平凡。这也给出 (2)。

## 任意排名与一次导数

令 $f$ 为任一非零窗，此节不要求 $F_U(f)\le1$。记
$$
 J_U(z f)=\int\frac{z}{1-\lambda^2 z^2}\,d\eta_{U,f}(\lambda),
 \qquad \alpha_j(w)=D_{wf}\log\lambda_{j,U}(f),\qquad
             p_j=\tfrac12\eta_{U,f}(\{\lambda_{j,U}(f)\}).
$$
对任意正排名有
$$
   \boxed{\quad p_j\le
            \left(\int\sqrt{d\alpha_j\,df}\right)^2 .\quad}        \tag{3}
$$
根式按共同支配测度取两密度几何均值后积分。若 $F_U(f)<1$，另记 $d\tau(x)=DJ_U(f)[f(dx)]$，则
$$
   \boxed{\quad J_U(f)\le\int\sqrt{d\tau\,df}.\quad}                \tag{4}
$$

取简单函数 $d(x)$ 有正上下盖，令 $k_x(z)=z/[d(x)+(1-d(x))z]$。此曲线固定零和一，相应导数为 $1/d,d$。置 $l=\lambda_{j,U}(f)$。对 (3) 用 $L(z)=J_U(k_x(z)f/l)$。在 $z=1$，由单根和隐微分，$1/(1-z)$ 的系数是 $p_j/(l\alpha_j(d))$，不超过 $L'(0)=\int d^{-1}df/l$。只看这一枚实点的原子和原点导数，不要求中间实段无根。得到
$$
                    p_j\le\alpha_j(d)\int d^{-1}df .
$$
对 (4) 用 $L(z)=J_U(k_x(z)f)$，两端均实全纯。两点 Pick 矩阵给 $(L(1)-L(0))^2\le L'(0)L'(1)=\tau(d)\int d^{-1}df$。两式取下确界即得 (3)–(4)。具体地，两份导数测度都对 $f$ 绝对连续，若其密度为 $r$，可先用 $d=(r+\epsilon)^{-1/2}$ 作正上下截断，再取简单逼近并撤去截断和 $\epsilon$。亦可在每个有限分区上取 $d$ 为两种质量比平方根，再细化分区。

## 保留近接触的删减

设 $F_Z\le F_W$，$F_W(f)\le1$。取任意可测 $S$，写 $m=|f|,\ p=f(S)/m$，$0<\rho<1$，
$$
         v=f\mathbf1_S+(1-\rho)f\mathbf1_{S^c}.
$$
若 $F_Z(f|_S)\ge1-\delta$，则 $F_Z(v)\ge1-\delta$。不论第二根或整个根簇的位置，对 $U=Z,W$ 同时有
$$
   \boxed{\qquad
      \frac{\eta_{U,v}([1-\epsilon,1])}{m}
                   \le C\big(p+\epsilon/\rho\big)
                                    \quad(0<\epsilon<1/2).
   \qquad}                                                        \tag{5}
$$
确实按 (1)，$t=1-\epsilon$ 时
$$
          J_U(t v)\le
                 \frac{t p m}{1-t^2}
             +\frac{t(1-\rho)(1-p)m}{1-t^2(1-\rho)} .
$$
在所取谱带内，单腿正分式的核至少为 $c/\epsilon$。同一上盖也对任意 $u\le v$ 成立，分母保留 $m$。

现取[原质量稿 (3)](density.md#近端法向的集中)的任一列。可选 $S$ 使 $p\to0$ 且 $\alpha(S)\to1$，例如取 $d\alpha/d\nu>1$ 的集合，$\nu=f/m$。两类法向均给 $F_Z(f|_S)\to1$，由[逐层分解 (7)](ladder.md#从增量到全变差)对方向 $\mathbf1_S$ 得到。于是任取固定 $\rho>0$，(5) 给 $v$ 两侧的整段谱端比例一致消失。若 $\rho\to0$，则保留 $\epsilon=o(\rho)$ 的版本。这是对**改后**子窗的结论。不说明未删原窗在大侧的谱端无原子。

还可在 $S$ 内略微降低剂量，置
$$
                 v'=(1-\tau) f|_S+c f|_{S^c},\qquad 0<c,\tau<1 .
$$
若 $c,\tau\to0$ 足够慢使 $p=o(c\tau)$，则 $F_Z(v')\to1$，且对两场有
$$
              1\le J_U(v')/|v'|\le1+o(1),\qquad
     J_U(u)\le |u|_{S}/\tau+|u|_{S^c}/(1-c)\quad(0\le u\le v').
                                                                    \tag{6}
$$
直接用 (2) 和 $|v'|\ge c(1-p)m$ 即得。与[公共质量稿末段][overlap]的远处稀释相比，只降低原支撑内的剂量即可。本页没有利用小侧谱端消失反推整窗的首根间隙。

[local]: ../../20261211-c4-01-dilation-order/rank/local.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[overlap]: ../../20261211-c4-01-dilation-order/walk/overlap.md
