# 无限轨道上的平坦解扣除

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。复用 02（本地版本 `ce6b7c48`）的[端点平衡](../../20261211-ising-c4-02-entropy/balance/return.md)、[截锥](../../20261211-ising-c4-02-entropy/balance/cone.md)、[单纤维接触](../../20261211-ising-c4-02-entropy/balance/zero.md)、[有理式](../../20261211-ising-c4-02-entropy/balance/rational.md)、[完整向量式](../../20261211-ising-c4-02-entropy/balance/vector.md)及其上游。径向表示采用 08（本地版本 `6d7564a4`）的[伸缩约定](../../20261211-ising-c4-08-even-spectrum/radial.md)。各上游仍按候选，不重审实时间重构、模理论、完整向量式或原格慢漂选择。本页给出这些前提下的积分转移证明，未证明 C。

## 结论

只需 02 所得的伸缩不变测度 $m$，支在非固定切线集 $S$，总质量可无穷。假定 $\int_{S}\sqrt{b(X)}\,dm(X)<\infty$ 和该端[平衡稿末节](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)的结论，$b(X)$ 为单位距应力迹二点。若 C 失败，候选输入给出一份这样的测度且 $\int b\,dm=1$。以下用 $\Lambda=\sqrt{\kappa}$，按完整向量稿 (1) 两个无迹标签都没有零长度分量。在 $\Lambda>0$ 上写
$$
 \begin{gathered}
   Z=J_{t}1=-J_{\ell}1/2,\qquad
   v_{p}=J_{t}\frac{p^{2}}{p^{2}+M^{2}}-J_{w}\frac{Mp}{p^{2}+M^{2}},
   \qquad Z_{p}=Z-v_{p},\\
   g=-v_{1},\quad F=\lambda Z_{1}=c+\lambda g,\quad
   N=\nu(1)Z,\quad B=\Re\langle Z,N\rangle,\quad J=2B-\|N\|^{2}.
 \end{gathered}
$$
这里 $M$ 为输入质量，$\nu(p)=I-\mu(e^{ipx})$，$\lambda$ 为长度，$Z=c/\lambda$ 只在正紧带上使用。$B,J$ 均为全轨道的真积分。存在广义角向量 $h$，扣去
$$
                    g_{\circ}(\lambda)=e^{-\lambda}h,\qquad
                    F_{\circ}(\lambda)=\lambda e^{-\lambda}h
