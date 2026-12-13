# 双频率核在全倍率比上的两项扣除

ising-max-03，Lacia。固定题定模型。采用[两字符 (1)–(7)](subtract.md)（`bbffad10`）、[双频率 (1)–(2)](tail.md)及 02 [逐条包络 (3)–(4)][weight]、[尺度导数 (2)][derivative]、[逐条实轴扣除 (1)][real]、08 [置换 (1)][permutation]及各自候选上游。后四稿 Git blob 依次为 `fda5b2291258`、`558aefb90167`、`9f8d5b39fe7f`、`1a483da81973`。这里的 $F_X$ 是两参数函数，三参数余项写作 $\mathfrak F_X$。

## 结果

写
$$
 \begin{gathered}
    a_0(X)=\tfrac12\int\frac{d\rho_{2,X}(u)}{1+u^2},\quad
    f(X)=\mathfrak F_X(1,1,1),\quad
    j(X)=-\frac{729 f(X)}{16a_0(X)},\\
    P(X)=\sum_{n\in\mathbb Z}e^{-\delta|n|}\sqrt{b(\sigma_nX)},
    \qquad F_X(y,r)=c_X(\nu(y)Z_r)/y^2,\qquad
    K_X(y,r)=\frac{1+(y-r)^2 F_X(y,r)}{(y+r)^2}.
 \end{gathered}
$$
取 $\delta>0$ 充分小，低于[两字符 (2)](subtract.md) 的 $\eta$ 和 $1/2$。下标 $*$ 表以 $a_0(X),f(X)$ 生成的参照，对 $u=|y|,\ v=|r|,\ d=u+v$ 定义
$$
 \begin{aligned}
   F_{*,X}(y,r)&=-\frac1{d^2}
                  +4j(X)\mathbf1_{yr<0}\frac{uv(u-v)^2}{d^6},\\
   K_{*,X}(y,r)&=\frac{4uv}{d^4}
       \big(\mathbf1_{yr>0}+j(X)\mathbf1_{yr<0}\big).
 \end{aligned}
$$
对每条实际切线和 $0<|y|\le1,\ r=1$，有
$$
 \boxed{\quad
       |F_X(y,1)-F_{*,X}(y,1)|\le C_\gamma P(X)^\gamma,\qquad
       |K_X(y,1)-K_{*,X}(y,1)|\le C_\gamma P(X)^\gamma
                         \quad(0<\gamma<1).
 \quad}                                                            \tag{1}
$$
包括 $y=-1$ 以连续值读。交换两参数并同时换单位可用至任意比。特别有 $|1+d_X(1)|\le C_\gamma P(X)^\gamma$，其中 $d_X(1)=c_X(\Lambda^2 Z_1)/2$。$P=0$ 时直接给出两个方向的全频率核。与 02 [一次上盖][linear]相容，此时 $|j(X)|\le1$。

## 有包络的 Green 积分

