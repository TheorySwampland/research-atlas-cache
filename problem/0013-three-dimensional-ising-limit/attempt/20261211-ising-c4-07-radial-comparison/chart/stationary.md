# 同号比值的半阶正则性

延续[两位置比值 (1)、(3)](ratio.md)，令 $B>0$。本页可以取 [02 全轨道反证 (1)–(6)](../../20261211-ising-c4-02-entropy/balance/spin.md) 所用的 $\sigma$ 有限伸缩不变测度。使用该端[全轨道图全纯性 (4)](../../20261211-ising-c4-02-entropy/review/chirp.md#一枚切线上的全纯界)、[质量乘法表示](../../20261211-ising-c4-02-entropy/balance/angular.md)及[位置边际 (1)](../../20261211-ising-c4-02-entropy/review/joint.md)。在这一推广中，定义 $m(dx,dy)$ 仍只需 $x$ 的离零紧带有有限边际，故 (1)、(3) 的比值表示照旧成立。不单独对可能不可积的真应力项取范数。

## 结论

在上述候选输入下有
$$
 \boxed{\quad
    \alpha=\alpha(\{1\})\delta_1+a(t)\,dt,\qquad
        a\in C_{\mathrm{loc}}^{\,1/2-\epsilon}
                   \big((0,1)\cup(1,\infty)\big)
                           \quad(0<\epsilon<1/2) .
 \quad}                                                            \tag{1}
$$
在负半轴 $a$ 仍实解析。对 $0<|s|\le 1$ 和 $|h|\le|s|/2$，正半轴还满足
$$
 \begin{aligned}
     |a(e^s)|&\le C_\epsilon |s|^{-1-\epsilon},\\
     |a(e^{s+h})-a(e^s)|&\le
                C_\epsilon |s|^{-3/2}|h|^{1/2-\epsilon}.            \tag{2}
 \end{aligned}
$$
证明同号情形不需[带号角向型](../commutator/boundary.md)。关键是把 $Q$ 与质量加权的 $H$ 作差，差的振幅在几何平均质量处消失。相位本身也在那里驻定。相位与 [02 折叠稿](../../20261211-ising-c4-02-entropy/review/fold.md#乘法对称的两个参数) 相同，那里所研究的是正的总能量角谱密度。

## 两个振幅

沿用[比值稿](ratio.md#从调和内积提取密度)的 $Q,H$，其中 $H$ 取两份 $p^{-1}MN_p$ 的内积。定义
$$
       q(s)=e^{-s/2}Q(e^s,1),\qquad h_0(s)=e^{-s/2}H(e^s,1).
$$
则有
$$
 \begin{aligned}
       q(s)+h_0(s)&=2B e^{-|s|/2},\\
       q(s)&=2B\int_{t>0}\sqrt t\,e^{-|s-\log t|/2}\,\alpha(dt).
 \end{aligned}                                                      \tag{3}
$$
置 $A(M)=(\mathfrak r Y_1^\natural)(M)$，$\mathfrak r$ 为横反射，$Y_p^\natural=\mathscr R(p)N_p$。在自旋 $j$ 上写
$$
      a_j(u)=e^{u/2}P_j A(e^u),\qquad
      b_j(u)=e^u a_j(u),\qquad c_j(u)=(a_j(u),b_j(u)).
$$
对每个整数 $k\ge0$，$\sum_j\|\partial_u^k c_j\|_2^2<\infty$。这由图全纯性及伸缩平移立即得到，如 [02 质量导数 (4)](../../20261211-ising-c4-02-entropy/review/density.md#角带上的光滑振幅)。写
$$
 \begin{gathered}
       C_j(u,s)=\langle c_j(u-s/2),c_j(u+s/2)\rangle,\qquad
       \phi(u,s)=-2\arctan\big(\sinh(s/2)\operatorname{sech}u\big),\\
       \lambda_j(u)=|j|\operatorname{sech}u .
 \end{gathered}
$$
把质量写成 $M=e^{u+s/2}$，则
$$
       h_0(s)-q(s)=
              \sum_j\int e^{ij\phi(u,s)}\tanh u\, C_j(u,s)\,du.       \tag{4}
$$
确实 $q$ 的振幅为 $a_j$ 两槽的配对，$h_0$ 的振幅是它乘 $M^2/e^s=e^{2u}$，即 $b_j$ 两槽配对。取差与取和之比为 $\tanh u$。相位是 $(e^s+iM)/(e^s-iM)$ 与 $(1-iM)/(1+iM)$ 之积的辐角。两积分在实轴按 Cauchy 绝对可和。

## 逐角带的导数

令 $J\ge1$ 取二幂。以下 $J$ 是正数，非角动量算子。取 $\chi$ 光滑紧支在 $(0,\infty)$，可用 $\chi(\lambda/J)$ 及一枚低端光滑函数组成单位分解。对任一固定的 $0<c<C<\infty$，有
$$
     \sum_j\int_{cJ\le\lambda_j(u)\le C J}
                            \|c_j(u)\|^2du\le C'/J.                 \tag{5}
$$
这是 [02 联合极限 (2)](../../20261211-ising-c4-02-entropy/review/joint.md#纯角尾) 对紧角窗的上界。也可由调和内积直接取 $p=1+\delta/J$ 比较 $U_p,U_1$，其中 $\delta>0$ 固定充分小。在上述带上相位变动模离零有正距，去相位后的图误差为 $O(1/J)$，而 $\|U_p-U_1\|^2=2B\delta/J$。

固定 $T<\infty$。对任意非负整数 $k,l$，$|s|\le T$，有
$$
     \sum_j
       \left\|\partial_u^k\partial_s^l
          \big(\chi(\lambda_j(u)/J)C_j(u,s)\big)\right\|_{L^1(du)}
                         \le C_{\epsilon,k,l,T} J^{-1+\epsilon}.   \tag{6}
$$
实际上平移 $s/2$ 只把 $\lambda_j$ 改变有界倍数。在稍大的角带上先乘一枚光滑截断，截断的 $u$ 导数各阶一致有界。截断后的 $c_j$ 在平方和二次范数上由 (5) 有 $O(J^{-1/2})$，任意固定 $n$ 阶导数有 $O_n(1)$。在 $u$ 的 Fourier 变量作 Hölder 插值，$n$ 充分大，得到所需固定阶各有 $O_\epsilon(J^{-1/2+\epsilon/2})$。两槽 Cauchy 即得 (6)。

## 驻相时多消去一阶

记 (4) 插入 $\chi(\lambda_j(u)/J)$ 后为 $I_J(s)$。对 $0<|s|\le T$ 和 $0\le n\le3$ 有
$$
    |\partial_s^n I_J(s)|
      \le C_{\epsilon,n,T} J^{n-1+\epsilon}
                          \min\{1,(J|s|)^{-3/2}\}.                 \tag{7}
$$
低端 $\lambda_j\lesssim1$ 的一项在整个 $s$ 紧段上光滑。证明如下。对指数求 $s$ 导数时，$(j/J)\partial_s^l\phi$ 在该角带上连同任意固定阶 $u$ 导数一致有界，$l\ge1$。故付 $J^n$ 后，所得每项仍有显式 $\tanh u$ 和满足 (6) 的振幅。低端同理。直接估计得 (7) 的第一种上盖。

设 $J|s|\ge1$。用
$$
       j\partial_u\phi
          =\frac{2j\sinh(s/2)\operatorname{sech}u}
                   {1+\sinh^2(s/2)\operatorname{sech}^2u}\tanh u .
$$
故 $\tanh u/(j\partial_u\phi)$ 在 $u=0$ 可去，且在整个角带上连同固定阶导数至多 $C_T/(J|s|)$。先作一次分部积分，消去 $\tanh u$ 并取得这一因子。剩余振幅及任一固定阶 $u$ 导数按 $L^1$ 再求和仍有 (6) 上盖。

再取 $\delta=(J|s|)^{-1/2}$。在 $|u|\le2\delta$ 上，振幅的上确界可用一次导数的一次范数控制，故多得 $\delta$。在 $|u|\ge\delta$ 上插入光滑截断再分部积分一次。相位导数的倒数至多 $C_T/(J|s|\min(1,|u|))$，其导数至多 $C_T/(J|s|\min(1,|u|^2))$。在 $\delta\le|u|\le1$ 对后者用振幅上确界并积分，其余用 (6)，截断导数支在宽度 $O(\delta)$ 的段上。总计多得 $C_T/(J|s|\delta)=C_T\delta$。这证明 (7)。每一行的分部积分均可先限于有限自旋再送极限，因截断使非零行的 $u$ 支撑有界。

## 求和与反演

在离零的 $s$ 紧段上，(7) 的前两阶导数一致可和。令 $d=|s|\le1$，二阶导数在 $J\le1/d$ 及其余两端分别求和，得 $C_\epsilon d^{-1-\epsilon}$。对 $|h|\le d/2$ 的二阶导数差，用 (7) 的 $n=2,3$ 给每带
$$
                 C_\epsilon J^{-1/2+\epsilon} d^{-3/2}
                                         \min(1,J|h|).
$$
求和得 $C_\epsilon d^{-3/2}|h|^{1/2-\epsilon}$。由 (3) 首式，同样结论适用于 $q''$。再按 (3) 次式取分布导数，
$$
       q/4-q''=2B(\log)_*(\sqrt t\,\mathbf1_{t>0}\alpha(dt)).
$$
故离开 $s=0$ 时右侧密度为 $2B e^{3s/2}a(e^s)$，得到正侧的 (1)–(2)。

负比值用[复质量线 (6)](ratio.md#两个动量异号时移动质量积分线)。在 $\sigma$ 有限情形，图全纯性只取实点周围小复盘，但伸缩使对数质量变量仍有一致宽度的小条带。于是只把积分线向上、下移动小角，已经足够给负半轴全部实解析性。没有在此情形要求大角度扇区的伸缩包络可积。

以上改进允许 $\alpha$ 在比值一带有原子，也未给其连续部分近一时的严格幂节省。式 (2) 自身在一附近不可积，有限质量另由 (1) 中 $\alpha$ 为概率保证。
