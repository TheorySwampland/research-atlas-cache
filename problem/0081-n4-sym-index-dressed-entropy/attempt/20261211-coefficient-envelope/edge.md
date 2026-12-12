# 一电荷无上限的薄层估计

2026-12-12 UTC，端 `atlas-81`。用 [分拆边界](rim.md) 在一个电势单位圆上提取完整物理系数。该做法允许一个电荷任意大，费用改由两个角权的较大者承担。与 [第一参数单位根估计](macdonald.md) 合并可得
\[
 \boxed{\quad
      s_+(a,b,z,d)\le 2\pi\sqrt{az}
           + C z\left(1+\log\frac{\min(b,a+d)}{z}\right),
 \qquad b\ge a\ge z>0,\quad d\ge0 .\quad}                       \tag{1}
\]
$C$ 为绝对常数。可交换三电荷、再交换两角以处理其它方向。特别在 $a/z,d/z$ 有界时，右侧为 $O(z)$，即使 $b$ 没有上限。这是原窗口的上率结论，没有得到下界。

## 单位圆上的有限分拆

用 $(t,u,w;p,q)$，$w=pq/(tu)$，提取 $p^P q^Q$，令 $D=P+Q$。在原窗口中四个独立次数依次为 $A=a_1-a_3,\ B=a_2-a_3,\ P=a_3+a_4,\ Q=a_3$，满足
\[
        (A,B,P,Q)/N^2=(a-z,b-z,z+d,z)+O(\epsilon).
\]
以下只需 $D=O(N^2)$，其常数可以依赖固定的目标点和窗口。

在 [分拆边界 (3)](rim.md) 中乘上 $(u;u)_N$，只暂时清除一条标量轴。固定 $|t|=e^{-\beta}$，$0<\beta\le1$。取 $|u|=1$。这一步不是在原积分上直接过根求值。对每个 $p^P q^Q$，原指标在 $t,u$ 变量上的 $\operatorname{PE}$ 展开只有双电势的零阶背景和有限 Laurent 插入。以 $u$ 为 Hall–Littlewood 参数，以 $t$ 展开 Cauchy 核；由 [局部估计 (5)–(6)](local.md)，乘 $(u;u)_N$ 后可延拓到该圈，且原点负次有限。也可直接用 (3) 的有限有理表达。具体地，$a_\lambda$ 是 $(u,t^{-1})$ 参数的稳定 Macdonald 代入对角系数。在 $|u|=1$ 上将参数同时倒易到 $(u^{-1},t)$，这个首一基及逆变基都正则，见 [第一参数单位根的三角证明](macdonald.md)。$|\lambda|\le D$，故只需有限多项。两种表达在一般点的相等性由 [分拆边界 (3)](rim.md) 给出。

在这条圈上有一致估计
\[
 \sup_{|\lambda|\le D}
       |(u;u)_N h_N[\mathcal B_\lambda]|
             \le \exp(O_\beta(N\log(2+D+N))) .                  \tag{2}
\]
设 $\ell(\lambda)=h,\ \lambda_1=k$。两条无穷尾分别从 $(h+1,0)$ 和 $(0,k+1)$ 开始，其余有限边界的长度至多 $h+k+1$。选取尾次数 $i,j$，则两条的系数为 $t^{(h+1)i}/(t;t)_i$、$u^{(k+1)j}/(u;u)_j$。第一项模长有只依赖 $\beta$ 的上界，后者乘 $(u;u)_N$ 后模长至多 $2^N$。其余字母模长至多一，完全对称函数直接按长度计数，得到 (2)。这还说明了根上取值所需的准确有限乘子。

## 按一个角权分离代入

