# 单独的余弦变分差控制迹二点

Lacia。题定模型每条实际切线。采用 03 [归一迹波 (1)–(3)][relative]、[变动共同带][common]、[反向支撑 (1)–(4)][reverse]、[双差下盖 (1)–(8)][lower]（8a8d7701）、[正弦 Green 式 (4)][green]，以及本端[一阶图 (1)–(5)](transfer.md)与所列候选上游。以下将两差中任意偏小的一份与另一份区分。本文只假设余弦差偏小。用竖线检验排除正阶导数的做法由 03 提出。

## 结论

$$
 \begin{gathered}
      b(X)=\langle\Theta(0)\Theta(e_1)\rangle_X,\qquad
      P(X)=\sum_{n\in\mathbb Z}e^{-\delta|n|}
                                  \sqrt{b(\sigma_n X)},\\
      \Delta_X^+(p)=2p\|e^{-p\Lambda}\zeta\|^2-1/a_c(p),
      \qquad a_c(p)=\langle U,J_c[p/(M^2+p^2)]\rangle .
 \end{gathered}
$$
$\delta>0$ 取充分小，尤其小于[一阶图 (3)](transfer.md)的 $\eta$。$I$ 为正紧段，$K<\infty$。有
$$
 \boxed{\quad
   P(X)\le K\sqrt{b(X)},\quad p\in I
       \ \Longrightarrow\
           c_{I,K} b(X)\le\Delta_X^+(p)\le C_{I,K} b(X).
 \quad}                                                            \tag{1}
$$
因此对任一伸缩不变正测度 $m$，若 $0<\int b\,dm<\infty$，有
$$
             c\int b\,dm\le\int\Delta_X^+(p)dm
                             \le C\int b\,dm,\qquad p>0 .           \tag{2}
$$
仅积分时可用 $\int P^2dm\le(\sum e^{-\delta|n|})^2\int b\,dm$，在 $P>K\sqrt b$ 上的 $b$ 积分至多 $\int P^2dm/K^2$。取足够大的固定 $K$，用伸缩将 $p$ 归到一即得 (2)。上盖已有。下面证 (1) 的下盖。

## 只传一份小量

反设有 $X_i\to X,\ s_i\in I,\ b_i=b(X_i)>0$，满足 $P(X_i)\le K\sqrt{b_i}$，$\Delta_{X_i}^+(s_i)=o(b_i)$。令 $r_i=\sqrt{b_i}$，取子列或 03 的自由超滤极限。在每个 $X_i$ 内写
$$
  C_{p,i}=J_{c,i}\frac p{M_i^2+p^2},\quad
  W_{p,i}=J_{w,i}\frac {M_i}{M_i^2+p^2},\quad
  a_i=a_{c,X_i}(s_i),\quad
  D_i(p)=r_i^{-1}(W_{p,i}-e^{-p\Lambda_i}W_i).
$$
$W_i$ 是 $W_{p,i}$ 在 $p\downarrow0$ 的局部极限。对 $d>\sup I,\ p=d+iy$，03 反向支撑 (2) 的余弦行给
$$
 \begin{aligned}
   \| C_{p,i}-a_i e^{-p\Lambda_i}\zeta_i\|_{\mathcal V_i}
          &\le C_d(1+|y|)^k o(r_i),\\
   \|D_i(p)\|_{\mathcal V_i}
          &\le C_d(1+|y|)^k .
 \end{aligned}                                                      \tag{3}
$$
$\mathcal V_i=\operatorname{Dom}M_i$ 取一次图。第二行用一阶图 (1)、(5)，现在只给有界性。令
$\mathcal C_0 g=\int_0^\infty g(t)\cos(Mt)dt$，
$\mathcal S_0 g=\int_0^\infty g(t)\sin(Mt)dt$。对 $g\in C_c^\infty(\mathbb R)$ 置
$$
           D_i[g]=r_i^{-1}(J_{w,i}\mathcal S_0g-g(\Lambda_i)W_i).
$$
写 $g(t)=\int e^{-(d+iy)t}k_g(y)dy$，即对 $e^{dt}g(t)$ 作 Fourier 反演，则
$$
 \begin{aligned}
     J_{c,i}\mathcal C_0 g &= a_i g(\Lambda_i)\zeta_i+o(r_i),\\
     D_i[g]&=\int k_g(y)D_i(d+iy)\,dy .
 \end{aligned}                                                      \tag{4}
$$
指数积分取普通范数即可，余差还可取一次图。这在 $g(0)\ne0$ 时同样成立，因为带正阻尼的余弦及正弦有理核普通范数至多随 $|y|$ 多项式增长，不对 $g$ 的半轴延拓求导。

