# 一枚确定符号的真面法向二次矩

采用[可积轨道权](weight.md)的前提与记号。使用 c4-05 在 2026-12-12 05:05 UTC 的[法向二次矩][sum]（当时未提交，SHA-256 前十二位为 `ba3f328df600`）、[镜奇消去 (1)][odd]、[伸缩通量 (4)、(6)][charge]、[一次矩 (1)、(3)][first] 以及 c4-03 的[双通量 (1)–(2)][pair]及其上游候选输入。下文不假定已知每枚切线有尺度律。

## 结论

令 $f,g$ 为实光滑紧支面权，支撑相距正。$C_X(f,g)$ 为给定真平面 $\xi$ 后两枚法向应力通量的条件协方差在高度降至零时的二次极限。定义
$$
  H_X(t;f,g)=\left\langle C_X(f,g),
             E\left[\int \tfrac{|x|^2}{2}T_{33}(x,t)\,d^2x
                                              \biggm|\xi\right]\right\rangle .
$$
右端二次权按[一次矩稿][first]在配对后撤去径向截断。若 C 失败，可在非尺度开集上选[轨道权稿 (1)](weight.md)的同一个正 Radon 测度 $\mu$，使
$$
 \boxed{\displaystyle
    \int\!\int_0^\infty H_X(t;f,g)\,dt\,d\mu(X)
        =-\frac1{12}\iint\frac{f(y)g(z)}{|y-z|^4}\,d^2y\,d^2z .}   \tag{1}
$$
左边绝对可积。因而对任意两枚分离的非负非零面权，必须存在一条实际切线和一段正高度使 $H_X(t;f,g)<0$。即使每个伸缩不变概率都集中在尺度不动点集，该结论仍适用。这里 $H_X$ 的两个法向槽来自**同一张真面**，第三个槽在正高度。

在[法向二次矩稿][sum]的记号下，本页证明更精确的
$$
        \int S_X(d)\,d\mu(X)=-\frac{1}{6d^4}\qquad
                         \text{对几乎处处的 }d>0 .               \tag{2}
$$
已有的长对数区间 $O(1)$ 余项在本页没有被对 $\mu$ 积分。那样做会遇到总质量无穷的情形。

## 联合可积的两尺度核

记 $F_t^x$ 为 $(x,t)$ 的应力迹的壳代表，$Q_F(y,z)$ 采用[伸缩通量稿][charge]的定义，即
$$
  E[C_X(f,g)u_F]=\iint f(y)g(z)Q_F(y,z)\,d^2y\,d^2z,
                   \qquad u_F=E[F\mid\xi].
$$
对 $d=|y-z|$，令 $B_X(t,d)=\int Q_{F_t^x}(y,z)\,d^2x$，用平移及平面正交不变性。在任一固定分离紧片上可先对 $y,z$ 作可数光滑卷积，再用 Lebesgue 微分取密度，因而可以逐标量配对定义联合可测版本。给定固定的 $t,x$，可选用[权稿 (3)](weight.md)的迹代表，其上确界为 $O(t^{-3}D(\sigma_{\log t}X))$。将该因子在运用[镜奇消去 (1)][odd]之前提出，按[二次矩 (3)][sum]逐档相加，就有
$$
  \int |Q_{F_t^x}(y,z)|\,d^2x
       \le C D(\sigma_{\log t}X)d^{-7}
          \begin{cases}
             (t/d)^{-5/2}, & t\le d,\\
             (t/d)^{-3-\epsilon}, & t>d .
          \end{cases}                                               \tag{3}
$$
所用镜奇上盖对归一为上确界一、支在固定小壳上的任意有界翻号偶读数统一。$D$ 为零时取零代表。绝对值先于 $x$ 积分，后于同一张面上的期望。由伸缩不变性及 $\int D\,d\mu<\infty$，(3) 右边对 $\mu$ 的积分仍满足去掉 $D$ 的同型上盖。特别地，在 $d\log t\, d\log d$ 下有
$$
    \int t^3 d^4 |B_X(t,d)|\,d\mu(X)
            \le C \min\{(t/d)^{1/2},(d/t)^\epsilon\}.
$$
任意一个对数变量限在有限区间，另一个均可取整轴。

## 对两个长度交换积分

写 $\overline B(t,d)=\int B_X(t,d)\,d\mu(X)$。三个应力点总量纲九，已在两个平面坐标积分，所以
$$
      B_{\sigma_{\log a}X}(t,d)=a^7 B_X(at,ad)\quad(a>0) .
$$
该式按每个固定倍率的几乎处处等式理解。故存在实可测 $K(u)$ 使 $\overline B(t,d)=d^{-7}K(t/d)$ 几乎处处成立。可在 $u=t/d$、$s=\log d$ 的坐标下，对有理 $s$ 平移取共同满测集，再用局部可积函数的平移连续性和测试卷积；此处无需在 $d=1$ 的零测截面直接取值。

由[伸缩通量 (6)][charge]及[二次矩稿交换式][sum]，有
$$
   \int_0^\infty d^3 B_X(t,d)\,dd
           =-2\int_t^\infty (r-t)r b_X(r)\,dr .
$$
由 (3)，左边可在 $t$ 的有限正紧区间上先对 $\mu$ 交换积分。右边由非负性和 $\int b_X(r)\,d\mu(X)=r^{-6}$ 得
$$
      t^{-3}\int_0^\infty u^2 K(u)\,du
       =-2\int_t^\infty (r-t)r^{-5}\,dr
       =-\frac{1}{6t^3}.
$$
另一方面 $S_X(d)=\int_0^\infty t^2 B_X(t,d)\,dt$，故按 (3) 先对 $\mu$ 平均再取 $u=t/d$，得 $d^{-4}\int_0^\infty u^2 K(u)\,du$，即 (2)。

由[一次矩稿][first]的 $H_X''$ 公式及 $H_X,H_X'\to0$ 于无穷远，
$$
    H_X(t;f,g)=\iint f(y)g(z)\int_t^\infty
                      (s-t)B_X(s,|y-z|)\,ds\,d^2y\,d^2z .
$$
对 $t$ 积分只在绝对值上盖上多出 $s^2/2$，由 (3) 和两权分离，联合绝对可积。用 (2) 便得 (1)。

此处没有证明左端非负。尤其 $C_X(f,g)$ 中心化，不能从单个法向通量算子对非负面权的正性读取该符号。下一步可检验 $H$ 的全高度积分在第三槽的形变或预测重建中还有何限制。

[sum]: ../../../20261211-ising-c4-05/energy/sum.md
[odd]: ../../../20261211-ising-c4-05/energy/cancellation.md
[charge]: ../../../20261211-ising-c4-05/energy/trace.md
[first]: ../../../20261211-ising-c4-05/energy/moment.md
[pair]: ../../../20261211-ising-c4-03-even-channel/plane/pair.md