沿用 [分拆边界 (1)](rim.md)，记 $v=u^{-1}$。在 $|u|=1$ 用同时倒易后的参数 $(v,t)$。记
\[
        g_m=p^m+d_m,\qquad
        d_m=\frac{(1-p^m)(q^m-w^m)}{1-w^m}.
\]
若 $\mathcal D$ 为对称函数次数算子，$M_m$ 为乘幂和，$\partial_m=\partial/\partial\mathfrak p_m$，则
\[
       \mathcal A_g=\sum_{\mathbf n}
           \left(\prod_m\frac{d_m^{n_m}}{n_m!}\right)
         \left(\prod_m M_m^{n_m}\right)
                p^{\mathcal D}\left(\prod_m\partial_m^{n_m}\right).
                                                                    \tag{3}
\]
对每个幂和单项式用二项式定理即得。固定 $|\lambda|=s\le D$，记 $k=\sum n_m,\ H=\sum m n_m$。只用 $H\le Q$，且 $H\le s$。在稳定范数归一化的双线性坐标中，
\[
     \partial_m=\frac{1-t^m}{m(1-v^m)} M_m^{\rm tr},
\]
其中 $\rm tr$ 表示矩阵转置。取一般的 $v$，再用 [Macdonald 算子界 (1)](macdonald.md) 及连续性，可得 (3) 里每项在 $\lambda$ 上的对角元模长不超过
\[
  |p|^{s-H}
      \prod_m\frac{1}{n_m!}
          \left(\frac{2K_\beta^{2m}\,s\, |d_m|}{m}\right)^{n_m}.
                                                                    \tag{4}
\]
这里下降各步和返回各步的最高次数都不超过 $s$，故使用同一 $s$ 即可。两次平方根消失已完整抵消 $1-v^m$，可在 $v$ 的单位根处用对角项的有理正则性取极限。$s=0$ 时只有空插入。

取 $|p|\le1$，$|q|\le e^{-\beta}/2$，则 $|d_m|\le8 e^{m\beta}|q|^m$。因 (3) 在给定 $q^Q$ 后只含非负 $p$ 幂，可以直接令 $|p|=1$，不需保留 $P$ 的指数费用。对 $Q\ge1$ 取
\[
       |q|= e^{-\beta} Q/(64 K_\beta^2 D),\qquad K_\beta\ge1.
\]
按 (4) 指数求和后对数至多 $C Q$。$c=\prod(1-g_m)=(p;p)_\infty(q;q)_\infty/(w;w)_\infty$ 中的 $(p;p)_\infty$ 先提出，前 $P$ 次按整数不同部件分拆数取绝对和，费用 $\exp(O(\sqrt{P+1}))$。其余因子与 $SU(N)$ 的平凡表示扣除在此处须单独处理，因为原字母另有 $1-p^m$ 的分母。对后者先在上述 $q$ 圈及 $|p|=e^{-\eta}$，$\eta>0$ 固定时用绝对乘积范数，费用只依赖 $\eta,\beta$，且对所取 $q$ 半径一致。$u$ 虽在单位圆上，原平凡表示扣除中无 $1-u^m$ 的分母，但有裸单项式 $u$ 的因子，应先提出 $1-u$。其余所有基本单项式的模长一致小于一。由此可在 $|p|=e^{-\eta}$ 同时完成全部提取，然后在秩极限之后令 $\eta\downarrow0$。

## 取回原窗口

由分拆数估计，$|\lambda|\le D$ 只花 $\exp(O(\sqrt{D+1}))$，故在 $D=O(N^2)$ 时这和 (2) 的费用都在次指数内。$u$ 轴清除乘子按 $(u;u)_N^{-1}$ 的分拆展开恢复。因负 $u$ 次数至多 $\min(P,Q)$，提取 $b-z$ 对应的次数只需 $O(N^2)$ 个分拆次数，其常数可依赖固定 $b$。费用仍是次指数。$t$ 的费用为 $\beta(a-z)$，按上述 $q$ 圈所需费用为 $z(\beta+\log(64 K_\beta^2)+\log((2z+d)/z))$，另有 $O(z)$ 和 $\eta(z+d)$。先取全秩上极限，再缩窗，再令 $\eta\downarrow0$。由 $K_\beta$ 的显式指数部分得
\[
 s_+\le\beta a+z\left(\frac{\pi^2}{\beta}
              +C'(1+\log(1/\beta))+\log\frac{2z+d}{z}\right).
\]
选 $\beta=\min(1,\pi\sqrt{z/a})$，与 [Macdonald (8)](macdonald.md) 取较小值即为 (1)。

式 (1) 对固定 $a$ 及 $d$ 只随 $1/z$ 多项式增长的情形给出 $2\pi\sqrt{az}+o(\sqrt z)$，对 $b$ 不作增长限制。当 $b,d$ 同时任意增大时误差仍可变大，且 $a,d$ 同阶时 [两半径上界](pieri.md) 对首项更好。