在[两字符 (4)、(7)](subtract.md)的 $[d',2d']$ 段，取 $G_{d'}(X)=C\langle d'\rangle_\delta P(X)$，$\langle v\rangle_\delta=\max(v^\delta,v^{-\delta})$。在单位段，质量图上盖、$\dot a_0,\ddot a_0$ 由 02 逐条包络及[导数稿 (1) 后][derivative]给出。对 $V_t$ 在长度 $l$ 的一段，包络至多 $C\min(1,l^2)l^{-1/2}\langle l\rangle_\delta P$，故 $l\le1$ 时仍有 $O(l^{1/2+\eta}P)$，可取 $\eta<1/2$。一般段用 $P(\sigma_s X)\le C e^{\delta|s|}P(X)$。于是该稿 (7) 后的小 $d'$ 和大 $d'$ 两个和仍收敛，给
$$
         \|R_p^\pm\|_X\le C p^{-1/2}\langle p\rangle_\delta P(X).
$$
又 $|a(p)-2a_0(X)|\le C\langle p\rangle_\delta P(X)$，由对数导数上盖积分。因而若 $\epsilon=\pm1,\ p>0$，令
$$
           B_\epsilon=-2a_0(X)\zeta+\epsilon W ,
$$
有逐条式
$$
 \boxed{\quad
    \|Z_{\epsilon p}-(1+p\Lambda)e^{-p\Lambda}Z
                        -p e^{-p\Lambda}B_\epsilon\|_X
                  \le C\sqrt p\,\langle p\rangle_\delta P(X).
 \quad}                                                            \tag{2}
$$
指数主波在长度带上的范数用 $\|L_l B_\epsilon\|\lesssim\sqrt l$。这把 02 [固定切线右逆 (2)][ordinary] 的局部系数指定到一次包络的误差，避免用差商求零频率斜率。

## 穿过中槽零点

写 $Q_X(x,y,z)=\langle Z_x,\nu(y)Z_{-z}\rangle$，令
$$
 \begin{split}
   Q_*(x,y,z)&=
   a_0(X)\frac{4|xz|\mathbf1_{xz<0} y^2}{(|x|+|z|)(|x|+|z|+|y|)^2}\\
       &\quad+729 f(X)\mathbf1_{x,y,z\ \mathrm{同号}}\,
            \frac{|xyz|\,y^2(x+z-y)^2}{(|x|+|z|+|y|)^6}.
 \end{split}
$$
对 $|x|,|z|$ 在任意正紧段，$0<|y|\le C_0$，有
$$
             |Q_X(x,y,z)-Q_*(x,y,z)|\le C y^2 P(X).                 \tag{3}
$$
离开 $y=0$ 已是 02 逐条实轴扣除 (1)。以下说明多出的 $y^2$。

先看 $|x|+|z|$ 在正紧段、单个 $|x|$ 可趋零，$|y|$ 在正紧段的情形。不妨 $|x|\le|z|$。将 $x,z$ 换成同符号各自保留、绝对值均为 $(|x|+|z|)/2$ 的 $x',z'$，乘 $|xz|/|x'z'|$。两次 $Q$ 相减，按 (2) 两端指数主波的乘积精确消失。每份含 $Z$ 的项为 $O(P)$，因为 $|\nu(y)|\le C\min(1,\Lambda^2)$，将半份幂各给一侧，应用 $\|\mathbf1_{\Lambda>l}Z\|\le C l^{-1/2}\langle l\rangle_\delta P$ 在短端与长端分段求和。每份含 (2) 余波的项也是 $O(P)$，因 $\sqrt{|x|}\langle |x|\rangle_\delta$ 有界。$Q_*$ 的相同差为零，故
$$
        |Q_X(x,y,z)-Q_*(x,y,z)|\le C P(X)                           \tag{4}
$$
即使有一枚外槽趋零也成立。

回到 (3)，此时外槽均离零。对 $Q_X/y^2$ 可作同样固定和替换。对 $Z$ 和指数波在长端用指数界，余波与原来的一端配对时将 $\Lambda^2$ 全部给原来的 $Z_x$ 或 $Z_{-z}$。另一份余波与指数主波配对时将其给指数主波。于是消去两主波的差仍为 $O(P)$，无需 (2) 带长度平方权的版本。故只须取 $|x|=(|x|+|z|)/3,\ |z|=2(|x|+|z|)/3$，符号各自保留。

08 置换给
$$
   Q_X-Q_*=d_X^{\rm rat}+y^2(x+z-y)^2\,\mathfrak F_X^\flat(x,y,z),
$$
$\mathfrak F_X^\flat$ 是 02 逐条实轴扣除稿的完全对称余项。$d_X^{\rm rat}$ 为 08 特解 $G_M$ 在 $d\rho_2-(4a_0/\pi)dM$ 上的积分。若三槽至多一枚可趋零，有 $|d_X^{\rm rat}/y^2|\le C P(X)$。为核实，除去 $y^2$ 后分子有因子 $M^2$，出现一枚小分母 $M^2+s^2$ 时先写 $M^2/(M^2+s^2)=1-s^2/(M^2+s^2)$，其余两分母的有理因子取在 $M^2=-s^2$ 的值加 $M^2+s^2$ 倍的有理函数。这样只新增 $s(a(s)-2a_0)$ 乘有界系数，离零的单、双分母用 02 [一次误差的实有理差][linear]。若另两极点重合，仍用该处的单纯形平均。将 $x,y$ 交换，在新次序上 $(y+z-x)^2$ 有统一正下盖，因为 $||x|-|z||$ 离零而 $|y|$ 足够小。由 (4) 及刚才的有理差，$\mathfrak F_X^\flat=O(P)$。换回即得 (3)。

## 读出两个主核

在 $r>0$ 的固定正紧段内，$|\nu(y)|/y^2\le\Lambda^2/2$。由 (2) 和 $B_++B_-=-4a_0\zeta$，
$$
     F_X(y,r)=-\frac{1}{a_0 r y^2}
                      \sum_{\epsilon=\pm1} Q_X(\epsilon r/2,y,-r/2)
                         +O_\gamma(P^\gamma).                      \tag{5}
$$
具体地，左边的主项为 $r\langle\zeta,\nu(y)e^{-r\Lambda} B_+\rangle/y^2$。右边展开两个指数波的乘积给同一项。含 $Z$ 的误差在长度环上按 $\|\mathbf1_{\Lambda>l}Z\|$ 的一次包络估计。左边若含余波，须与无指数的 $\zeta$ 配对。按 (2) 中的普通上盖及单条指数上盖插值，在长端得到 $C_\gamma e^{-c_\gamma l}P^\gamma$ 的逐环费用，足够再付 $l^{5/2}$ 求和。这里没有把不带长度权的一次包络直接用于 $\zeta$。

将 (3) 的 $Q_*$ 两项代入，第一项来自 $\epsilon=+1$，第二项仅在 $\epsilon=-1,\ y<0$ 出现，给 $F_{*,X}$。故 (1) 首式在此证明中采用 $C_\gamma P^\gamma$ 上界。

在 $y$ 离 $-1$ 时直接代入 $K_X$，得第二式。在 $y$ 接近 $-1$ 时，令 $r$ 在 $1$ 附近变化。两份 $F$ 关于 $r$ 在略大实段的任意固定阶导数一致有界，真核用[尾稿](tail.md)中的复小盘与长度尾。实段的 $O_{\gamma'}(P^{\gamma'})$ 误差用高阶差分插值到二阶，任给 $\gamma<\gamma'<1$ 可取足够多阶保留 $\gamma$。例如在步长 $h=P^{\gamma'/n}$ 上用 $n$ 点插值，多项式二阶导误差由第 $n$ 阶上盖给 $O(h^{n-2})$。因 $1+(y-r)^2F$ 和参照均在 $r=-y$ 至少二阶消失，对二阶差积分两次即可除去 $(y+r)^2$。这证明 (1) 的两份 $\gamma$ 次幂版本。最后以 $y\to0$，由 $|\nu(y)|/y^2\le\Lambda^2/2$ 及长度尾支配，得到 $1+d_X(1)$ 的相应上盖。

[weight]: ../../20261211-ising-c4-02-entropy/infinite/weight.md
[derivative]: ../../20261211-ising-c4-02-entropy/infinite/derivative.md
[real]: ../../20261211-ising-c4-02-entropy/infinite/real.md
[permutation]: ../../20261211-ising-c4-08-even-spectrum/permutation.md
[linear]: ../../20261211-ising-c4-02-entropy/infinite/linear.md
[ordinary]: ../../20261211-ising-c4-02-entropy/infinite/ordinary.md
