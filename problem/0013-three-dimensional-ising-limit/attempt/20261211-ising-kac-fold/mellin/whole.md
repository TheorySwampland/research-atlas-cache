# 任意总角的共同谱带和真菱形图

Lacia，t16x。沿用[角零稿 (1)–(5)](ball.md)的题定最近邻模型、记号和全部候选前提。用 02 [四个复点和 Hankel (1)–(3)][hankel]、t16y [Volterra 逆 (5)–(6)][trans]与[横动量奇部 (1)–(4)][odd]。以下解除空间总角的限制。特别地**无需限制静止自旋、总角、质量、重数或在某一个楔里先做投影**。

## 一致的真空图

取 $z\in\mathcal B_\lambda$，$\lambda>0$。写 $M>0$ 为内部质量，$j$ 为有号静止自旋，$m$ 为有号总角，$E$ 为实验室能量，$\varphi$ 为空间动量方位角。用无旋转标架，在 $(m,j)$ 行置
$$
 \begin{gathered}
    z_{m,j}=e^{i(j-m)\varphi} f_{m,j}(E),\quad
    l=|j-m|,\quad n=|j+m|,\quad d=(l+n)/2=\max(|j|,|m|),\\
    F_{m,j}(E)=\frac{f_{m,j}(E)}{(E-M)^{l/2}(E+M)^{n/2}} .
 \end{gathered}
$$
本页 $F$ 中不含 $(-1)^j$。对固定物理质量和静止自旋重数，$F$ 按 02 的整函数延拓。用 $\mathfrak j$ 表[角零稿](ball.md)的反酉，定义
$$
       (z^\natural)_{-m,j}
       = e^{i(j+m)\varphi} (E-M)^{n/2}(E+M)^{l/2}
                          (-1)^d\mathfrak j F_{m,j}(-E).
$$
真空分量单独对系数取复共轭。令
$$
       A_{m,j}(M)=\|f_{m,j}\|_{L^2([M,\infty),dE)} .
$$
其中含重数的 Hilbert 范数，质量测度另积。对任意 $E\ge M$，
$$
 \boxed{
    \|(z^\natural)_{-m,j}(E,\varphi)\|
      \le C\sqrt\lambda\,
          \frac{\exp(2\sqrt{\lambda(E+M)})}{1+\sqrt{\lambda(E+M)}}
                         A_{m,j}(M) .
       }                                                            \tag{1}
$$
对[角零稿](ball.md)所用半径 $R$ 内的共同时空测试 $f$，包括单时间 Gevrey 窗，$S_R$ 为**同一半径**真实菱形的 Tomita 算子，则
$$
 \boxed{\begin{aligned}
     \widehat f(P)z&\in\operatorname{Dom}S_R,\\
       S_R\widehat f(P)z&=\widehat{\bar f}(P)z^\natural .
 \end{aligned}}                                                     \tag{2}
$$
例如 $f_R(t)=R^{-1}f(t/R)$，$R=\lambda$，则对每个固定 $k\ge0$，
$$
    \|(1+RE)^k\widehat f_R(E)z\|
       +\|(1+RE)^k\widehat{\bar f_R}(E) z^\natural\|
                            \le C_{f,k}\|z\| .                       \tag{3}
$$
各式允许切线和 $\lambda$ 一起变化。没有把 (1) 的 $E+M$ 改成 $E$。

先证 (1)。由 [02 等距变换 (3)][hankel] 中 $a=n$ 那一项，
$$
       x^d F_{m,j}(M+x)
            =\int_0^\lambda J_{2d}(2\sqrt{hx})g(h)\,dh,
                           \qquad \|g\|_2\le A_{m,j}(M).
$$
在 $x=-E-M$ 左边的模支配所需的反向行。右侧核模为 $I_{2d}(2\sqrt{h(E+M)})$，由圆周积分不超过 $I_0$，后者在 $t\ge0$ 处至多 $C e^t/\sqrt{1+t}$。用 $s=\sqrt{h/\lambda}$ 积核的平方，记 $u=\sqrt{\lambda(E+M)}$，
$$
            2\lambda \int_0^1 \frac{s e^{4su}}{1+su}\,ds
                    \le C\lambda\, \frac{e^{4u}}{(1+u)^2} .
