# 同一极限控制在另一张表上的饱和立方根测度

ising-10 内部 tilt，Lacia。采用[本端饱和等式](equal.md)、01 端[立方根费用 (1)–(3)](../../20261211-c4-01-dilation-order/gauge/budget.md)、09 端[分胞 (7)](../../20261211-ising-c4-09/entropy/trace.md)、[立方根识别 (6)–(11)](../../20261211-ising-c4-09/entropy/root.md)和[两份三点势 (2)–(3)](../../20261211-ising-c4-09/diffuse/potential.md)。上游均保留候选状态。本页坚持在**同一份**近极大极限控制上换场表，未将 01 端[混合奖励奇异 (1)](../../20261211-c4-01-dilation-order/gauge/singular.md)的控制与这里的控制混同。

## 一般可比表

$\mu$ 是本端[饱和稿](equal.md)所用非零控制，$\mu_n=u_n\,di$，$h_n=u_n/t_n$ 是相同的原强表列。允许 $Z_1$ 为另一枚实际磁切线的正倍数，轴二点在全尺度上与 $X$ 双向可比。特别包括 $Y=X(k\,\cdot)$ 和任一固定倍率。为不与饱和稿的立方根 $Z$ 混淆，以下写 $W$ 表 $Z_1$。对任意有固定正上下界的有界可测乘子 $v$，存在同一个有限正测度 $\lambda_W$，使
$$
  \boxed{\qquad s v(i)b_W(sv\mu;i)^{1/3}\,d\mu(i)
             \ \rightharpoonup\ d\lambda_W(i),\qquad
                \operatorname{supp}\lambda_W=\operatorname{supp}\mu .
  \qquad}                                                          \tag{1}
