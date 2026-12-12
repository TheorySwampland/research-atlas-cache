# 切口压平与圆环径向导数的谱公式

承接[两半圆正核 (1)](stadium.md)、[等长一阶变分 (1)](round.md)与[分开两片 (1)–(3)](force.md)。始终只在一枚实际切线中比较。强度 $b\in[0,\infty]$，约定 $b=\infty$ 表[闭曲线 (2)](loop.md)的极限。写
$$
  g_{R,b}(l)=F_b(R,lR),\qquad f_b(R)=g_{R,b}(0),\qquad
  u_{R,b}=R U_X(b,b;2R).
$$
令 $\nu_{R,b}$ 为[正核 (1)](stadium.md)的概率谱经 $p\mapsto R p$ 推前所得，故
$$
       e^{g_{R,b}(l)-g_{R,b}(0)-l u_{R,b}}
                      =\int e^{-l p}\,d\nu_{R,b}(p).
$$
本稿给出一阶导数和**全强度一致**的谱尾。所有结论沿用上游候选核验状态。

## 结论

对任意 $0<\eta<1$，有
$$
 \boxed{\qquad
     \sup_{X,R,b}\int_0^\infty p^{1+\eta}\,d\nu_{R,b}(p)<\infty,\qquad
     \frac1\pi\frac{d f_b(R)}{d\log R}
         =g_{R,b}'(0+)=u_{R,b}-\int p\,d\nu_{R,b}(p).
       \qquad}                                                      \tag{1}
$$
其中 $R>0$，$X$ 采用固定探针单位，$b$ 可任意，故场乘正常数不影响一致性。右端对 $R$ 连续，硬场时也对 $X$ 连续。特别单个硬圆环的伸缩方向可用一个有界的一阶矩比较检验。还没有得到 $u_{R,\infty}$ 与该一阶矩的大小次序。

## 两种等长改形

以下长度均按 $R$ 计，将 $0<l,\delta<1/20$ 视为无量纲数。尺度换元把几何界归到 $R=1$，只改磁单位和实际切线。用 $C$ 表示不依赖强度、半径和切线的常数，$D(t)=1+|\log t|$。

在单位圆的上、下两个切点附近，把切向角改为平角，令每一处正中长 $2\delta$ 的段成为水平直段。在距该端点的弧长 $\ge2\delta$ 处不改切向角。具体地，在上方从中点按有号弧长 $s$ 计，用一枚偶光滑截断 $\chi(s/\delta)$ 乘原来相对水平的切向角，$\chi=0$ 于 $[-1,1]$、$\chi=1$ 于 $|s|\ge2$。下面按半周反向给出。积分得闭曲线，刚体平移至中心为零。左右两边仍反射对称，曲率有绝对上盖，弦长与较短弧距统一可比。把直段再伸长 $l$，允许 $l\ge-2\delta$。对应的已扣压强读数记为 $g^\delta_{R,b}(l)$；两端弧的形状固定，直段长度为 $(2\delta+l)R$，其间隔在 $[R,3R]$ 内，不随 $l$ 改变。

对 $0\le l\le1/10$，有
$$
 \begin{aligned}
    |g_{R,b}(l)-g^\delta_{R,b}(l)|&\le C\delta^2 D(\delta),\\
    |g_{R,b}(l)-f_b(R(1+l/\pi))|&\le C l D(l),\\
    |g^\delta_{R,b}(-\delta)-f_b(R(1-\delta/\pi))|
                                      &\le C\delta D(\delta).       \tag{2}
 \end{aligned}
$$
$l=0$ 时第二行按零读。三次比较都令周长不变。取切向角的线性插值，半周期反向使运动始终闭合，各曲线有统一弦长下盖，因为相对起始角改动的上确界至多 $C(l+\delta)$，只需该量足够小。对分片 Lipschitz 切向角可按[圆变分稿](round.md)先磨光。使用[强度一致估计](force.md)时把弧距取成较短弧距，证明完全相同，短弦的条带部分仍在固定强度下先送宽度至零。第二、三行的切向速度上确界分别为 $O(l),O(\delta)$，在弧长下的 Lipschitz 常数为 $O(1)$，故由该稿 (3) 的和式得到。