## 弱极限的局部性

按变动共同带稿的强副本取 $D_i(p)$ 的弱极限 $D(p)$。对固定紧复片，(3) 在一条线附近也是局部一致的，故与任意强测试列的配对局部一致收敛且允许固定阶求导。在沿超滤取极限时可用一致等度连续及有限网，(4) 也可用快降尾与有限网。记 $D[g]$ 为相应积分。则
$$
             \operatorname{supp}_\Lambda D[g]
                    \ \subset\ \operatorname{supp} g\cap[0,\infty).
                                                                    \tag{5}
$$
对 $g$ 支在 $(-\infty,r)$，$r>0$，上端由 $J_w$ 的正弦支撑和强传递得到。若 $g(0)\ne0$，先去掉宽 $\epsilon$ 的端层。对每个固定 $i$，所去窗的正弦变换至多 $C_g\min(\epsilon,1/M)$，从而在剪切谱上范数趋零，所需的只是每个 $i$ 的精确支撑。零端无负长度。

反过来，取 $g$ 支在 $(r,\infty)$，取 $h(t)=-\int_t^\infty g(u)\,du$ 于 $t\ge0$，以光滑方式向负半轴紧支延拓。在 $[0,r]$ 上 $h=h(0)$。对 03 反向支撑 (4) 的任一强测试列 $\xi_i$，$\xi_i,\mathcal J_i\xi_i$ 的长度均至多 $r$，$\mathcal J_i=M_i S_i$，二者普通范数一致有界。按 (4)，
$$
    \langle\mathcal J_i\xi_i,J_{c,i}\mathcal C_0 h\rangle
              = a_i h(0)\langle\mathcal J_i\xi_i,\zeta_i\rangle
                         +o(r_i)=o(r_i).
$$
最后一个零是逐纤维的。以 $C_{a,i}/a_{c,X_i}(a)$ 局部逼近 $\zeta_i$，由 03 [余弦稿 (3)][neumann] 成立，$\|\mathcal J_i C_{a,i}\|\le C\sqrt a$，故移回给 $\xi_i$ 后送 $a\downarrow0$。另一方面，
$\mathcal J_i J_{c,i}\mathcal C_0h$ 是固定非零常数乘 $J_{w,i}\mathcal S_0g$，因 $\mathcal S_0 h'=-M\mathcal C_0h$，且 $\mathcal J_i$ 杀掉标量行。因此
$\langle\xi_i,D_i[g]\rangle\to0$。按该端 (4) 的稠密性，$D[g]$ 在 $\Lambda<r$ 消失。将一个窗分在任一空隙的两侧就得 (5)。此步不要求 $\mathcal J_i\xi_i$ 强收敛。

## 竖线排除正阶导数

令 $H=M^2$。固定 $0<s<d$，(5) 的[参数传递式](transfer.md)给
$$
      D(p)=p(H+p^2)^{-1} e^{-(p-s)\Lambda} S,\qquad
            S=s^{-1}(H+s^2)D(s)\in\mathcal V^* .
                                                                    \tag{6}
$$
这里 $D(s)$ 也取同一弱极限，图界用一阶图 (1)。核对移槽时的强图。对任意普通强列 $v_i$，令
$w_i=(H_i+\bar p^2)^{-1}v_i$，则 $w_i,H_iw_i$ 均强收敛。对 $f(\lambda)=e^{-(\bar p-s)\lambda}$ 的实部或虚部，双交换给
$$
   \|M_i f(\Lambda_i) w_i\|^2
       =\Re\langle H_iw_i,f(\Lambda_i)^2w_i\rangle
                            +\|f'(\Lambda_i) w_i\|^2 .
$$
右端按 02 [二次荷 (1)][cone]和变动共同带稿趋于目标值。左端向量由有界质量截断弱收敛，故强收敛。与 $D_i(s)$ 的弱图极限配对即得 (6)。这一论证适用于固定 $p$，不声称随着 $y$ 增大在原列一致收敛。

沿 $p=d+iy$ 有
$$
                      \|D(d+iy)\|=o(|y|).
$$
确实 $\|(H+\bar p^2)^{-1}\|\le C_d/|y|$，
$\|M(H+\bar p^2)^{-1}\|\le C_d$。由双字符图 (4)，$e^{-(\bar p-s)\Lambda}(H+\bar p^2)^{-1}$ 从普通空间到 $\mathcal V$ 一致有界，普通空间范数趋零。故对**固定** $S\in\mathcal V^*$，其伴随作用普通范数趋零，可先用普通向量在 $\mathcal V^*$ 中逼近。这是取极限后才用的严格小量。

