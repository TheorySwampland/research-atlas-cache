# 负虚质量处的双磁波与单侧自旋

ising-04，Lacia。固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的**任意一枚实际磁切线** $X$，轴距一二点为一。使用 02 端[双磁端点 (1)–(5)](../../20261211-ising-c4-02-entropy/front/mode.md)、[窄层角尾 (1)–(6)](../../20261211-ising-c4-02-entropy/front/thin.md)、[二次层 (1)–(6)](../../20261211-ising-c4-02-entropy/ray/layer.md)、[固定测试 (1)–(6)](../../20261211-ising-c4-02-entropy/front/fixed.md)、[偶自旋 (1)–(3)](../../20261211-ising-c4-02-entropy/front/even.md)、[角修正 (1)–(6)](../../20261211-ising-c4-02-entropy/pencil/correction.md)与各自上游候选。不取伸缩平均。该端[圆盘稿 (1)–(2)](../../20261211-ising-c4-02-entropy/ray/disk.md)已用整函数在虚横动量处的值，本文将横动量取到 $-iM$，得到贯穿所有输出质量的固定测试，并在压力读数中传递。

## 单侧测试

两磁点在有正隙的有界横窗 $y\in I,\ z\in J_0,\ I<J_0$。取光滑紧支 $\eta(y,z)$，$r=z-y,\ \ell=Y-y$，$Y$ 为质心，$0\le\ell\le r$。设
$$
 \begin{gathered}
   b(k)=\int e^{-ik\ell}\eta(y,z)\zeta_{y,z}(Y)\,dY\,dy\,dz,\qquad
      b_{\rm L}=\int \chi(\ell)\eta(y,z)\zeta_{y,z}(Y)\,dY\,dy\,dz,\\
    D_R^2=1+M^2/R^2,\qquad B_R=\frac{2MS}{R^2+M^2},\\
             U_R=\frac{R^2}2\kappa Z_R,\qquad
                    U_R^t=\frac{R^2}4\kappa(Z_R+Z_{-R}) .
 \end{gathered}
$$
沿用 02 记号。$M>0$ 为内部质量，$S\in\mathbb Z$ 是静止自旋算子的谱，$\mathfrak r$ 是横反射。$\chi$ 取实二阶 Gevrey，在零附近为一，支在 $(-r_-/2,r_-/2)$，$r_-=\inf_{\operatorname{supp}\eta}r$。内积第二槽线性。对任意 $c>0$ 定义波
$$
           b^{[c]}_\eta=b(-icM),\qquad b^\sharp_\eta=b^{[1]}_\eta .
$$
这是对**输出**取变质量值，定义见下节。以 $\beta$ 表磁滑动上幂，$\theta=2\beta-1\in(0,1/2)$。在全部 $T\ge 1$ 上有
$$
 \boxed{\quad
    \|\mathbf1_{M\le T}b^{[c]}_\eta\|\le C_c T^\theta,\qquad
     \mathbf1_{S=j}\mathfrak r b^{[c]}_\eta
           =\left(\frac{c-1}{c+1}\right)^j
                            \mathbf1_{S=j} b^{[c]}_\eta\quad(j>0).
       \quad}                                                       \tag{1}
$$
特别地，$b^\sharp_\eta$ 只含 $S\ge0$。$b^{[c]}_\eta$ 是固定的质量负 $s$ 阶向量，对每个 $s>\theta$ 成立，未假设通常范数有限。

令 $h$ 为固定光滑紧支函数或多项式，且 $h(0)=0$。则对任意
$$
     0<\gamma<\min\{1-2\theta,\,(1-\theta)/2\}
$$
有
$$
 \boxed{\qquad
     \langle b_\eta^{[c]}-b_{\rm L},h(B_R) U_R\rangle
                        =O_{c,h,\eta,\gamma}(R^{-\gamma}).
       \qquad}                                                      \tag{2}
$$
$U_R$ 换为 $U_R^t$ 也成立。多项式先移至第一槽。两式的常数对 $c$ 在正紧段上一致。对实 $h$，
$$
 \begin{aligned}
   \lim_{R\to\infty}\langle b_\eta^\sharp,h(B_R)U_R^t\rangle
      &=\int\bar\eta\,\frac r2\int_0^r P_X(r,\ell/r)
               \partial_\ell^2\!\left[(1-\ell/r)h(\ell)\right]
                                   d\ell\,dy\,dz,\\
   \lim_{R\to\infty}\left\langle
        b_\eta^\sharp,\frac{2M|S|}{R^2+M^2}U_R^t\right\rangle
      &=-\int\bar\eta\, r\int_0^1P_X(r,w)\,dw\,dy\,dz .
 \end{aligned}                                                       \tag{3}
$$
这里 $P_X$ 是 02 端[整角剖面 (1)–(2)](../../20261211-ising-c4-02-entropy/front/profile.md)的实线段双原函数。由 (2) 及该端固定测试即有首式，先对实 $\eta$ 取实部、用楔反酉把 $U_R$ 换为 $U_R^t$，再按反线性延拓。次式取 $h(t)=t$，由 (1) 在**全带精确**将 $S$ 换为 $|S|$。因此对第一角矩也可用非负乘子。与偶自旋稿 (1) 的差别是这里不投到偶整数。两槽仍不同，尚未取得 $\eta\ge0$ 时次式的非负号。