第一行需要局部性。改角只发生在总长 $O(\delta)$ 的固定个数短片上，转角改动 $O(\delta)$，弧长 Lipschitz 常数有界。对间距档 $r/2<d_{\rm arc}\le r$，沿插值的弦长平方变化率在 $r\le\delta$ 时至多 $C r^4$；仅有 $O(\delta/r)$ 对尺度 $c r$ 的小块可能受影响。其余的较短弧完全不经过改动片。对 $r>\delta$，受影响的小块对仅 $O(1)$，弦长平方变化率至多 $C r^2\delta^2$。确实切向差的双积分里速度差必须有一端在改动片，面积至多 $C r\delta$，普通切向差至多 $C r$，速度差至多 $C\delta$。按[分开两片 (1)](force.md)，每对块至多付 $C r^{-2}$。故前半按档付 $C\delta r$，后半按档付 $C\delta^2$，合计首行。磨光时可取宽度远小于 $\delta$，保持短片的长度上盖。各式对有限强度证明后送至硬场。

## 用可向后延拓的谱控制端点

$l\mapsto g^\delta_{R,b}(l)$ 也有[正核 (1)](stadium.md)的表示，只需把两端半圆换成固定的压平端弧，时间变量改成 $l+2\delta$。反射拼接、长端比较及 $L\ge R$ 时的误差论证只要求弧段直径 $O(R)$、两条端直线互距与 $R$ 可比、与接线切向相同且整个短几何族有共同的局部弦长下盖。正核上端斜率 $u^\delta$ 由两直线间距确定，$0\le u^\delta\le C$。由 (2) 可知 $g^\delta(-\delta)$ 及 $g^\delta(0)$ 一致有界。紧区间内其余非负 $l$ 的界来自 (2) 首行及[两半圆稿](stadium.md)。

选一个公共的常数 $u_*\ge\sup\{u_{R,b},u^\delta\}$。不能在比较两个核时忽略谱底的移动。暂省 $R,b$，写
$$
       K(l)=\exp(g(l)-g(0)-u_* l),\qquad
       K^\delta(l)=\exp(g^\delta(l)-g^\delta(0)-u_* l).
$$
它们都是概率的 Laplace 变换，支在非负轴。第一个概率 $\nu^*$ 就是 $\nu_{R,b}$ 向右平移 $u_*-u_{R,b}$，第二个 $\nu^\delta$ 还有
$$
  \boxed{\quad
      \int e^{\delta p}\,d\nu^\delta(p)=K^\delta(-\delta)\le C,\qquad
       \sup_{0\le l\le 1/10}|K(l)-K^\delta(l)|\le C\delta^2 D(\delta).
       \quad}                                                     \tag{3}
$$
第一式用 $l=-\delta$ 仍在允许的正长度 $l+2\delta$ 内，第二式只用 (2) 的第一行。

## 任意固定阶的正差分

取正整数 $m$，$0<t\le1/(10m)$。对 (3) 的两个函数同时用步长 $t$ 的 $m$ 阶差分，恰有
$$
  \begin{aligned}
     \int (1-e^{-t p})^m\,d\nu^*(p)
       &\le C 2^m\delta^2D(\delta)
                       +\int(1-e^{-tp})^m\,d\nu^\delta(p)\\
       &\le C 2^m\delta^2D(\delta)+ C m! (t/\delta)^m .
  \end{aligned}                                                     \tag{4}
$$
第二行用 $(\delta p)^m\le m!e^{\delta p}$。取 $\delta=t^{m/(m+2)}$，充分小的 $t$ 得
$$
      \nu_{R,b}([1/t,\infty))\le\nu^*([1/t,\infty))
          \le C_m t^{2m/(m+2)} D(t).
$$
给定 $0<\eta<1$，可固定 $m$ 使 $2m/(m+2)>1+\eta$，于是得到 (1) 的矩界。这里只能取严格小于二阶的矩。利用 $|e^{-x}-1+x|\le C_\eta x^{1+\eta}$ 于 $x\ge0$，对原概率谱作一阶展开再取对数，得到
$$
     \left|\frac{g_{R,b}(t)-g_{R,b}(0)}{t}
             -\left(u_{R,b}-\int p\,d\nu_{R,b}(p)\right)\right|
                                  \le C_\eta t^\eta .               \tag{5}
$$

## 取极限

固定有限 $b$，由 (5) 可在[圆变分 (1)](round.md)取极限，$g'(0+)$ 是连续函数，因为固定 $t>0$ 的差商关于 $R$ 连续且 (5) 一致。因此分布导数给真正的连续一阶导数。送 $b\to\infty$，$f_b,g_{R,b}(t)$ 在 $R$ 正紧集上一致收敛，见[正核稿](stadium.md)的切口逼近。再用 (5)，$g'(0+)$ 一致收敛，得到硬场同式。对切线的连续性也按固定差商的连续性及 (5)。这样排除了只在 $b\to\infty$ 的谱高能尾中出现的额外一阶项。
