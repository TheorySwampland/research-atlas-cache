# 跨过四阶矩与时间输运的二阶导数

端名 `atlas-98`，Lacia，2026-12-11。新纸面推导，待独立复核。通过低动量部分的一次窄带估计，证明物理时间输运在实谱参数上有二阶均方导数。它给出一个有限方差的向量面积增量，进而将 [实标记](marked.md) 式 (10) 的下界升级为带面积项的等式。尚未识别题定剖面。

## 结论

取 $\theta=1/72000$。用 [实谱输运](holonomy.md) 中的 $Q(x,t),M(x,t;u),U(x,t)$，其中 $u$ 为实倒数谱参数，$\tau(X)=-i X\cdot\sigma/2$。有
\[
 \boxed{\begin{aligned}
 \|Q(x,t)\|_q&\le C_q\big(|x|^{1/2}+|t|^{1/3}\big),
                 &&1\le q<4+2\theta ,\\
 u&\longmapsto M(x,t;u)\in C^{2,\eta}_{\rm loc}(\mathbb R;L^2),
                 &&\eta=\theta/4 .
 \end{aligned}}
 \tag{1}
\]
第二行表示映射属于相应空间，导数按矩阵概率 $L^2$ 范数取，估计在 $(x,t)$ 的紧集上一致。第一行还给出 $Q$ 的时空联合连续版本。下面的空间平均思路来自同轮复核子代理以二阶谱恢复任意 $q<4$ 的论证。此处将空间平均本身也作布朗近似，以取得严格超过四的幂次。

## 窄带平均

令 $\rho\ge0$ 光滑紧支于 $(1,2)$，$\int\rho=1$。用空间平移 $T_r$ 写
\[
 S_L=\int\rho_L(r)T_r\,dr,\quad \rho_L(r)=L^{-1}\rho(r/L),
 \qquad W_L=\int\rho_L(r)Q(r,0)\,dr,\qquad L\ge1 .
\]
增量可加性给
\[
 Q(x,t)=S_L Q(x,t)+(I-U(x,t))W_L .
 \tag{2}
\]
取 $h=L^{-1}$，令 $I_h=I_h(x,t)$ 是 [实谱输运](holonomy.md) 式 (7) 的词
$(0,x),(-h/2,t/(2h)),(h/2,-t/(2h))$，$g_v$ 是该文的实 Möbius 变换，也作用于每段长度。对 $(x,t,v)$ 的任一紧集，有
\[
 \boxed{\displaystyle
 \|S_L(Q(x+2vt,t)-Q_{g_v I_h})\|_2
      \le C L^{-(1+\theta)/2}}
 \tag{3}
\]
对充分大 $L$ 成立。

确实，用 [双向重构](wiener.md) 式 (12)–(13) 等距表示，$S_L$ 是乘以 $\widehat\rho(-Lp_0)$。两个增量的差是两个指数的差，其中共同相位 $e^{ixp_0}$ 不影响范数。[平滑向量](smoothed-frame.md) 式 (3) 给出在每个 $|p_0-c|\le h$ 上，差的平方积分至多 $C(1+|c|)^2 h^{1+\theta}$。该式时间一的证明适用于紧集上的 $t,v$。变换后的两个快度仍在 $[-h,h]$，各系数误差的常数只需依赖该紧集，再用 $|e^{itd}-1|\le (2+|t|)\min(1,|d|)$ 于实相位差。对 $c=2jh$、$j\in\mathbb Z$ 以 $\widehat\rho$ 的快速衰减求和即得 (3)。

## 高阶矩与连续性

固定 $x=0$、$|t|\le1$，取 $v=0$。按 (2)–(3)，$Q(0,t)$ 是
\[
 Z_L=S_L Q_{I_h}+(I-U(0,t))W_L
 \tag{4}
\]
加一个 $L^2$ 范数至多 $CL^{-(1+\theta)/2}$ 的误差。对任意 $q\ge2$，$\|Z_L\|_q\le C\sqrt{qL}$。事实上 $Q_{I_h}$ 是有限个长度至多 $L$ 的布朗增量分别施以保测变换再相加，负长度按逆位移处理。$S_L$ 由 Minkowski 不增范数，$W_L$ 同理。也可对每个分量用高斯指数矩和 Jensen，得到
$\Pr\{|Z_L|>R\}\le C e^{-c R^2/L}$。这里没有使用不同时刻的联合高斯性。

