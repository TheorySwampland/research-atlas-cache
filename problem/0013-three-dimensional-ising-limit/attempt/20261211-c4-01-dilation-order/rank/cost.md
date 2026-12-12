# 磁荷比首次接触的二次精度

ising-01 · Lacia。候选。接[比值停树 (1)–(7)](../terminal/ratio.md)、[一般穿源树 (6)–(9)](../terminal/general.md)、[分组双侧估计](../terminal/packet.md#两侧的组估计)及其上游。保留同窗三次一致严格差。这里在任意小的实际磁荷尺度 $d$ 上控制**相对**比值损失为 $O(d^2)$，可直接使用 09 端[有限误差的集中二择](../../20261211-ising-c4-09/projection/concentration.md#相对误差的实际门槛)。

## 接触和结论

采用[比值稿](../terminal/ratio.md#结论)的全部前提。$Z,W$ 是题定实际磁切线的正倍数，$g=g_W\asymp g_Z$ 全尺度可比，$T_U=[s^3]J_U(s\,\cdot)$，正窗有 $T_Z\le\gamma T_W$。取 $1<\Theta<\gamma^{-1/2}$，$\tau=1/\Theta$，$\Gamma=1/\gamma$。取非负有界紧支体窗 $h$ 及 $a,b>0$，满足
$$
       F_Z(ah),F_W(bh)<1,\qquad q(u)=J_Z(au),\quad w(u)=J_W(bu),
       \qquad q(u)\le\Theta w(u)\quad(0\le u\le h).
$$
写
$$
      Q=q(h)>0,\quad E(u)=\Theta w(u)-q(u),\quad E_0=E(h).
$$
先容许 $E_0\ge0$。下文固定 $\Theta,\gamma$，常数不依赖首根余量。最后选叶时要求 $a/b\le\Theta'<\Theta$，特别可取[比值稿 (1)](../terminal/ratio.md)的首次接触，彼时 $E_0=0$。

给一枚共同正下界和有限上界之间的 $1$-Lipschitz 函数 $R(x)$，这两个界可随试验改变。按[半径停树](../terminal/stopping.md#按局部半径停树)，用足够大的立方作根，全部支撑在中心半盒内。每枚盒 $C$ 记最长边 $r_C$、$g_C=g(r_C)$、$q_C=q(h|_C)$。按本盒 $a h|_C$ 的[均分磁荷](../terminal/trimming.md#记号)选切面。在 $r_C\le\sup_C R/2$ 时停为叶，物理叶称 $D$，记 $E_D=E(h|_D)$。假定所有节点统一满足 $g_C q_C\le C_0 d$，$C_0$ 固定。则在 $d$ 充分小时，
$$
 \boxed{\quad
    \mathbb E\left[
       \sum_C g_C^2q_C^3+
            Q-\sum_D q_D +\sum_D E_D
               \right]\le C(E_0+d^2 Q).
 \quad}                                                            \tag{1}
$$
期望只在随机切分上取。叶尺度和 $Q$ 的大小均不进入常数。

若 $E_0=0$ 且 $a/b\le\Theta'<\Theta$，对任给 $0<\xi<1$ 有 $c_\xi,C_\xi,d_\xi>0$，对每个 $0<d\le d_\xi$ 可选一批内部不交的矩形叶，长宽比至多三，满足
$$
 \boxed{\begin{gathered}
          \sum_{D\text{ 选中}} q_D\ge(1-\xi)Q,\qquad
          \sum_{D\text{ 选中}} w(h|_D)\ge(1-\xi)w(h),\\
          c_\xi d\le g_D q_D\le C_0 d,\qquad
              E_D\le C_\xi d^2 q_D\quad(D\text{ 选中}).
 \end{gathered}}                                                    \tag{2}
$$
$C_0$ 在此为固定几何常数。取 $d$ 足够小，则每枚选中叶也是[比值稿 (2)](../terminal/ratio.md#结论)的坏叶，适用该稿的剂量及谱带结论，只要 $a,b$ 采用那里的选法。

## 保留三点和的系数

设 $P=\mathbb E\sum_D q_D$，$S=\mathbb E\sum_C g_C^2 q_C^3$。先有
$$
                         S\le C(Q-P)+C d^2 Q .                    \tag{3}
$$
确实在[逐树三次和 (3)](../terminal/ratio.md#任意小荷树的三次和)的证明中，隔开两枚重后代时使用的是代差小于固定 $k$ 的合并增量，这里只算非叶 $p_C=q_C-\sum_{\rm 儿子}q_{C'}$，其总和为 $Q-\sum_D q_D$。若第 $k$ 代所剩荷小于 $3q_C/4$，则代差小于 $k$ 的全部 $p$ 连同物理叶的 $p_D=q_D$ 共同支付，系数只有 $4C_0^2d^2$，各节点重数至多 $k$。另一种集中项在全树求和后仍由左边一半吸收。此处 $k$ 与 $d$ 无关，故得 (3)。

对任意 $\zeta>0$，有
$$
   \mathbb E\sum_D w(h|_D)+\tau^3\Gamma(Q-P)
          \le w(h)+\zeta S+C_\zeta d^2 Q .                        \tag{4}
$$
下面说明为什么这里可以保留 $\zeta S$ 而无需改成 $\zeta Q$。

* 记 $X_C$ 为以 $a h|_C$ 的均分磁荷计的带幂壁距积分。由[穿源树 (6)、(8)](../terminal/general.md)及[半径停树 (6)–(7)](../terminal/stopping.md)，$\sup X_C\lesssim d$，两份投影求和 $\mathbb E\sum_C X_C(K^j X^2)_C/g_C\lesssim_j S$，且 $\mathbb E\sum_D X_D/g_D\lesssim Q$。这里辅助确定网格只保留同心放大格内有支撑点 $x$ 满足 $R(x)\le6s$ 的格。因沿该点的祖先链在边长远大于 $s$ 时不可能停，反向覆盖就在同一棵树上给其确定和至多 $C S$。物理叶满足 $R(x)/6<r_D\le R(x)$，给末项的一次求和。无须另设备用树。
* 取固定小的退条比例 $\delta$，再取分组宽度 $m$。以 $v_B=\sum_{D'\text{ 为组底}}q_{D'}\rho_{D'}$ 记全荷的组代理。按[组估计对小侧的误差式](../terminal/packet.md#两侧的组估计)，在物理叶处用[穿源补证 (9)](../terminal/general.md#物理叶的求和补证)，得到
  $$
       \left|Q-P-\mathbb E\sum_B T_Z(v_B)\right|
                  \le (C/m+C_m d^2) S+C_m d^2 Q .
  $$
  组底的自身三次项已计入，非物理节点成为底盒的概率至多 $1/m$，物理叶的三次费用至多 $C d^2 Q$。
* 在大侧每个非物理底盒退薄条后按内核磁荷的 $\tau$ 倍取真实删减源。由于对所有子窗有 $w\ge\tau q$，不会供给不足。真实交叉项只增不减，[放大稿 (10)–(12)](../terminal/amplification.md#每组重新选取真实子窗)和[退条损失 (1)](../terminal/trimming.md#记号)在改用 $S\lesssim Q$ **以前**给出
  $$
    w(h)\ge\mathbb E\sum_D w(h|_D)+
             \tau^3\mathbb E\sum_B T_W(v_B)
        -(C\delta+C_\delta/m+C_{m,\delta}d^2) S-C_{m,\delta}d^2 Q .
  $$
  大侧组底离壁，消息上盖按[底盒 (6)](../terminal/packet.md#两侧的组估计)给出。退条的确定网格与本节第一项相同，故付 $C\delta S$。单腿浅层费用及物理叶仍只付 $C_{m,\delta}d^2Q$。

依次取 $\delta$ 小、$m$ 大、$d$ 小，用同窗三次序合并得 (4)。代入 $w(h)=\tau(Q+E_0)$，
$$
     \tau\,\mathbb E\sum_D E_D+(\tau^3\Gamma-\tau)(Q-P)
                    \le\tau E_0+\zeta S+C_\zeta d^2Q .
$$
$\tau^3\Gamma-\tau>0$。按 (3) 先取 $\zeta$ 充分小，吸收后再用 (3) 得 (1)。

## 由整窗均分磁荷选半径

令 $\mu=\mu_h$ 为整份 $a h$ 的均分磁荷。其质量为 $Q$，$\mu(C)\ge q_C$。对每个支撑点 $x$，若存在满足下式的半径，取其中最大的 $r(x)$，
$$
                        g(r)\mu(Q_r(x))\ge d .                     \tag{5}
$$
每份固定试验上 $\mu$ 有有界密度，由 05 端[极限传递 (3)](../../20261211-ising-c4-05/zero/limit.md)或正系数及固定窗的首根余量得到。故所有可用半径在正紧区间内。由连续性可取到最大值。选择的盒满足
$$
          \mu(Q_{r(x)}(x))=d/g(r(x)),\qquad
         \mu(Q_{12r(x)}(x))\le C d/g(r(x)).
$$
尽管 $\mu$ 在盒内会计入跨盒项，这两项都只用同一份确定测度。

在这些盒中取有限不交族 $Q_{r_i}(x_i)$，使每个可用中心 $x$ 都有某个 $i$ 满足 $r(x)\le2r_i,\ |x-x_i|_\infty\le3r_i$。依次取剩余半径上确界一半以上的盒，删掉所有与其相交者即可。故
$$
            \sum_i 1/g(r_i)\le Q/d,\qquad
                  \sum_i\mu(Q_{12r_i}(x_i))\lesssim Q .            \tag{6}
$$
若无可用中心，则下面只留固定小尺度。取 $0<\omega<1/4$，在 $10\le\lambda\le11$ 平均得一枚 $\lambda$，满足
$$
       \mu\left(\bigcup_i\{x:||x-x_i|_\infty-\lambda r_i|
                                    \le\omega r_i\}\right)
                               \lesssim\omega Q .                 \tag{7}
$$
对每一 $i,x$ 只占长度至多 $2\omega$ 的参数，故 (6) 足以求和。

取 $t>0$ 足够小，使所有支撑直径至多 $t$ 的正子窗均有 $q(u)/w(u)\le(\Theta+\Theta')/2$。这由固定表的密度上盖、方差趋零和单腿正分式给出。令
$$
           R(x)=\max\{t,\ \max_i(\lambda r_i-|x-x_i|_\infty)\}.
$$
这是所需 Lipschitz 函数。若 $r(x)$ 有定义，则 $R(x)\ge7r_i\ge 7r(x)/2$。根取足够大。非叶若 $g_C q_C\ge d$，取本盒内支撑点 $x$，则 $g_C\mu(Q_{r_C}(x))\ge d$，故 $r(x)\ge r_C$，这与未停矛盾。叶由父盒继承 $g_D q_D\le C_0d$。所以 (1) 可以使用。

## 轻叶的总量

先去掉 $r_D\le t$ 的叶，其总荷至多为 $C_{\Theta,\Theta'}\sum_D E_D$。其余叶选 $x\in D$ 在 (7) 的坏集以外，若这样的点不存在，则这批叶总荷由 (7) 支付。因 $R(x)\ge r_D>t$，有某枚 $i$ 满足
$$
        x\in Q_{\lambda r_i}(x_i),\qquad
             \omega r_i/6<r_D\le11 r_i.
$$
给每片叶分配一枚这样的 $i$。对固定 $i$，全部分配叶都在 $Q_{22r_i}(x_i)$ 内，内部不交且长宽比有界，所以至多 $C\omega^{-3}$ 枚。对其中 $g_D q_D<c' d$ 的叶，由 $1/g_D\lesssim1/g(r_i)$ 和 (6)，全部总荷至多 $C\omega^{-3} c' Q$。

现在 $E_0=0$。按 (1) 选一张树使左端括号至多 $C d^2Q$。以上还未扣掉的叶中，$E_D>C_\xi d^2 q_D$ 的叶总荷至多 $C Q/C_\xi$。依次取 $\omega$ 小、$c'=c_\xi$ 小、$C_\xi$ 大，最后取 $d$ 小，剩余 $q$ 总和至少 $(1-\xi)Q$。用 $w\ge\tau q$ 和 $w(h)=\tau Q$ 得第二个总和下盖，证 (2)。

本页没有得到 $o(d^2)$。当 $g_D q_D$ 与 $d$ 可比时，(2) 正处在[跨区三次式](../../20261211-ising-c4-09/projection/cut.md)的自然误差尺度。若改用小得多的宿主仍能保留非零比例的荷，且新尺度下的全荷仍趋零，则旧误差相对于新尺度的三次费用趋零，可接续考察更细的集中。