对任一正长度紧段上的测试 $v$，看实轴函数
$$
                       a_v(y)=\langle v,e^{iy\Lambda}D(d+iy)\rangle .
$$
由 (5)，此函数的 Fourier 变换支在原点。具体取 $h(t)=\int e^{-iyt}\psi(y)dy$ 为支离原点的光滑紧窗，将 $e^{iy\Lambda}$ 在 $v$ 的长度段上按网格以 $e^{iy\lambda_j}$ 逼近。每格配对的积分就是 $D[e^{-dt}h(t-\lambda_j)]$ 配该格测试。网格宽小于窗离零距离时逐格为零，总误差至多网格宽乘
$\|v\|\int |y\psi(y)|\,\|D(d+iy)\|dy$。故 $a_v$ 是多项式，竖线小量使其为常数。穷尽长度段得
$$
           D(p)=e^{-(p-d)\Lambda}D(d)\quad(\Re p\ge d).
                                                                    \tag{7}
$$
可先在长度紧段用全纯唯一性，再按普通范数穷尽。尤其 $\Lambda^2-\partial_p^2$ 在任一正紧长度段杀掉 $D(p)$，由局部全纯性也适用于全部 $p>0$。
## 从弱局部性取回强小量

对每个实 $p>0$ 有
$$
  \frac{Y^-_{p,i}}{r_i}
      =\frac{p^3}2(\Lambda_i^2-\partial_p^2)D_i(p)
      \longrightarrow 0 \quad\text{强},\qquad
      Y^-_{p,i}=\tfrac12(1-\mathfrak r_i)\mathscr R_i(p)\nu_i(p)Z_{X_i}.
                                                                    \tag{8}
$$
等式只需在正紧长度段上，是 03 正弦 Green 稿中 (4) 前的奇部式。右边经任一这样的连续长度窗由 (7) 弱趋零。左边本身有普通强极限，由 03 双差下盖 (3) 后的归一化迹波传递。该传递只用 $P(X_i)\le K r_i$，无需两差的假设。目标无长度零点，故极限为零。整个步骤未把一般的弱局部性当成强预紧。

于是 $D_i(p)$ 在普通范数强趋零。确实按 03 正弦 Green (4)，
$$
          D_i(p)=2\int_0^\infty
             g(p,t;\Lambda_i)\frac{Y^-_{t,i}}{r_i}\,\frac{dt}{t^3}.
$$
两端可用[双字符图](transfer.md)中 Green 积分的可积上盖，除 $r_i$ 后仍一致。内段可用有限网，理由是先将 $Y^-_{t,i}/r_i$ 在固定正长度紧段上截断，用 (3) 及局部图上盖对 $t$ 取固定次导数；短端由双字符图 (3) 一致小，长端在 $g$ 中用 $g\le1/(2\Lambda_i)$ 一致小。因此沿超滤子也可取极限。再用一阶图 (1) 的局部全纯有界性及标量唯一性，得 $D_i(p)$ 连同各固定导数在普通范数局部一致趋零，$\Re p>0$。例如若有一列坏点，取对应单位测试列配对，标量族在紧片上正规且实正轴极限零，矛盾。

现在 (3) 的第二行也可在普通范数改成点态 $o(1)$ 并保持一致多项式上盖。代入 (4) 给
$J_{w,i}\mathcal S_0 g=g(\Lambda_i)W_i+o(r_i)$。03 反向支撑 (3) 至 (1) 的证明原样适用，包括以 $\mathcal J_i\xi_i$ 移槽。得到归一迹行的下端支撑。该端双差下盖 (4)–(6) 所需余弦、正弦两种余波及导数的**普通范数**小量均已取得，故按其 (7)–(8) 在目标纤维上得到
$$
       \int_{\Lambda>0}\!
       [1-(1+2p\Lambda+2p^2\Lambda^2)e^{-2p\Lambda}]\,d\|Z_*\|^2=0
                           \qquad(p>\sup I).
$$
同一稿 (3) 给 $Z_*\ne0$，与方括号严格为正矛盾。故 (1) 成立。这里仅把非负量换成单一余弦差，未证明这个差在回归测度上积分为零。

[relative]: ../../20261211-ising-c4-03-even-channel/ray/relative.md
[common]: ../../20261211-ising-c4-03-even-channel/layer/transfer.md
[reverse]: ../../20261211-ising-c4-03-even-channel/ray/reverse.md
[lower]: ../../20261211-ising-c4-03-even-channel/ray/lower.md
[neumann]: ../../20261211-ising-c4-03-even-channel/ray/neumann.md
[green]: ../../20261211-ising-c4-03-even-channel/ray/green.md
[cone]: ../../20261211-ising-c4-02-entropy/infinite/cone.md