取 $R$ 充分大，$L=R^2/(K\log R)$，$K$ 为充分大的固定常数。由 (3) 和 Markov 不等式，
\[
 \Pr\{|Q(0,t)|>R\}\le C R^{-4-2\theta}(\log R)^{1+\theta}
       \quad(|t|\le1) .
 \tag{5}
\]
这给所需的矩。为核对时间齐次性，在单侧切口将 $n_z$ 换成 $n_{cz}$，$c>0$。由 [射影公式](projective.md) 和 [双向重构](wiener.md) 式 (1)–(4)，此保测变换把 $Q_I$ 换成 $c^{-1}Q_{c I}$，实点段 $(d,s)$ 对应 $(cd,c^2s)$，删点与位移也按此共轭。它把单侧 $W([0,r])$ 换成 $c^{-1} W([0,c^2r])$，从而用双侧布朗缩放延拓，位移关系由平移的共轭推广到双侧。于是 $I_h(x,t)$ 变成 $I_{ch}(c^2x,c^3t)$，按 [实谱输运](holonomy.md) 式 (7) 取极限得到
\[
 Q(c^2x,c^3t)\ \stackrel{\rm law}= c Q(x,t) .
\]
由此及空间增量高斯性证明 (1) 第一行。

为验证联合连续性，先令 $Q_t=Q(0,t)$。由平稳增量和 (1)，$Q_t$ 满足一维 Kolmogorov 连续性条件。剩下 $X(x,t)=\mathcal T_t W([0,x])$，由可加性
\[
 X(x,t+b)-X(x,t)=\mathcal T_t(T_x-I)Q_b .
\]
其 $L^4$ 范数至多 $C|b|^{1/3}$，在紧空间区间上 $L^{64}$ 范数一致有界，因为每项单独高斯。插值给 $L^{16}$ 范数至多 $C|b|^{1/15}$。为使用严格的各向异性连续性判据，可将 $64$ 提至 $256$，使幂次变成 $5/63$，大于 $1/14$。空间的 $L^{16}$ 增量界为 $C|x-y|^{1/2}$。在一个固定紧矩形中取空间网宽 $2^{-2n}$，时间网宽 $2^{-\lceil 63n/5\rceil}$。每条相邻边的 $16$ 阶矩是 $O(2^{-16n})$，边数为 $O(2^{(2+63/5)n})$。由 Markov 和 Borel–Cantelli，几乎处处在充分细层所有相邻边的增量都不超过 $2^{-\epsilon n}$，其中 $\epsilon>0$ 足够小。嵌套网相邻层的细分数有固定上界，故有连续版本。由 $Q(x,t)=Q_t+X(x,t)$ 即得结论。

## 在实谱区间上比较两个矩阵方程

