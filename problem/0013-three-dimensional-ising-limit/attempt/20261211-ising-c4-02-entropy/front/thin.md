# 二次尺度端点层的角尾

Lacia，`ising-02`。三维最近邻、单位耦合、精确临界、零外场、无限体积自由态。固定任一单位距二点为一的实际切线 $X$。用[两磁点的内段读数 (3)–(4)](mode.md)、[整函数与换轴 (4)–(5)](../glide/edge.md#整函数与换轴)（blob `941cf1ef5fd8`）、06 [位置与长度 (1)、(3)–(4)](../../20261211-c4-06-exterior-response/recovery/position.md)（`70dcb17a5243`）及相应上游的候选前提。下文的 $s$ 是负阶图指数，$\theta=2\beta-1<s<1/2$，$\beta$ 为严格磁上幂。

## 两个估计

取分离横窗 $I<J$ 和 $\eta\in C_c^\infty(I\times J)$。仍令 $r=z-y$，$\ell=Y-y$，$r_+=\sup_{\operatorname{supp}\eta}r$，以
$$
      b_H(v)=\int e^{-iv\ell}H(\ell)
                       \zeta_{y,z}(Y)\eta(y,z)\,dY\,dy\,dz
$$
记内部波，$b=b_1$。$D_R=(1+M^2/R^2)^{1/2}$，$B_R=2MS/(R^2+M^2)$，$S$ 为静止自旋。取 $H$ 是二阶 Gevrey 紧窗，即 $\|H^{(j)}\|_\infty\le C^{j+1}(j!)^2$，可在零附近为一。固定 $0<\epsilon<1$，令
$$
                 R^{-2+\epsilon}\le\delta\le1,\qquad
                 H_\delta(\ell)=H(\ell/\delta).
$$
第一式只需光滑紧支，且可用到 $\delta=R^{-2}$。对 $R\ge2$ 和 $|v|\le C_0 R$ 有
$$
 \boxed{\quad
 \|D_R^{-1} b_{H_\delta}(v)\|\le C R^s,\qquad
 \|D_R^{-1}(b_{H_\delta}(v)-b_{H_\delta}(0))\|
                             \le C R^s\min(1,|v|\delta).
 \quad}                                                              \tag{1}
$$
另有常数 $C_1,c>0$ 使对任意 $T\ge R,\ j\ge C_1 T$，
$$
 \boxed{\quad
   \big\|\mathbf1_{\{M\le T,\ |S|\ge j\}} b_{H_\delta}(v)\big\|
                           \le C\exp(-c j^{\epsilon/16}).
 \quad}                                                              \tag{2}
$$
取 $H=1$ 的原波也有 (2)，此时可取指数一次。临界情况 $j\asymp T$ 在常数 $C_1$ 以下未受 (2) 限制。若仅用实轴卷积，横频可能增到 $\delta^{-1}$，当 $\delta\ll1/R$ 时不能据此得到 (2)。

## 窄层在负阶图中的代价

记 $K_*^2=M^2+k^2$，外部 $k$ 为 $Y$ 的对偶。取 $P=G_g$，$g$ 在 $I$ 邻域为零、$J$ 邻域为一，$0\le g\le1$，光滑紧支。此处 $G_g=\int g(Y+x)\mu(dx)$。按剖面式，在 $\zeta$ 上有 $P=\ell/r$。对固定的光滑紧窗 $Q$，乘 $Q(P/\delta)$ 在 $\operatorname{Dom}(1+K_*^2/R^2)^{1/2}$ 一致有界。确实其梯度平方由双对易子给出
$$
        \delta^{-2}|Q'(P/\delta)|^2G_{|g'|^2}
              \le C_Q/\delta
$$
因为 $|g'|^2\le Cg$ 及 $P\lesssim\delta$ 于导数支撑。用 06 位置稿 (4) 的乘子估计，普通范数只需上确界，质量图的附加项至多 $C_Q/(R\sqrt\delta)$。常数只用零阶、一次导数及支撑界。对 $r$ 介入的 $Q(t)=H(rt)$，可先在 $r$ 的正紧段稍外截断，取 $r$ 的 Fourier 级数。系数在 $t$ 上有共同紧支，连同一次导数有可和的上盖，$r$ 的纯相位吸入 $\eta$。

将 $e^{ivy}$ 吸入 $\eta$，对输出 $k=v$ 取值，即得 $b_{H_\delta}(v)$。具体把任意内部 $u\in\operatorname{Dom}M$ 乘以 $e^{ivY}$ 及覆盖两端和中间段的固定 $Y$ 窗，放在上述乘子的伴随槽，所得 $1+K_*^2/R^2$ 的半阶图范数至多 $C\|D_Ru\|$。其 $s$ 阶非缩放范数至多 $C R^s\|D_Ru\|$。负阶磁波界只用调制后的 $\eta$ 的二次范数。这证明 (1) 首式。当 $|v|\delta\le1$，次式直接在 $k=0$ 用
$$
            Q(t)=H(rt)\left(e^{-iv\delta rt}-1\right),