$$
这里按有限测度在固定紧集上弱收敛，零集不由拓扑支撑相等决定。允许 $\lambda_W$ 含相对 $\mu$ 的奇异部分。由 10 端[饱和等式 (2)](equal.md#选择的变分问题)，$\lambda_X=Z\mu$，且 $0<Z<\infty$ 在 $\mu$ 几乎处处成立。对 $W$ 还没有同一正性结论。

对 $J$ 层随机平移胞 $C$，中心 $o_C$，宽 $r=2^{-J}$，固定大 $M$，记
$$
    X_C^W=Q_W(\infty\mu|_C),\qquad
    B_{C,M}^W=\lim_{s\to\infty}
             b_W(s\mu|_{B_{Mr}(o_C)^c};o_C).
$$
限于每个固定 $J,M$，第二项有严格正下盖，允许依 $J,M$，因为外场具有空球且满足下述多项式上盖。有
$$
  \lim_{M\to\infty}\limsup_{J\to\infty}\mathbb E_\sigma\sum_C
          |\lambda_W(C)-X_C^W (B_{C,M}^W)^{1/3}|=0.                 \tag{2}
$$
因而 $\lambda_W$ 只依 $\mu$ 的零集族，理由同[等价类稿 (3)](class.md#饱和数据只看零集)，适用于满足本页前提的任意两份等价控制。

## 为什么换表后仍能作此传递

对任意有界正子源 $a\le h_n$，有
$$
                 Q_W(a|_P)\le C Q_X(h_n|_P)
$$
对任意可测部分 $P$ 同时成立，由[三点容量比较](../../20261211-ising-c4-09/tail/charge.md#随机分组)及单调性。由此 $W$ 表的 $T_j$ 及局部球荷有[点梯度稿 (5)](../../20261211-ising-c4-09/entropy/trace.md#强场条件)所需共同多项式与弱荷上盖。另取充分大固定 $a_0>2$，使 $u^{a_0}\le C u^2\eta(u)$ 在模型容量上盖以内成立，$\eta$ 为[三次稿](cubic.md)的价格。可将 $a_0$ 再增一，使比值在零处消失。用 $g_l^W=\sqrt{K_W(2^{-l})}$，在任一固定平移格上令
$$
     Z_{a_0}^W(a)=\sum_{l\in\mathbb Z}\sum_{P\text{ 第 }l\text{ 层}}
                      (g_l^W Q_W(a|_P))^{a_0} Q_W(a|_P).
$$
则
$$
       \sup_{n,\,a\le h_n} Z_{a_0}^W(a)\le C,\qquad
           \lim_{j\to\infty}\limsup_n
                   \sup_{a\le h_n} Z_{a_0,\ge j}^W(a)=0 .           \tag{3}
$$
对平移平均格，$X$ 侧的 $Z_\eta$ 有共同上盖，且其单胞函数 $\int_0^u\eta(d)d^2\,dd\asymp u^3\eta(u)$，用 $\eta$ 的翻倍界即可。固定格的费用由同宽邻胞及次可加性换回平均格，上盖独立于所用平移。第二项用弱荷和所选比值趋零，尾部只对比整份 $Z_\eta$，无须它的尾部本身紧。

固定 $s$，取 $\underline v\le v_n\le\overline v$ 使 $v_n\mu_n\Rightarrow v\mu$，例如连续逼近再对角。下文 $a=sv_nu_n$ 最终满足 $a\le h_n$。由 01 端[费用 (2)](../../20261211-c4-01-dilation-order/gauge/budget.md#结论)知
$$
                \limsup_n\int b_W(a;i)^{1/3}\,da(i)\le C
$$
独立于所固定的 $s\ge1$，此处 $da=a\,di$。对充分细的 $J$，$a|_C$ 在全尺度满足弱荷上盖，由小半径及超过胞宽后按独算总荷比较。定义
$$
                 V_C(a)=\int_C b_W(a|_C;i)^{1/3}\,da(i).
$$
同稿 (1) 给出
$$
       |Q_W(a|_C)-V_C(a)|
          \le\delta_J\left[Q_W(a|_C)+Z_{a_0}^W(a|_C)\right],
                               \qquad\delta_J\longrightarrow0 .    \tag{4}
$$
可取共同上盖在 $n$ 充分大时成立，$s$ 及 $\underline v,\overline v$ 先固定。用于 $Z_{a_0}$ 的格可选同一平移。于是
$$
       \sum_{C\text{ 第 }J\text{ 层}} Z_{a_0}^W(a|_C)
                                \le C Z_{a_0,\ge J}^W(a).
$$
确实 $l\ge J$ 直接嵌套求和，$l<J$ 时每个 $C$ 的全部粗层由本胞的 $J$ 层费用乘滑动幂几何和支付。

把 09 端[立方根 (6)](../../20261211-ising-c4-09/entropy/root.md#切口与同一层的全部胞)用在 $W$ 上。其证明只需分胞相对式及 $\int b_W^{1/3}da$ 的共同上盖，对每点按平移平均近壁幂即可。这两项均已取得。设 $B_{C,M}(a)$ 为上文外球梯度的有限 $a$ 版本，得到
$$
 \limsup_n\mathbb E_\sigma\sum_C
       \left|B_{C,M}(a)^{1/3} V_C(a)-\int_C b_W(a;i)^{1/3}\,da(i)\right|
                \le C M^{-\gamma}+o_{M,J}(1)
$$
对固定 $M$ 送 $J\to\infty$，余项独立于 $s$。乘 (4) 以 $B_{C,M}(a)^{1/3}$，将其右侧的 $Q_W$ 先按 $\delta_J<1/2$ 吸收改为 $V_C$，剩余的 $Z_{a_0}$ 费用用 (3)。故上一式可将 $V_C(a)$ 换成 $Q_W(a|_C)$，右侧仍为所示量级。这样避免用 $T_J$ 乘未知速率的 $\delta_J$。

固定 $J,M,s$ 后，先用[点梯度 (2)–(4)](../../20261211-ising-c4-09/entropy/trace.md)传至 $sv\mu$，再令 $s\to\infty$。$W$ 的几何比较和共同上盖已在 (3) 前核对。每个固定胞的独算荷与外球梯度均有饱和极限，由 $v$ 的上下常数夹逼，且不依 $v$。任一弱聚点对几乎每个平移不给这层胞壁质量，故满足 (2)。每个连续测试在各胞上只须以一个值逼近，费用至多为测试的连续模乘共同质量上盖。由 (2) 所有弱聚点给相同的读数，得到 (1) 的收敛。此处对每个 $J$ 先用与 $s$ 无关的 (2) 右端上盖，再取遍 $J,M$，没有要求原测度的二点能量有限。

## 每个有质量的邻域均保留质量

设 $O$ 是一枚开集，$\mu(O)>0$。取连续 $0\le\phi\le1$，支于 $O$，使 $\phi=1$ 的集合内部有一块正 $\mu$ 质量的紧集 $F$。取充分细的固定 $J$，把所有与 $F$ 相交的盒及固定一层邻盒限制在 $\phi=1$ 区域。取 $s\ge1/\underline v$，由磁荷单调性、次可加及在该内部支撑的一份正连续下测试 $\chi\le1$，
$$
             \liminf_n\sum_{C:\,C\subset\{\phi=1\}}
                        Q_W(a|_C)\ge Q_W(\chi\mu)>0
$$
对每个平移成立。可令 $\chi=1$ 于 $F$，且其支撑的 $r_J$ 固定倍邻域仍在 $\phi=1$。下盖由固定剂量传递。先选 $\chi$，再使 $J$ 充分大，由 (3)–(4) 得这些胞的 $V_C(a)$ 之和也有共同正下盖。按[点梯度局部下盖 (2)](../../20261211-ising-c4-09/entropy/marked.md)与[随机切口 (5)](../../20261211-ising-c4-09/entropy/limit.md)，用该**固定**尺度 $r_J$ 作为弱半径，得到
$$
       \mathbb E_\sigma \sum_{C:\,C\subset\{\phi=1\}} V_C(a)
                          \le C_J\int \phi(i)b_W(a;i)^{1/3}\,da(i).
$$
具体地，先比较半径 $2r_J$ 球内和整表的梯度，再将球内缩至本胞，因距离壁的负小次幂在平移下有共同的可积平均。$C_J$ 允许任意大，但一经固定就独立于后续 $s,n$。先送 $n$ 后送 $s$，得 $\lambda_W(\phi)>0$。反向支撑包含由弱收敛直接成立，证明 (1)。

## 绝对连续部分的检验

按一套共同平移使非负层嵌套，写 $C=C_J(i)$。$M_C=\mu(C)>0$ 按 $\mu$ 几乎处处理解。由 (2) 和网格鞅微分定理，在 $d\sigma\,d\mu$ 下有
$$
   \frac{X_C^W}{M_C}(B_{C,M}^W)^{1/3}
                  \longrightarrow z_W(i)=
                       \frac{d(\lambda_W)_{\rm ac}}{d\mu}(i)
               \quad\text{依测度，先 }J\to\infty\text{ 再 }M\to\infty .
                                                                    \tag{5}
$$
即对任一固定误差门槛，先取概率的 $J$ 上极限再送 $M$，所得为零。确实 (2) 控制该量与 $\lambda_W(C)/M_C$ 之差的 $L^1(\mu)$，而后一个鞅比例允许失去奇异部分，只在依测度意义使用。$W=X$ 时 $z_X=Z>0$，所以下式按同一次序成立：
$$
        \frac{X_C^W}{X_C^X}
          \left(\frac{B_{C,M}^W}{B_{C,M}^X}\right)^{1/3}
                         \longrightarrow \frac{z_W(i)}{Z(i)}.      \tag{6}
$$
若 $W=Y$，再把 $J$ 在 $N\le J<2N$ 均匀选取，由 09 端[三次势 (3)](../../20261211-ising-c4-09/diffuse/potential.md#陈述)，$X_C^Y/X_C^X\to c^{-1/2}$ 依测度。因此
$$
        \left(\frac{B_{C,M}^Y}{B_{C,M}^X}\right)^{1/3}
                \longrightarrow \sqrt c\,z_Y(i)/Z(i)
                      \quad\text{依测度}.                          \tag{7}
$$
这里同样先取 $N$ 的上极限再送 $M$。未在未经层号平均的 (7) 中消去两份独算荷比。

最后，若 $\lambda_W$ 有非零奇异部分，则
$$
            s^2[Q_W(\infty\mu)-Q_W(s\mu)]\longrightarrow\infty.    \tag{8}
$$
确实若 $s^3\int b_W(s\mu)\,d\mu$ 沿一列有界，立方根在 $L^3(\mu)$ 有有界子列，故 (1) 的唯一弱极限必须绝对连续。于是此乘积趋向无穷。沿 $[s,2s]$ 积分并用 GHS 单调性得 (8)。这给出了一个由饱和差排除奇异性的充分条件。尚未在 $Y$ 表证明相应上盖。