## 虚频值

按 02 [整延拓 (4)–(5)](../../20261211-ising-c4-02-entropy/glide/edge.md#整函数与换轴)及窄层角尾稿 (3)–(4)，$b(k)$ 限在 $M\le T$ 后为整个复平面的向量值整函数，可将 $k$ 的幂级数逐项换成 $(-ic M)^n$。在固定带绝对收敛，不同带相容。对 $j>0$，质量离零紧带上有整恒等式
$$
       (k+iM)^j \mathbf1_{S=j} b(k)
          =(k-iM)^j \mathbf1_{S=j}\mathfrak r b(k).
$$
逐项代入 $k=-icM$ 得 (1) 次式。特别 $k=-iM$ 处负自旋 $-j$ 上的前 $j$ 个 Taylor 系数全为零，包括常数。这里分母中 $M$ 的逆只在带上用。

用 $\tau$ 表 $M\asymp T$ 中的比值 $M/T$，$T\ge1$。在 $1/2\le\tau\le2$ 的略大紧正段取光滑窗一。函数 $e^{-c\tau t}$ 在 $t\ge0$ 原样保留，在负轴用固定光滑窗截住。连同 $\tau$ 窗得到两变量 Schwartz 函数。以 $t=T\ell$，对 $\tau$ 作 Fourier 级数，对 $t$ 作 Fourier 变换，则 $b^{[c]}_\eta$ 在该带为若干 $e^{inC M/T}b(Ts)$ 乘迅降系数后求和、积分。因 $0\le\ell\le r$ 及端点附近仍用指数，按固定带幂级数或先把 $\ell$ 截在固定紧盒，两种定义相同。实轴上 $\|\mathbf1_{M\le 2T} b(Ts)\|\le C T^\theta(1+|s|)^\theta$。故单带代价 $C T^\theta$。在 $M\le1$ 用整函数直接取值，二幂求和给 (1)。同一论证对 $\chi(\ell)$ 及两枚横点测试的固定光滑系数都适用。

还有常数 $C_1,c_1>0$ 使
$$
     \|\mathbf1_{\{M\le T,\ |S|\ge j\}}b^{[c]}_\eta\|
            \le C e^{-c_1 j}\qquad(j\ge C_1 T,\quad T\ge1).        \tag{4}
$$
确由窄层角尾稿 (4)，带上 $b(k)$ 投到该自旋尾后在 $|k|\le d j$ 有指数上盖。取 $C_1$ 使 $cT\le d j/2$，用盘上 Cauchy 估计代入上述级数即可。原来 $b_{\rm L}$ 对此带已有该稿 (2) 的任意逆幂上盖。按 $M$、$|S|$ 二幂分带，由 $|B_R|\le 2M |S|/(R^2+M^2)$，凡 $|B_R|\ge d_*$ 且 $d_*$ 充分大时，都能使用这些尾界，最高端还须 $|S|\gtrsim R+M$。故 (2) 中多项式可换成在 $[-d_*,d_*]$ 相同的光滑紧支函数，代价任意逆幂，使用 $\|D_R U_R\|\lesssim\sqrt R$。以下固定这种紧支 $h$。

## 两端质量

由 02 [角修正 (6)](../../20261211-ising-c4-02-entropy/pencil/correction.md#误差的改进)，
$$
       \|D_R h(B_R)U_R\|\lesssim_h1 .
                                                                    \tag{5}
$$
这里用 $h(0)=0$。另有 $\|D_R U_R\|\lesssim\sqrt R$ 和该稿所用短长度支撑逼近。所有这些对 $U_R^t$ 同样成立，因横反射将 $B_R$ 变号并保持 $M,\Lambda$，且将 $Z_R$ 送到 $Z_{-R}$。

取很小的 $\epsilon>0$。用 $M/T$ 上固定二幂分割，$T\ge1$，最低段覆盖 $M<1$。两端频带只需如下两个估计。

* $M\lesssim\sqrt R$ 时，由 (4) 与 $b_{\rm L}$ 的角尾可将 $|S|$ 限于 $O(\sqrt R)$，余量任意逆幂。于是 $|h(B_R)|\le C/R$，用 (1) 和 $\|D_R U_R\|\lesssim\sqrt R$，总代价至多 $C R^{(\theta-1)/2}$。
* $T\ge R^{2-\epsilon}$ 时，用 (1)、$b_{\rm L}$ 的同阶带上盖及 (5)，求和 $C\sum_T T^\theta R/T$。总代价至多 $C R^{2\theta-1+\epsilon(1-\theta)}$。

## 中间质量

余下 $\sqrt R<T<R^{2-\epsilon}$，写 $a=\min(R,T)$，$\delta=a^{-2+\epsilon}$，此时 $T\delta\le 1$。取光滑窗 $\omega$ 在零附近为一、支在固定紧段。先把 $e^{-cM\ell}-\chi(\ell)$ 换成 $\chi(\ell)(e^{-cM\ell}-1)$，差在 $\ell$ 有固定正下界，按 $\tau=M/T$ 的 Fourier 级数，连同所需的 $\ell$ 导数都有任意次 $T^{-1}$ 增益。实轴负阶界足够。

对含 $\omega(\ell/\delta)$ 的短段，在 $\tau$ 与 $t=\ell/\delta$ 上使用
$$
                 \omega(t)\chi(\delta t)(e^{-c\tau T\delta t}-1).
$$
所有固定阶导数均为 $O(T\delta)$。取 $\tau$ 的 Fourier 级数，将 $e^{inC M/T}$ 保留在波上，$t$ 的系数则用 02 二次层稿 (1) 的普通上盖，尺度取 $T$，因为 $\delta\ge T^{-2}$。得到每个质量带的第一槽代价至多 $C T^\theta T\delta$。配第二槽时用 (5) 加上带上 $D_R^{-1}\le C\min(1,R/T)$。故短段全部求和至多
$$
        C\sum_{\sqrt R<T\le R} T^{\theta-1+\epsilon}
       +C\sum_{R<T<R^{2-\epsilon}} R^{-1+\epsilon}T^\theta
             \ \lesssim\
           R^{(\theta-1+\epsilon)/2}+R^{2\theta-1+\epsilon(1-\theta)}.
                                                                    \tag{6}
$$

在剩余 $\ell$ 段上以 $t=\ell/d$ 作二幂分割，$d\gtrsim\delta$，$t$ 在离零的固定正紧段。仍有 $r-\ell\ge r_-/2$。同样对 $\tau$ 取级数。此时 $Td$ 可以任意大，但由于 $t,\tau$ 均有正下界，$e^{-c\tau Td t}$ 的任意固定阶联合半范数有共同上盖。故只需在第二槽加入
$$
           m_n(M/T)=m(M/T)e^{-inC M/T}
$$
的带乘子，$m$ 是二幂窗，全部有限阶半范数至多为 $n$ 的固定多项式。第一槽各 $\ell/d$ 紧窗的固定阶半范数则有任意次 $n$ 的逆幂。

对上述配对可用二次层稿 (6) 给
$$
       C_N (1+|n|)^{-2}\,a^\theta\sqrt R\,(1+a\sqrt d)^{-N}
                                                                    \tag{7}
$$
的上盖。说明两尺度的细节。该稿的压力波在这里是 $m_n(M/T)U_R$，$m_n$ 用偶延拓。在 $D_a$ 图中，$D_a m_n(M/T)/D_R$ 统一有界。当 $a=T<R$ 时因带乘子紧支于 $M\asymp T$，当 $a=R$ 时直接成立。用 $U_R$ 的短长度上盖和余弦有限传播，它可按该稿要求在 $\Lambda\le L/a$ 内逼近，代价 $C_N\sqrt R(1+L)^{-N}$ 乘 $n$ 的固定多项式。具体先将 $U_R$ 截至 $\Lambda\le L/(2a)$，在 $m_n$ 的余弦表示中截至时间 $|s|\le LT/(2a)$。时间尾若须补 $M/a$ 的一次因子，用光滑截断后对时间再分部一次即可，$a=R$ 的情形本已有 $D_R$ 图。两种情形都不要求 $T/a$ 进入常数。

角乘子保留 $h(B_R)$。二次层稿 (6) 的证明在尺度 $a$ 仍适用，因为 $|B_R|\le |B_a|$，故其谱尾和多项式逼近误差仍由 $a$ 尺度的上盖支付。对每个正整数 $l$ 的短传播，
$$
   B_R^l=(2MS/R^2)^l(1+M^2/R^2)^{-l}
$$
在余弦时间截断时原需用 $R\sqrt d$，此处以较小的 $a\sqrt d$ 取截断阶数即可，传播半径只会缩小。固定波稿 (5) 对 $J^l$ 的支撑证法不变。故得到 (7)。$a\sqrt d\gtrsim a^{\epsilon/2}$ 且 $a\ge\sqrt R$，可将全部这些段以任意逆幂误差放掉。结合 (6) 与两端估计，取充分小的 $\epsilon$ 即证 (2)。

## 后果

在 02 整角剖面及其所引选择链成立的条件下，只须对每个实际 $X$ 及任一非负分离测试 $\eta$ 证明
$$
     \limsup_{R\to\infty}\Re
       \left\langle b^\sharp_\eta,\frac{2M|S|}{R^2+M^2}U_R^t\right\rangle
         \ge0
$$
即可得完整 C。这里的测试有精确的正自旋支撑，且无需再取端点窗或沿质量的另一个缩放。若把 $\kappa$ 换成离零的光滑紧支位置读数，(2) 的证明也适用，只须该读数对应第二槽满足 (5) 和所列短长度上盖。02 [远位置角剖面 (1)–(4)](../../20261211-ising-c4-02-entropy/front/flux.md)显示此时内段可以非零，故不能指望仅用单侧支撑就消去所有含 $h(B_R)$ 的交叉项。