$$
所需固定阶 $r$ 导数和一次 $t$ 导数连同原函数均为 $O(|v|\delta)$。较大乘积时用首式。这一步不把 $P$ 的任意谱投影作用在负阶波上。

## 低频圆盘中的指数衰减

写 $E=\mathbf1_{\{M\le T,\ |S|\ge j\}}$，$j$ 取正整数。由整函数上盖，在全复平面
$$
        \|E b(z)\|\le C(T+|z|)^a e^{r_+(\Im z)_+}                  \tag{3}
$$
其中 $a$ 是固定整数。先限于 $S\ge j$，并取有限自旋和质量离零截断。换轴给 $(z-iM)^{-j}E b(z)$ 的整延拓。严格说在下半平面用这个表达式，在上半平面用
$$
       (z+iM)^{-j}
            \left(\frac{z-iM}{z+iM}\right)^{S-j} E\mathfrak r b(z).
$$
在实轴两者相等。负自旋同理，将 $iM$ 换成 $-iM$。取充分小 $d>0$ 和充分大 $C_1$ 使 $j\ge C_1T$ 时 $T\le d j/8$。在半径 $4dj$ 上对整商用 (3)，在半径 $dj$ 之内再乘回。最大模原理给
$$
       \sup_{|z|\le dj}\|E b(z)\|
         \le C j^a e^{4r_+dj}
                         \left(\frac{d j+T}{4d j-T}\right)^j
         \le C e^{-c j}.                                             \tag{4}
$$
常数对截断一致，可去截断。增加 $C_1$ 后 $|v|\le d j/4$。这也证明了原波版本。

## 下半平面与移动的 Fourier 窗

对 $\Im z=-D<0$，用 (3) 除以 $(z-iT)^{a+1}$ 得下半平面有界向量。由 (4) 在实段 $[-dj,dj]$ 上的改进，两常数定理给
$$
       \|E b(z)\|\le C(T+|z|)^{a+1}
              \exp\left(-\frac{c j^2D}{j^2+|z|^2}\right).
                                                                    \tag{5}
$$
确实该段的 Poisson 质量至少为 $c jD/(j^2+|z|^2)$，可逐个单位对偶测试用最大模。

写 $H(x)=\int\psi(t)e^{-itx}dt$。则
$$
       b_{H_\delta}(v)=\int_{\mathbb R}
                       \psi(t-i)b\big(v+(t-i)/\delta\big)\,dt
$$
在每个 $M\le T$ 的带内成立。把积分下移一单位，(3) 在下半平面只有多项式增长，且 $\psi(t-iu)$ 在 $0\le u\le1$ 有 $C e^{-c\sqrt{|t|}}$ 的上盖。后一条由分部 $n$ 次用 $C^{n+1}(n!)^2$，取 $n$ 为足够小常数乘 $\sqrt{|t|}$ 的整数部分即可。这样的 Gevrey 窗可用 $e^{-1/x}\mathbf1_{x>0}$ 在两端的乘积再卷积区间而成，在半径为 $x/2$ 的小复盘用 Cauchy 和 $e^{-c/x}$ 得所用导数界。

令 $D=1/\delta$，则 $1\le D\le j^{2-\epsilon}$。$|t|>j^{\epsilon/8}$ 的积分由上述尾及 (3) 满足 (2)。在内段若 $D(1+j^{\epsilon/8})\le d j/2$，用 (4)。否则 (5) 的指数绝对值至少为
$$
        c\frac{j^2 D}{j^2+D^2 j^{\epsilon/4}}
                     \ \ge\ c'\min(D,j^{2-\epsilon/4}/D)
                     \ \ge\ c''j^{\epsilon/2}.
$$
这就证明 (2)。角动量大端的衰减来自于未截断波的换轴。没有将这项等式施于截乘后的波。

## 后续所用的谱截断

设 $d_*>0$ 充分大，只依赖窗和 $C_0$。对次数 $n\le R^{\epsilon/40}$、系数绝对值和至多 $\exp(C n+C)$ 的多项式 $P_n$，由 (2) 得
$$
       \|D_R^{-1}\mathbf1_{\{|B_R|>d_*\}} P_n(B_R)b_{H_\delta}(v)\|
                                 \le C_N R^{-N}\qquad (N>0).          \tag{6}
$$
对 $M\le R$ 或 $T/2<M\le T,\ T=2^kR,\ k\ge1$，有 $|B_R|\le4|S|/T$。于 $|B_R|>d_*$ 把 $|S|$ 按 $j\le|S|<2j$ 取二倍段，$j\gtrsim d_* T$。此时 $\exp(Cn+C)(1+8j/T)^n$ 乘 (2) 仍被 $C\exp(-c j^{\epsilon/16}/2)$ 控制，求和即得。固定二阶 Gevrey 紧窗或恒一的版本同样成立。