$$
故有 (1)。只在反向波完成求和后用 (1)，不必用 Taylor 绝对和来追临界指数。在物理外测度 $dE\,d\varphi$ 中用角正交，$E+M\le2E$，得到 (3)。对一般时空窗先用其在能壳上的模上盖，再作角正交。

## 固定总角的 Laurent 展开

空间转动保持共同谱带。因此证明 (2) 时可先固定 $m$，下文省去此下标。用
$$
    \alpha_\pm=k\pm i(2b-M),\qquad
    \beta_\pm=k\pm i(2b+M),\qquad
                    \zeta=(2b)^{-1}.
$$
由 02 的四根式，适配标架上的第 $j$ 行为
$$
 \begin{split}
    z_j(b,k)&=P_{m,j}(b,k) F_j(E),\\
    P_{m,j}&=\frac{(-1)^j}{(4b)^d}
      \alpha_+^{(l+j-m)/2}\alpha_-^{(l-j+m)/2}
      \beta_+^{(n-j-m)/2}\beta_-^{(n+j+m)/2}.
 \end{split}                                                        \tag{4}
$$
在 $k^2=4b(E-b)-M^2$ 的关系下，化成 $G_\zeta(E)+k H_\zeta(E)$，各自在 $\zeta$ 上为有限 Laurent 多项式乘 $F_j(E)$。对所有 $j$，最低次至少 $-|m|$。确实若 $|j|\ge |m|$，正自旋先配 $|j|-|m|$ 对 $\alpha_+\beta_-/(4b)$，负自旋作共轭，
$$
       \alpha_+\beta_-/(4b)=E-\zeta M^2-i\zeta M k .
$$
这些因子只见非负幂。尚余 $2|m|$ 个根，每个分母配两根，任一对的偶部最低次 $-1$，奇部最低次零。$|j|<|m|$ 时全部 $2|m|$ 根直接两两配对也成立。两份奇部相乘时 $k^2$ 的最低次为 $-2$，故奇部最低次仍比偶部高一。这里逐对相乘归纳。

要点是对 $\epsilon=0,1$，$l'\ge-|m|$，$q\ge0$ 的全自旋和
$$
     w_{\epsilon,l',q}=[\zeta^{l'} E^q]
          \begin{cases}G_\zeta(E),&\epsilon=0,\\H_\zeta(E),&\epsilon=1,\end{cases}
