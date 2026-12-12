# 奇异位置概率与薄剖面下的双楔结论

ising-03，Lacia。2026-12-12 UTC，条件证明。用 08 [位置纯奇异 (1)](../../20261211-ising-c4-08-even-spectrum/normal/singular.md)、[有界剖面楔 (1)](../../20261211-ising-c4-08-even-spectrum/cut.md)、[代数半侧包含 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)，02 [逐切线剖面 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/ward.md)，07 [固定变换强收敛](../../20261211-ising-c4-07-radial-comparison/massless/fiber.md#强收敛下的固定变换)及全部候选前提。前三稿本机 Git blob 前缀为 0624f7c8、69f0723d、8209a5e5。下述办法直接用对楔与几何。对[两楔交叉配对 (1)](channel.md)而言，不必先过剪切及正映射。这里不使用 08 由纯奇异性再推出的五分之六阶消项。

## 逐切线、全部强收敛目标

取任一实际磁切线 $X$。在固定右楔 $W=\{u<0<v\}$ 和对楔中取任意有界 $A,A'$，满足
\[
                       A\Omega=A'\Omega=x .
\]
只要求在 $x$ 的内部位置概率谱分布下 $p\perp dy$ 几乎处处，包括 08 纯奇异稿适用的翻号偶扇区，真空部分不受限制。没有要求整个空间满足此假设。

取 $P_j\to\infty$，实数 $B_j>0$，令
\[
     A_j=P_j^2/B_j,\qquad A_j\to\infty,\qquad
       \liminf_j P_j B_j>0,\qquad
       Y_j=\sigma_{-\log P_j}X\longrightarrow Y .
\]
$A_j$ 只表坐标倍率。用 $U_j:\mathcal H_{Y_j}\to\mathcal H_X$ 将
\[
              (u',v',y')=(A_j u,B_j v,P_j y)
\]
换回原单位。它是单位换算与推进的复合，保两楔。对**任意**在 07 意义下强收敛 $w_j\to w$ 的目标向量，
\[
        \boxed{\quad \|(A-A')U_j w_j\|\longrightarrow0 .\quad}         \tag{1}
\]
目标没有翻号限制。横向中心也可任意移动，即在 $U_j$ 后面另作原单位下任意横移 $c_j$，无需其收敛。若 $P_j B_j\to\infty$，则对 $x$ 无须纯奇异性。为避免记号过多，下文把横移包含在 $U_j$ 中，$y'=P_j(y-c_j)$。

临界选取是 $A_j=P_j^3$、$B_j=P_j^{-1}$。例如 (1) 适用于每个固定时空窗在 $Y_j$ 的应力真空波，按[跨切线应力 (2)](channel.md#跨切线的应力向量)。若只测这种固定测试，不用预选 $Y_j$ 收敛，因反设可抽取一条收敛子列。逐切线的常数或趋零速度在本稿没有作一致断言。

## 薄剖面

给定固定非负 $\theta\in C_c^\infty(\mathbb R)$，在原单位设
\[
        g_j(y)=B_j^{-1}\theta(P_j(y-c_j)).
\]
在完整位置的交换谱表示中，$H_g=b\int g(Y_0+s)p(ds)$，$Y_0$ 为横向质心，$b$ 为第二光向动量。$b>0$ 部分的底空间是 $db\,dY_0/b$ 乘内部空间。$b=0$ 上 $H_g=0$。则
\[
              \boxed{\quad\|(e^{iH_{g_j}}-1)x\|\longrightarrow0 .\quad} \tag{2}
\]
先看 $c_j=0$。设 $\operatorname{supp}\theta\subset[-L,L]$，则给定 $p$ 后，Lebesgue 几乎处处的 $Y_0$ 有
\[
       P_j\,p([-Y_0-L/P_j,-Y_0+L/P_j])\longrightarrow0 .
\]
这来自奇异部分的 Lebesgue 微分定理。$x$ 的联合谱分布可按内部谱先分解，给定内部谱后两个外变量的律对 $db\,dY_0/b$ 绝对连续。故 $b\int g_j(Y_0+s)p(ds)$ 在该分布下趋零。对指数用有界收敛即可。若 $P_jB_j\to\infty$，也可允许上述极限为 $2L$ 乘有限的绝对连续密度。

给出任意移动中心时的证明。对固定的 $p,b$，
\[
       d_j(z)=\min\left(2,\frac{b\|\theta\|_\infty}{B_j}
                    p([-z-L/P_j,-z+L/P_j])\right)
\]
在任意有界区间的二次积分趋零，且一致有界。区间 $|z|>R$ 上平方积分至多
\[
             \frac{4L b\|\theta\|_\infty}{P_j B_j}
                                   p(\{|s|>R-L/P_j\}) .
\]
故 $d_j$ 在全轴二次趋零，平移后仍然如此。对 $Y_0$ 的任意给定一次可积密度先截上界，即得 $d_j(Y_0-c_j)$ 的相应平方均值趋零。再对 $p,b$ 积分，用上界四，证 (2)。

## 把一枚紧集放在变形楔的类空补

固定新单位的一枚紧集 $K$。取固定 $h>0$ 使 $K$ 中 $u'+h>1$，再取 $\theta\ge0$ 紧支光滑，满足
\[
          v'-\frac{(y'-z')^2}{2(u'+h)}
                    <\theta(z') \qquad ((u',v',y')\in K,\ z'\in\mathbb R).
                                                                    \tag{3}
\]
可以先取大区间使左边在外部严格为负，再在区间上用足够高的平台。以 $\tau_j$ 表原单位 $u$ 方向的平移 $-h/A_j$，设
\[
                 V_j=\tau_j e^{iH_{g_j}},\qquad
                 \widetilde A_j=V_j A V_j^* .
\]
由 08 的代数半侧包含与 02 的单纤维实现，$\widetilde A_j$ 属于 $W_{g_j}$ 沿 $u$ 平移 $-h/A_j$ 后的局域代数。这里使用**代数**等式 $\operatorname{Ad}(e^{iH_g})\mathcal W(W)=\mathcal M(W_g)$，仅有真空实空间等式不够。在一枚指定切线上，按 08 的代数证明直接用物理楔模群及该切线的半侧包含即可，不需平均尺度律。

将此开区改到新单位，由 $A_j B_j=P_j^2$，恰是 $W_\theta$ 沿 $u'$ 平移 $-h$。若有因果曲线从它到 $K$，必须与 $u'=-h$ 相交，在横坐标 $z'$ 的交点其 $v'$ 坐标至少为 $\theta(z')$，又至多为 (3) 的左端，矛盾。从 $K$ 回到该区的未来曲线由 $u'$ 次序直接排除。因此若 $C_j$ 属于 $Y_j$ 中在 $K$ 内的有限多个有界局域算子生成的代数，
\[
                [\widetilde A_j,U_j C_j U_j^*]=0 .
\]
同时 $\widetilde A_j\Omega=V_j x\to x$，这是 (2) 与小平移的强连续性。

## 两侧分别逼近

取固定 $\epsilon>0$。在 $Y$ 中用右楔内的有限磁指数酉乘积的有限线性组合 $C$，使 $\|C\Omega_Y-w\|<\epsilon$。在左楔取另一份 $D$ 使 $\|D\Omega_Y-w\|<\epsilon$。各自可放入有限个紧含于对应楔的小菱形，按楔循环性与局域生成即可。两份范数上盖可以任意依赖此次逼近。用同一组时刻和测试在 $Y_j$ 中取 $C_j,D_j$。它们范数维持固定上盖，且在真空上的两份向量分别强收敛。对 $C$ 所需紧集取 (3) 的 $K$。记 $\widehat C_j=U_j C_j U_j^*$、$\widehat D_j=U_j D_j U_j^*$。

$\widehat D_j$ 与 $A$ 对易，也与 $\widetilde A_j$ 对易，因 $g_j\ge0$ 且平移后的变形楔仍在 $W$ 内。$\widehat C_j$ 与 $A'$ 对易，并与 $\widetilde A_j$ 对易。于是
\[
 \begin{aligned}
  \|(A-A')\widehat C_j\Omega\|
     &=\|[A,\widehat C_j]\Omega\|\\
     &\le 2\|A\|\|(\widehat C_j-\widehat D_j)\Omega\|
       +(\|\widehat C_j\|+\|\widehat D_j\|)\|(1-V_j)x\| .
 \end{aligned}                                                       \tag{4}
\]
先送 $j\to\infty$，再送 $\epsilon\downarrow0$，证 (1)。这里完全没有对变化的 $C_j\Omega$ 使用 (2) 的强收敛，也不要求两个逼近算子在真空上精确相同。

## 更低动量的明确条件

若 $P_j B_j\to0$，对固定横向中心零，在 $x$ 的谱概率下只需对每个固定 $L$ 有
\[
        B_j^{-1}p([-Y_0-L/P_j,-Y_0+L/P_j])\longrightarrow0
                                    \quad\text{依概率}                \tag{5}
\]
便仍有 (1)，证明用 (2) 的有界性。这一版还允许依 $x$ 另选 $B_j$。例如在纯奇异性下可取某个 $l(P)\uparrow\infty$ 任意地慢到使
$B=P^{-1}/l(P)$ 满足 (5)，对可数个固定输入共用。具体对每个整数 $n$，只检验前 $n$ 个向量、$L=n$，使 $P$ 大于某个门槛时 $P p([-Y_0-n/P,-Y_0+n/P])>n^{-2}$ 的概率均低于 $1/n$，再在相邻门槛间取 $l(P)=n$。因此能在所有充分大 $P$ 同时越过临界倍率，尚无固定正幂。若要保留移动中心一致性，还可对 $B=P^{-1}$ 时的 (2) 按同样门槛做对角选择，用 $\min(2,na)\le n\min(2,a)$ 处理非负实数 $a$。

本页没有证明 (5) 对某个 $B=P^{-1-\eta}$、$\eta>0$ 成立。尤其尚未得到所有实际切线之间的伸缩比较。