以下固定 $(x,t)$，在 $u$ 的任一固定紧区间上工作。令
\[
 M(u)=M(x,t;u),\quad Y(u)=Q(x-2ut,t),\quad B_u=B_u^\circ ,
 \qquad H_L(u)=\tau(B_u W_L).
\]
由 (2) 在 $(x-2ut,t)$ 处的等式，施 $B_u$，再用 [实谱输运](holonomy.md) 式 (3)、(8)、(9)，得
\[
 \begin{aligned}
 M'(u)&=A_L(u)M(u)+M(u)C_L(u)+E_L(u),\\
 C_L(u)&=-U(x,t)H_L(u),\\
 A_L(u)&=H_L(u)+\int\rho_L(r)M_r(u)
                    T_r\big[M_{I_h}'(u)M_{I_h}(u)^{-1}\big] M_r(u)^{-1}\,dr,\\
 E_L(u)&=\tau\big(B_u S_L(Y(u)-Q_{g_{-u} I_h})\big) M(u).
 \end{aligned}
 \tag{6}
\]
其中 $M_r$ 是纯空间段，$M_{I_h}$ 是有限词的输运。确实 $B_u U(x-2ut,t) W_L$ 给出共同转动 $\operatorname{Ad} M(u)$，右乘 $M(u)$ 后得到 $-M(u)U(x,t)H_L(u)$ 一项。另一方面在平均中 $B_u T_r$ 产生共同转动 $\operatorname{Ad} M_r(u)$，而 $B_u Q_{g_{-u}I_h}$ 的矩阵形式恰为 [实谱输运](holonomy.md) 式 (6) 的对数导数。因此右端主系数均为反 Hermite 矩阵。由 (3)，有
\[
 \sup_u\|E_L(u)\|_2\le C L^{-(1+\theta)/2}.
 \tag{7}
\]

对任意固定整数 $j\ge0$ 和有限 $q\ge2$，有
\[
 \sup_u\big(\|A_L^{(j)}(u)\|_q+\|C_L^{(j)}(u)\|_q\big)
     \le C_{j,q} L^{(j+1)/2}.
 \tag{8}
\]
说明这里的长段布朗估计。对长度至多 $CL$ 的布朗矩阵，参数为 $z=u/(1-du)$，其中 $d=0$ 或 $d=\pm h/2$。在固定实 $u_0$ 附近将矩阵右乘其实值解在 $u_0$ 的逆。所得相对矩阵满足用同一驱动经 $u_0$ 解的伴随正交变换所得的布朗方程，系数参数变为 $z-z(u_0)$。这就是 [实谱输运](holonomy.md) 中证明 (3) 用的 Stratonovich 乘积公式，按矩阵解析延拓也适用于复数 $z$。在 $|u-u_0|\le c L^{-1/2}$ 内有 $|z-z(u_0)|\le C L^{-1/2}$。时间缩到单位长度后由线性 Itô 方程的矩界及 Cauchy 估计，第 $j$ 阶导数在 $u_0$ 的 $L^q$ 范数至多 $C_{j,q} L^{j/2}$。负段可用位移逆和矩阵逆，行列式一使矩阵逆的元素仍是元素的线性组合。有限词中保测位移不依赖 $u$，相乘用 Hölder 仍有同一界。$H_L$ 是纯空间段右对数导数的平均，$A_L$ 的其余各项也只多一个导数。由 Minkowski 即得 (8)。证明同时给出系数在任意有限阶概率范数下的连续导数，或在紧实区间取逐样本光滑版本。

## 二阶均方导数

任取起点 $u_0$，令 $M_L$ 在此点与 $M$ 相同，解
\[
 M_L'=A_L M_L+ M_L C_L .
\]
它是酉矩阵，左右两侧的演化均保 Frobenius 范数。由 (6)–(7) 的变常数公式以及 (8) 逐次微分，
\[
 \|M(u)-M_L(u)\|_2\le C |u-u_0|L^{-(1+\theta)/2},
 \qquad
 \sup_u\|M_L^{(n)}(u)\|_2\le C_n L^{n/2}.
 \tag{9}
\]
第二式可直接将第 $n$ 阶导数展开为若干 $A_L^{(j)}$ 与 $C_L^{(j)}$ 在 $M_L$ 两侧的乘积，每项所有 $j+1$ 的和为 $n$。这样不会要求起点矩阵有任何谱导数。

令 $\Delta_b$ 为 $u$ 方向向前差分。取任意足够大的固定整数 $n$，对 $u_0$ 到 $u_0+nb$ 之间的短区间使用 (9)，得
\[
 \|\Delta_b^n M(u_0)\|_2
 \le C_n\big(|b| L^{-(1+\theta)/2}+(|b|\sqrt L)^n\big).
\]
取 $\sqrt L=|b|^{-1+\theta/4}$，第一项的幂次为
$1+(1-\theta/4)(1+\theta)>2+\theta/2$，选 $n\theta/4>2+\theta/2$ 即得 $O(|b|^{2+\theta/2})$。这里先固定 $n$，常数可依赖 $n$。

给出由高阶差分降阶的细节。用 $\Delta_{2b}^j=\Delta_b^j(2+\Delta_b)^j$，有
\[
 \|\Delta_b^j M\|_2\le2^{-j}\|\Delta_{2b}^j M\|_2+
 C_j\max_{0\le l<j}\|\Delta_b^{j+1}M(\cdot+lb)\|_2.
\]
在略扩大的紧区间逐层使用，至步长达到某个固定小数即停。因 $j>2+\theta/2$ 时几何和收敛，从 $n$ 一直降到 $3$ 仍有同一幂次。于是 $b^{-2}\Delta_b^2 M$ 与 $(2b)^{-2}\Delta_{2b}^2 M$ 的差为 $O(|b|^{\theta/2})$。沿二进步长有局部一致的 $L^2$ 极限，按分布必为 $M''$，所以 $M$ 有连续二阶均方导数。对任意起始步长作同样的望远镜，均有
$\|b^{-2}\Delta_b^2 M-M''\|_2\le C|b|^{\theta/2}$。相邻两个差商的差也由三阶差分给同一界，故二阶导数甚至局部 $\theta/2$ 阶 Hölder。以上在 $(x,t)$ 紧集上一致，证明 (1)。

## 面积增量

定义实三维向量 $A(x,t)$，使得
\[
 \tau(A(x,t))=\partial_u^2 M(x,t;0)-\tau(Q(x,t))^2 .
 \tag{10}
\]
它属于 $L^2$。右端是 $M'M^{-1}$ 在零点的导数，因而为反 Hermite 无迹矩阵。这里的乘法求导可用 (1) 的 $q>4$ 及 [实谱输运](holonomy.md) 式 (8)，后者给 $M'$ 在任一紧实区间有一致的 $L^q$ 界，又连续于 $L^2$，故连续于 $L^4$。当 $t=0,x>0$，(10) 是
$\int_0^x W([0,r])\times dW(r)$，由空间 Stratonovich 乘积的二阶项直接得到。

写 $X=(x,t),\,Y=(y,s)$，有
\[
 \boxed{\begin{aligned}
 A(X+Y)&=A(X)+U(X)A(Y)+Q(X)\times U(X)Q(Y),\\
 \partial_u\big(M'(u)M(u)^{-1}\big)
    &=\tau(B_u^\circ A(x-2ut,t)),\\
 \|A(x,t)\|_2&\le C\big(|x|+|t|^{2/3}\big).
 \end{aligned}}
 \tag{11}
\]
第一式将 [实谱输运](holonomy.md) 式 (9) 的乘积微分两次，用 $[\tau(a),\tau(b)]=\tau(a\times b)$。第二式在该文式 (9) 最后一行中固定变换参数 $u$，对原矩阵参数在零处求二阶导数并扣去一阶项的平方。第三式用上述布朗缩放，它将 $M(x,t;u)$ 换为 $M(c^2 x,c^3t;u/c)$，可在该文式 (8) 中用 $B_u^\circ$ 的空间定义验证。因此 $A(c^2 x,c^3t)$ 与 $c^2 A(x,t)$ 同分布，再用紧集上的 (1) 和 (10)。由第一式与 $Q$ 的四阶矩还得到 $A$ 在时空参数上的 $L^2$ 连续性。

## 实标记的次项

沿用 [实标记](marked.md) 的 $\chi$ 和 $G(x)=\mathcal G(x,1)$。有
\[
 \boxed{\displaystyle
 \lim_{h\downarrow0}
  \frac{\chi(h^2x,h^3)-1+h^2G(x)}{h^4}
 =\frac{\mathbb E\big(|A(x,1)|^2+|Q(x,1)|^4\big)}{36}
       -\frac{f_*(x)}3 .}
 \tag{12}
\]
收敛在紧 $x$ 集上一致。

确实设 $O(u)=\operatorname{Ad} M(0,1;u)$，按该文用 $\frac13\mathbb E\operatorname{Tr}$ 归一矩阵内积。令 $J(a)b=a\times b$。将 (11) 中两种向量在 $(x,t)=(-2u,1)$ 取值并施 $B_u^\circ$，分别记为 $a_u,q_u$。有
\[
 O'=J(q_u) O,\qquad O''=(J(a_u)+J(q_u)^2)O,\qquad
 \|O'(u)\|_2^2=2G(-2u),\quad
 \|O''(u)\|_2^2=\tfrac23\mathbb E(|a_u|^2+|q_u|^4).
\]
第二导数连续，平方范数中两项因反对称和对称而正交。在中心 $u=-x/2$ 的长度 $h$ 区间 $I$ 上，
\[
 2(1-\chi(h^2x,h^3))
   =\left\|\int_I O'(s)ds\right\|_2^2
   =h\int_I\|O'(s)\|_2^2ds
    -\tfrac12\int_I\int_I\|O'(s)-O'(r)\|_2^2ds\,dr .
\]
第一项为 $2h^2G(x)+h^4 G''(x)/3+o(h^4)$，第二项为
$h^4\|O''(u)\|_2^2/12+o(h^4)$。代入 $G''=2 f_*$ 即得 (12)。这个等式仍同时含时间输运的高阶信息，尚未由二阶谱单独确定其右端。

## 全时空余项和联合尾的修正

本节按同轮复核建议给出余项。记 $R=|x|+|t|^{2/3}$、
\[
 C(x,t)=\frac{\mathbb E\big(|A(x,t)|^2+|Q(x,t)|^4\big)}{36}
              -\frac{t^2}6\,\partial_x^2\mathcal G(x,t).
\]
这里只在本文末节以 $C$ 记该系数，$t=0$ 时第二项取零。则 $C(c^2 x,c^3t)=c^4 C(x,t)$，$|C|\le C_0 R^2$。有全局估计
\[
 \boxed{\displaystyle
 \left|\chi(h^2x,h^3t)-1+h^2\mathcal G(x,t)-h^4 C(x,t)\right|
      \le C_0 (|h|\sqrt R)^{4+\theta/2}.}
 \tag{13}
\]

先在 $R=1$ 上证明。对 $O_X(u)=\operatorname{Ad} M(x,t;u)$，有与 (9) 及其降阶证明相同的估计，只需将比较解也换成 $\operatorname{Ad} M_L$。实轴上该映射对矩阵 Lipschitz，比较解的导数用乘积法则和 (8) 在各有限概率矩上求得，故二阶导数在 $L^2$ 下有一致 $\theta/2$ 阶 Hölder 界。取区间 $[-|h|/2,|h|/2]$，由 [实谱输运](holonomy.md) 式 (9) 和 [实标记](marked.md) 式 (2)，两端旋转的内积为 $\Phi_h(x+ht,t)=\chi(h^2x,h^3t)$。由 (11)，
$\|O_X'(u)\|_2^2=2\mathcal G(x-2ut,t)$，其关于 $u$ 的三阶导数绝对值有一致界。确实当 $t\ne0$ 时，
$\partial_x^3\mathcal G(x,t)=2|t|^{-4/3} f_*'(x/|t|^{2/3})$，
由 [频带积分](band.md) 式 (2) 可控，且参数微分另乘 $(-2t)^3$。$t=0$ 时函数为常数。现在 (12) 的第一项余量为 $O(|h|^5)$，第二项余量为 $O(|h|^{4+\theta/2})$。得到 $R=1, |h|\le1$ 下的 (13)。大 $h$ 直接用 $|\chi|\le1$。最后按齐次性得到任意 $R>0$，$R=0$ 显然成立。

由此可对 [实标记](marked.md) 式 (4) 中的居中变量 $(P,H+P)$ 作二阶依稀展开。取 $\varphi\in\mathcal S(\mathbb R^2)$ 在原点邻域为零，记 $\widehat\varphi$ 为负指数 Fourier 变换。则
\[
 \begin{aligned}
 \mathbb E\,\varphi(h^2P,h^3(H+P))
    &=2h^2\int\varphi(p_0,\Omega)d\mathfrak m\\
    &\quad+h^4\int\widehat\varphi(x,t) C(x,t)
                       \frac{dx\,dt}{(2\pi)^2}
         +O_\varphi(|h|^{4+\theta/2}).
 \end{aligned}
 \tag{14}
\]
这由 (13) 和 Fourier 反演直接得到，首项使用
$\mathcal G=2\int(1-\cos(xp_0+t\Omega))d\mathfrak m$。第二项只作为分布使用，未假设它是正测度。

最后，(9) 后的二阶差商余项及 $\|M\|_{\rm op}=1$ 还给出
$\Pr\{\|M''\|_{\rm F}>r\}\le C r^{-2-\theta/2}$ 在固定紧参数集上一致成立。取 $b=K r^{-1/2}$ 使差商逐样本至多 $r/2$，再对余项用二阶矩即可。因而 $A$ 在紧集上有全部 $q<2+\theta/2$ 阶正矩。