$$
后，$g,F$ 及下列各式用到的导数都具有够强的带权二次可积性。记 $[L]$ 为 $L$ 的平方模减同式的平坦平方模后的全积分，具体定义在 (8)。有
$$
 \boxed{\begin{gathered}
     A=[F]=[F']=[\lambda F'']=\tfrac12[g]
                              =\tfrac13[\lambda^{2}g''],\\
     P=[\lambda F'],\qquad Y=[\lambda F],\\
     B\le J=\tfrac54 A-\tfrac12 P-\tfrac14 Y,\qquad
                 2B=\Re\int_{0}^{\infty}\langle c,F\rangle\,d\lambda .
 \end{gathered}}                                                     \tag{1}
$$
故 [08 联合谱排除稿 (3)](../../20261211-ising-c4-08-even-spectrum/helicity/exclude.md) 的范数和式及[本端四阶平方](../length.md)可直接在总质量无穷时读成扣除后的有限实数。这里不需要 $A,C$ 强对易，也不使用 06 的三变量余项或两次位置差的倒数律。$A,P,Y$ 各自未断言非负，取线性组合时必须检查其平坦值。

## 两个互补的权

固定 $0<\epsilon<1/2$，令
$$
                w(X)=\sup_{t\in\mathbb R}
                         e^{-\epsilon|t|}\sqrt{b(\sigma_{t}X)} .
$$
它严格正、有界且可积，$e^{-\epsilon|s|}\le w(\sigma_{s}X)/w(X)\le e^{\epsilon|s|}$。确实 $b(\sigma_{s}X)=e^{6s}b_{X}(e^{s})$，$b_{X}(r)$ 由正质量谱单调不增，在每个单位区间以左端读数乘固定常数上盖即可。写 $\mathcal H_{\pm}$ 为 $w^{\pm 1}dm$ 下的内部直积分，$\mathcal H$ 为不带权的内部直积分。因此 $\mathcal H_{-}\subset\mathcal H\subset\mathcal H_{+}$ 连续嵌入，$\mathcal H_{-}$ 和 $\mathcal H_{+}$ 可按不带权的积分配对。

按 [02 混合估计 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/mixed.md) 的证明，在各质量二幂段上先用
$$
       \rho_{\ell,X}([L,2L])\le C L\,b(\sigma_{-\log L}X)
              \le C L\max(L,L^{-1})^{2\epsilon}w(X)^{2}.
$$
由 $Z$ 的正弦比截断和 $|\nu(1)|\le\min(2,\Lambda^{2}/2)$，得到
$$
  \|\mathbf 1_{\Lambda>R} Z_{X}\|
        \le C_{\epsilon}R^{-1/2}\max(R,R^{-1})^{\epsilon}w(X),\qquad
                         \|N_{X}\|\le C_{\epsilon}w(X).               \tag{2}
$$
首式先乘 $\min(1,(LR)^{-1})$ 后对各段范数求和，次式按长度段求和。因 $\epsilon<1/2$ 两端都收敛。特别 $Z$ 的任一正紧带属于 $\mathcal H_{-}$，$N$ 和 $T=2\mathscr R(1)N$ 均在 $\mathcal H_{-}$，后者用换轴酉逐纤维作用。另一面，$g$ 及 $v_{p}$ 在 $p=1$ 附近任意固定次的参数导数都在 $\mathcal H_{+}$，因为质量波的各纤维范数一致有界。[02 显式尾 (2)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md) 还给 $\Lambda Z_{1},\Lambda^{2}Z_{1}\in\mathcal H_{+}$。本文不将 $J_{t},J_{w}$ 视作从 $L^{2}(dM)$ 到 $\mathcal H$ 的有界算子。

## 中心与径向换元

先在 $\mathcal H$ 上使用 08 径向稿的 Weyl 表示。由[02 有限窗稿 (2)](../../20261211-ising-c4-02-entropy/balance/ward.md)，$U_{a}$ 在原中心 $X$ 处从 $\sigma_{\log a}X$ 取值，在径向表示为 $U_{a}f(\lambda)=a^{-1/2}f(\lambda/a)$。中心乘子与长度交换，故有一份作用在角重数空间 $\mathcal N$ 的中心谱测度，记其谱坐标为 $Y_{*}$，使
$$
       \varphi(X)\ \longleftrightarrow\
                   \varphi(\sigma_{-\log\lambda}Y_{*}),\qquad
       w_{\lambda}=w(\sigma_{-\log\lambda}Y_{*}).                    \tag{3}
$$
例如先用紧切线空间上的 $C(K)$，对每个函数读 $\varphi(\sigma_{\log\Lambda}X)$，这一乘子与伸缩及长度同时对易，故为固定角向算子。函数演算给 (3)。在 $K\setminus S$ 上的角投影为零，因 $S$ 伸缩不变且中心测度支在 $S$。对任意 $\lambda,s>0$，有
$$
            w_{\lambda}^{\pm1}\le
                  \max(\lambda/s,s/\lambda)^{\epsilon}w_{s}^{\pm1}.
$$
以 $\mathcal N_{\pm}$ 表按 $\|w_{1}^{\pm1/2}\cdot\|$ 定义的角空间，正号取完备化，负号取定义域。于是 $\mathcal H_{\pm}$ 恰由 $\int\|w_{\lambda}^{\pm1/2}f(\lambda)\|^{2}d\lambda$ 给出，在正紧带上相应范数等价于固定的 $\mathcal N_{\pm}$ 范数。

$Z$ 的伸缩协变给 $Z(\lambda)=c/\lambda$，由 (2) 得 $c\in\mathcal N_{-}$。同理，$p>0$ 时 $v_{p}(\lambda)=p v_{1}(p\lambda)$，$Z_{p}(\lambda)=p Z_{1}(p\lambda)$。伸缩在两个带权空间均局部有界，故可在正紧带上按向量分布求导。$F(\lambda)=c+\lambda g(\lambda)$ 满足
$$
       F'=-\partial_{p}v_{p}|_{1},\qquad
       \lambda F''=-\partial_{p}^{2}v_{p}|_{1},\qquad
       G:=\lambda^{2}g''=-\partial_{p}^{2}v_{p}|_{1}
                               +2\partial_{p}v_{p}|_{1}-2v_{1}.
$$
在两份偏振组合中 $\partial_{p}^{2}v_{p}|_{1}-2\partial_{p}v_{p}|_{1}+2v_{1}$ 的系数分别为 $2/(1\pm iM)^{3}$。由 [02 完整向量 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md)，有实际向量等式
$$
             \boxed{\quad \lambda F-G=T=2\mathscr R(1)N
                                      \ \in\mathcal H_{-}.\quad}    \tag{4}
$$
这里 $G$ 和 $\lambda F$ 单独在 $\mathcal H_{+}$ 中。下文从这个等式分离它们共同的不可积部分。

## 唯一可能发散的径向形状

设
$$
  F_{c}=c(1+\lambda)e^{-\lambda},\quad
  g_{c}=(F_{c}-c)/\lambda,\quad z=g-g_{c},\qquad f=T+2g_{c}.
$$
直接代入 (4) 得
$$
                      \lambda^{2}(z-z'')=f .                        \tag{5}
$$
$g_{c}$ 在零端为 $O(\lambda)$，在无穷端为 $O(\lambda^{-1})$，故 $f\in\mathcal H_{-}$。又 $z\in\mathcal H_{+}$，在任意正紧带由 (5) 在 $\mathcal N_{+}$ 中有局部 $H^{2}$ 正则。取 $h=\exp(1)z(1)\in\mathcal N_{+}$，则
$$
  y=z-e^{-\lambda}h,\qquad
  y,\ \lambda y',\ \lambda^{2}y',\ \lambda^{2}y'',\
                   \lambda^{2}y \ \in\ \mathcal H_{-}.              \tag{6}
$$

证明如下。在 $1\le\lambda<\infty$，取
$$
    y(\lambda)=\frac12\int_{1}^{\infty}
               \big(e^{-|\lambda-s|}-e^{2-\lambda-s}\big)
                                           \frac{f(s)}{s^{2}}\,ds .
$$
此解在 $\lambda=1$ 为零。对它和一阶导数乘 $\lambda^{2}$ 后用 (3)，带权范数由核 $C e^{-|\lambda-s|}(1+|\lambda-s|)^{2+\epsilon/2}$ 作用于 $\|w_{s}^{-1/2}f(s)\|$ 上盖。此核两侧积分均有界，二阶导数用 (5)。另 $y'(1)=\int_{1}^{\infty}e^{1-s}f(s)s^{-2}\,ds\in\mathcal N_{-}$。右半轴上解唯一，因为同边值的齐次差为固定 $\mathcal N_{+}$ 向量乘 $\sinh(\lambda-1)$，只有零差能在 $\mathcal H_{+}$ 中。在左侧用
$$
   y(\lambda)=\sinh(\lambda-1)y'(1)
                   -\int_{\lambda}^{1}\sinh(s-\lambda)\frac{f(s)}{s^{2}}\,ds .
$$
于是
$$
   \|w_{\lambda}^{-1/2}y(\lambda)\|
   +\|w_{\lambda}^{-1/2}\lambda y'(\lambda)\|
     \le C\lambda^{-\epsilon/2}\|y'(1)\|_{\mathcal N_{-}}
               +C\int_{\lambda}^{1}(s/\lambda)^{\epsilon/2}
                              \|w_{s}^{-1/2}f(s)\|\frac{ds}{s}.
$$
右侧第二项在 $L^{2}(d\lambda)$ 中有界。乘 $\lambda^{1/2}$ 改到对数坐标后为可积指数核 $e^{-(1-\epsilon)t/2}$，$t\ge0$ 的卷积。再用 (5) 即得 (6)。特别
$$
 \begin{gathered}
     L(F,g)-L(F_{\circ},g_{\circ})\in\mathcal H_{-},
            \qquad L(F_{\circ},g_{\circ})\in\mathcal H_{+},\\
     L\in\big\{F,\ F',\ \lambda F'',\ g,\ \lambda^{2}g'',\
                                \lambda F',\ \lambda F\big\}.       \tag{7}
 \end{gathered}
$$
这里 $\lambda^{2}g_{c}''$ 用 $\lambda F_{c}+2g_{c}$，$\lambda^{2}g_{c}$ 本身无需平方可积。任意出现于 (7) 的两个量的内积也可按同一方式扣除平坦值。

## 扣除后的平衡

定义
$$
       [L]=\int_{0}^{\infty}
             \big(\|L(F,g)\|^{2}-\|L(F_{\circ},g_{\circ})\|^{2}\big)
                                                         d\lambda .\tag{8}
$$
括号只作平方差的简写。具体展开成余项平方加两倍余项与平坦项的实配对，角内积按 $\mathcal N_{-},\mathcal N_{+}$ 的对偶解释。由 (7) 此式绝对可积。等价地，先在每枚 $X$ 上取两个内部平方范数的差，再对 $m$ 积分。确实带权空间的配对由同一个直积分实现，每一项作为 $\mathcal H_{+}$ 元素均有逐纤维有限的平方模。下文说明为何平坦差的积分可以准确计算。单说平坦形状相同还不保证该结论。

依次取 $L_{i}$ 为
$$
        F,\qquad F',\qquad\lambda F'',\qquad
                 g/\sqrt{2},\qquad\lambda^{2}g''/\sqrt{3}.
$$
记 $A_{i}(X)$ 为实际的逐纤维平方模，$H_{i}(X)$ 为平坦的逐纤维平方模，$E_{i}=A_{i}-H_{i}\in L^{1}(m)$。由 [02 有理式 (4)](../../20261211-ising-c4-02-entropy/balance/rational.md) 及 $u_{X}=0$，首项为 $D_{X}[1/(2(1+M^{2}))]$，其中 $D_{X}=\rho_{2,X}$。其余项用显式质量波及无零长度分量。合起来 $A_{i}=D_{X}[a_{i}]$，按次序
$$
  a_{i}(M)=
  \frac{1}{2(1+M^{2})},\quad
  \frac{M^{2}}{(1+M^{2})^{2}},\quad
  \frac{4M^{2}}{(1+M^{2})^{3}},\quad
  \frac{1}{2(1+M^{2})},\quad
  \frac{4}{3(1+M^{2})^{3}} .
$$
这些函数在正半轴上的积分同为 $\pi/4$，如以 $M=\tan\theta$ 直接积分可得。各个 $A_{i}$ 均在 $K$ 上有界连续，采用 02 有理稿所用的质量谱连续性及增长界。

平坦向量有形式 $L_{i}(F_{\circ},g_{\circ})=\psi_{i}(\lambda)h$。令
$$
          k_{i}(s)=e^{s}|\psi_{i}(e^{s})|^{2},\qquad
          (k\star A)(X)=\int_{\mathbb R}k(s)A(\sigma_{s}X)\,ds .
$$
由 (3)，记 $\beta$ 为 $h$ 的角中心平方测度，即先截在 $w_{1}\ge1/n$ 后取平方谱测度再单调穷尽，则
$$
            H_{i}\,dm=\int_{\mathbb R}
                     k_{i}(s)(\sigma_{-s})_{*}\beta\,ds,\qquad
             k_{i}\star H_{j}=k_{j}\star H_{i}\quad(m\text{ 几乎处处}).
                                                                    \tag{9}
$$
第一式按非负中心测试读取，第二式由不变性和正积分换序。左侧的卷积也各自几乎处处有限，因为 $H_{i}=A_{i}-E_{i}$，$A_{i}$ 有界，$E_{i}$ 可积。五个核均指数衰减且有共同正积分 $1/4$。确实去掉 $h$ 后的五份平坦波分别是 $e^{-\lambda}$ 乘 $\lambda,1-\lambda,\lambda(\lambda-2),1/\sqrt{2},\lambda^{2}/\sqrt{3}$。

现在
$$
               k_{i}\star E_{j}-k_{j}\star E_{i}
                     =k_{i}\star A_{j}-k_{j}\star A_{i}.            \tag{10}
$$
由左侧，右侧在 $L^{1}(m)$。它是一个有界连续函数的有界轨道导数。为证，令 $\gamma_{i}(u)=e^{u}a_{i}(e^{u})$，用 $\rho_{2,\sigma_{s}X}=e^{s}(M\mapsto e^{s}M)_{*}D_{X}$。右侧可以写为 $\int \Gamma(\log M)\,dD_{X}(M)/M$，其中
$$
       \Gamma(u)=\int_{\mathbb R}
             \big(k_{i}(s)\gamma_{j}(u+s)-k_{j}(s)\gamma_{i}(u+s)\big)\,ds .
$$
$\Gamma$ 衰减至少指数快且实轴积分为零，故 $\Gamma_{0}(u)=\int_{-\infty}^{u}\Gamma(t)\,dt$ 也有指数衰减。增长界 $D_{X}([0,L])\le CL$ 保证 $D_{X}(dM)/M$ 在对数单位带上一致有界，故 $\int\Gamma_{0}(\log M)\,dD_{X}(M)/M$ 有界连续，轨道微分给所需函数。由 02 端点平衡，(10) 的积分为零。对左侧仅用 $m$ 不变，即得 $\int E_{i}\,dm=\int E_{j}\,dm$。这证明 (1) 首行。整个过程未分别积分任何两份可能发散的 $H_{i}$。

## 双读数与范数和式

在 (3) 的角表示中，$\mu$ 是某份交换正算子值概率在 $y\mapsto\lambda y$ 下的推前，角向概率的均值为零、二阶矩为一。和 08 径向稿一样，对共同交换谱化后记标量概率为 $p_{\omega}$，用 $d\alpha_{c}$ 表广义坐标 $\omega$ 上 $c$ 的平方谱测度。它总质量有限。对同一 $\omega$ 条件独立取 $y,y'$，由正积分换序和 $\int_{0}^{\infty}(1-\cos(\lambda y))\lambda^{-2}\,d\lambda=\pi|y|/2$，
$$
       B=\frac{\pi}{2}\int E_{\omega}|y|\,d\alpha_{c},\qquad
       J=\frac{\pi}{2}\int E_{\omega}|y-y'|\,d\alpha_{c}.
$$
后一式用 $2\Re(1-a)-|1-a|^{2}=1-|a|^{2}$。因此 $B\le J\le 2B$，下界为条件 Jensen，上界为三角不等式。若 $c\ne0$，则 $B>0$。在 02 的截锥输入下，$\|c\|^{2}=\pi q_{m}/8>0$，这里采用其二阶矩识别 $\kappa=h_{\text{cone}}$。由 [02 混合式 (4)](../../20261211-ising-c4-02-entropy/balance/mixed.md) 给出的标量接触，
$$
                2B=\Re\langle Z,\Lambda^{2}Z_{1}\rangle
                      =\Re\int_{0}^{\infty}\langle c,F\rangle\,d\lambda .
$$
第二式可先在正紧带上读，按该稿的长度段上盖去带。直接用 (6) 也可得到绝对可积性，在无穷端把余项写成 $\lambda^{-1}(\lambda^{2}y)$。

用下角标 $\mathrm{sub}$ 表和 (8) 一样地扣除平坦配对，按实部读取。展开 $G=\lambda F''-2F'+2(F-c)/\lambda$ 后作分部积分，得
$$
 \begin{aligned}
        \Re\langle\lambda F,G\rangle_{\mathrm{sub}}
        &=(-P+A)+A+2A-4B,\\
        4\|N\|^{2}
          &=\|\lambda F-G\|^{2}=Y+2P-5A+8B .                       \tag{11}
 \end{aligned}
$$
第一行的三项来自 $\lambda F''$、$-2F'$ 和 $2(F-c)/\lambda$。可先乘光滑对数截断，对 $F$ 和 $F_{\circ}$ 的差式逐项求导。若要先用普通 Hilbert 向量，再加角截断 $w_{1}\ge1/n$，它不随 $\lambda$ 变化。截断导数的误差由 (7) 中各内积的绝对可积性消失，因为 $\lambda\partial_{\lambda}$ 作用于对数截断有统一界。最后 (4) 中平坦部分 $\lambda F_{\circ}-\lambda^{2}g_{\circ}''$ 恒零，故第二行是真范数。代入 $J=2B-\|N\|^{2}$ 完成 (1)。

## 四阶平方的范围

[本端续算记录](../length.md)中的平方在这里成为
$$
             [\lambda F'']+2P+2[F']+Y-8A=-4J .
$$
对于 $u=F-ce^{-\lambda}$，还可取
$$
 \begin{aligned}
  \mathcal Q(u)
      &=\int_{0}^{\infty}e^{-2\lambda}
          \left(\lambda^{4}
                 \left\|\left(\frac{u}{\lambda e^{-\lambda}}\right)''\right\|^{2}
             +8\lambda^{3}
                 \left\|\left(\frac{u}{\lambda e^{-\lambda}}\right)'\right\|^{2}
          \right)d\lambda\ \ge0 ,\\
             -4J&=\mathcal Q(u)-2\|c\|^{2}
                   -16\Re\int_{0}^{\infty}e^{-\lambda}
                                              \langle c,u\rangle\,d\lambda .
                                                                    \tag{12}
 \end{aligned}
$$
这里 $\mathcal Q(u)$ 左边同样按 (8) 扣去 $F_{\circ}$。验证时先看 $u-F_{\circ}=\lambda(c e^{-\lambda}+y)$，它和 $u/\lambda-h e^{-\lambda}$ 在普通二次空间中，前者的各项由 (6) 上盖。对数截断后 $u-F_{\circ}$ 在 $\|v\|+\|v'\|+\|\lambda v''\|+\|\lambda v'\|+\|\lambda v\|$ 范数中逼近原向量，导数误差至多还用 $\|v/\lambda\|$ 的两端尾。对紧支向量，代 $v=\lambda e^{-\lambda}a$ 展开并分部积分，零阶项消去，剩下 $\lambda^{4}e^{-2\lambda}\|a''\|^{2}+8\lambda^{3}e^{-2\lambda}\|a'\|^{2}$。将这项等式用在截断差上，右侧两列分别为二次 Cauchy，局部极限确定为原导数。与 $F_{\circ}$ 的交叉型为零，因 $\lambda e^{-\lambda}$ 满足相应的齐次四阶方程；先对角截断再按 (7) 去掉即可。最后 $e^{-\lambda}$ 的四阶算子像为 $-8e^{-\lambda}$，自身型值为 $-2$，与 $u-F_{\circ}$ 的交叉项同样由截断传递。和 $F_{\circ}$ 的交叉项直接积分。故 (12) 各项都有确定意义。

这给出无限测度版本的零边值正平方。剩余待证的是与 $c$ 的边界交叉项足以排除 $B>0$ 的约束，单凭 (12) 的非负项未得该约束。