$$
以及[横变换][trans]的每个半径 $h$ 的 Gevrey 偶质量窗 $\chi$，有
$$
            \boxed{\quad
               \mathbf1_{\Lambda>h}\chi(M)w_{\epsilon,l',q}=0.
                   \quad}                                          \tag{5}
$$
下节证明时只多乘 $\zeta^{|m|}$ 清去有限的负幂。即使 $|m|$ 大也先保持它固定。

## 提取支撑时的估计

固定 $m$。为将 t16y [横变换 (4)–(6)][trans] 用在 $\zeta^{|m|} G,\zeta^{|m|}H$ 上，只需核对以下差异。

1. 对固定 $M,j$ 和 $\zeta\ne0$，两系数关于 $E$ 都是次数至多 $d$ 的多项式乘 $F_j(E)$。故在 $E\ge0$ 属于 $L^2(dE)$，无穷端用 $f_j$ 本身。代入 $E=\xi_1^2+\xi_2^2$ 不改变 02 [整性证明][hankel]的指数型 $2\sqrt\lambda$，所以未移位 Hankel 变换 $\mathcal A_0$ 的支撑仍在 $[0,\lambda]$。
2. 令 $L=1+M$，在 $|\zeta|=1/L$ 上，两份系数的 $L^2_E(0,\infty)$ 范数至多
$$
             C_{\lambda,m}e^{C_{\lambda,m}\sqrt L} A_{m,j}(M).
                                                                    \tag{6}
$$
实际对 $k$ 的一次余式用系数绝对值之和，给 $k$ 权 $D=(4|b|(E+|b|)+M^2)^{1/2}$，这使乘法次可乘。$E\le 2L$ 时 $D\asymp L$，每对根除以 $4b$ 的费用 $C L$。$F_j$ 的上盖由 02 稿最高项在 $x=E-M$ 取出，
$$
              \|F_j(E)\|\le
           \frac{\lambda^{d+1/2}}{(2d)!}
             e^{2\sqrt\lambda|\Im\sqrt{E-M}|}A_{m,j}(M).
$$
故低段有 (6)。$E>2L$ 时 $D\asymp\sqrt{LE}$。对 $|j|\ge |m|$，配好的每一对根以
$E(1+C\sqrt{L/E})$ 上盖，余下至多 $|m|$ 对每对 $C E$。对 $|j|<|m|$ 全部用后一界。当 $d\le C_0\sqrt{\lambda E}$ 时，除以 $(E-M)^{l/2}(E+M)^{n/2}$，所得至多
$C_m\exp(C d\sqrt{L/E})\le C_m e^{C'\sqrt{\lambda L}}$，可以直接积 $\|f_j(E)\|^2$。若 $d>C_0\sqrt{\lambda E}$，用上式阶乘，$C_0$ 取得足够大使上盖有 $e^{-d}$，区间长度至多 $d^2/(C_0^2\lambda)$。由最大模，(6) 对乘 $\zeta^{|m|}$ 的两函数保持到圆盘内。
3. 实 $b>0$ 上，$G$ 直接用关于实 $k$ 的偶部。$H$ 取奇部除 $k$，即 [t16y 奇部稿 (1)][odd] 的横坐标原函数，仍有 $Y^2+\Lambda^2\le\lambda/b$ 的支撑。两者乘 $\zeta^{|m|}$ 只减小 $b\to\infty$ 的费用。特别这是对整个 $m$ 分量做的操作，因物理转动保持 $\mathcal B_\lambda$，可在已知完整共同谱带后先取 $m$。没有在限制首份支撑前分出 $j$。

具体用 $I a(s)=\int_s^\lambda a(h)dh$，$A_\zeta$ 为上述任一清去负幂的系数的未移位 Hankel 变换。取 [t16y 横变换 (5)][trans] 的 $Z_b$，同样含 $\zeta^{|m|}$，由该式
$$
           e^{bI}Z_b=I^{1/2}\exp(-\zeta M^2 I/2) A_\zeta .
$$
左侧在乘 $\chi(M)$ 后真长度至多 $h+\sqrt{\lambda/b}$，因为 $I$ 只作用辅助区间变量，$\chi$ 有质量余弦传播。沿 $b\to\infty$ 取原 $m$ 分量横动量二次范数有界的良好列。在 $M>b/4$ 上，左端额外费用 $e^{2\sqrt{\lambda b}}$ 被 $\chi$ 压过任意负幂。在 $M\le b/4$ 上，$\zeta L\le1/2$，可按 (6) 在 $1/L$ 圆上作 Taylor 余项。指数算子范数至多 $e^{C_\lambda\sqrt L}$，每个固定阶只另付 $L$ 的固定幂。故在共同二次空间中可取任意固定阶的系数，均支在 $\Lambda\le h$。按阶数归纳，以同半径窗 $M^{2a}\chi$ 去掉指数的低阶项，再用 $I^{1/2}$ 的单射性，得到 $\chi(M) [\zeta^k] A_\zeta$ 的支撑。最后以 $J_0(2\sqrt{sE})$ 的 Taylor 系数在有界 $s$ 段配对即为 (5)。

## 两边的符号与撤角

在真实壳上以 $|E'|=4E$ 对 $F_j$ 取 Cauchy 界。直接展开 $2d$ 个根，将偶次 $k$ 用上式消去，保留一次的奇项。因
$$
           M, |k|,2b,\sqrt{4b(E+b)+M^2}\ \le C\sqrt{bE},
$$
全部单项绝对值之和在除去 $(4b)^d$ 后至多 $(CE)^d$。于是如[角零稿 (3)](ball.md)或 [t16y (2)–(3)][odd]，在 $m$ 固定时，
$$
        \sum_{\epsilon,l',q}
             \|\widehat f(P) k^\epsilon \zeta^{l'} E^q
                                      w_{\epsilon,l',q}\|<\infty .
$$
确实按 $(m,j)$ 先在 $E$ 单位段取各项范数和，多项式处用各单项在该段的 $C\sqrt{bE}$ 界，整函数处有 $4^{-q'}$ 级数，$q'$ 是 $F_j$ 自身的 Taylor 次数。阶乘吸收行和，代价 $C_\lambda e^{C_\lambda\sqrt E}$。末端由 Gevrey 衰减可和。符号及内部共轭替换后同样如此。$l'<0$ 的项只需把 $b^{-l'}$ 作为纵向导数，另乘 $b/(b\pm i\epsilon_0)$ 消低端，$\epsilon_0\downarrow0$。其余项直接套用[角零稿 (4)–(5)](ball.md)。

同时变 $(b,k)\mapsto(-b,-k)$，$E\mapsto-E$ 并取复共轭。则 $\alpha_\pm\mapsto-\beta_\mp$，$\beta_\pm\mapsto-\alpha_\mp$。在 (4) 中 $2d$ 个负号相消，分母给 $(-1)^d$，所得为 $(-1)^d P_{-m,j}$。这给前述 $z^\natural$。它的总角为 $-m$，故在[角零稿末节](ball.md#从同一轴移到反轴)所用的半周转动下，两份波都乘**相同的实符号** $(-1)^m$。由同一正侧和反侧实交，(2) 对每个 $m$ 成立。

一般输入只须将总角截到有限带，因每个总角波仍在 $\mathcal B_\lambda$，上面的论证逐项可用。以 (1) 估计撤去后的反向波，先把 $\widehat{\bar f}$ 提出一个只依 $E$ 的 Gevrey 上盖，余下用正交求和。正向波直接强收敛。Tomita 图闭，故 (2) 对全部输入成立。

## 两端同时紧

加用 07 [跨切线真局域紧性 (1)、(8)][compact]。实际切线 $X_i\to X$，按共同面柱函数表比较向量。设 $z_i$ 有界，$P_{\lambda,i}$ 为 $\mathcal B_\lambda$ 的正交投影，$E_i$ 为能量。若
$$
    \lim_{L\to\infty}\limsup_i
       \left(\|(1-P_{L,i}) z_i\|+
                    \|\mathbf1_{E_i>L}z_i\|\right)=0,
$$
则
$$
                  \boxed{\quad z_i\text{ 有强收敛子列}.\quad}          \tag{7}
$$
确实先固定 $L$，对 $P_{L,i}z_i$ 作固定宽度 $s>0$ 的实时间 Gevrey 卷积 $\widehat f(sE_i)$。由 (1)–(2)，该列为两份 $V_s$ 实向量之复线性组合，范数及任意固定阶能量图一致有界，常数此时可依赖于 $L,s$。07 稿 (8) 给强预紧。取 $f$ 为 $(-1,1)$ 内实光滑概率窗，原列与卷积列的误差由上述两尾、$C s L\sup_i\|z_i\|$ 控制。按精度取 $L$ 后取 $s$，对角抽取得证。

在固定切线上，$e^{-tE}P_\lambda$ 对所有 $t>0,\lambda<\infty$ 紧。可以直接对 $P_\lambda$ 的单位球使用 (2) 后用 07 (1)，再以 $\sup_{x\ge0}e^{-tx}|1-\widehat f(sx)|\to0$ 去窗。因此 $\mathbf1_{E\le L}P_\lambda$ 也紧。跨切线时对 $e^{-tE_i}P_{\lambda,i}$ 的像同样有强预紧，不需假设公共 $P_{\lambda,i}$ 的强收敛。注意 (7) 假设的是**公共谱带投影**的一致逼近，只分别对两枚荷截掉小尾，未必控制到交的距离。

[compact]: ../../20261211-ising-c4-07-radial-comparison/massless/transfer.md
[hankel]: ../../20261211-ising-c4-02-entropy/front/hankel.md
[trans]: ../../20261211-scale-rigidity/sphere/transverse.md
[odd]: ../../20261211-scale-rigidity/sphere/odd.md
