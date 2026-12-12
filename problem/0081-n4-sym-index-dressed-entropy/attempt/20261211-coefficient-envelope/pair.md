# 两个电荷方向的秩留数与超 Macdonald 积分

2026-12-12 UTC，端 `atlas-81`。本稿把 [分拆边界的秩留数](rim.md) 写成恰有两个有限规范群的积分，给出双和巨引力子展开的一种明确处方。保留第三个标量势 $w=pq/(tu)$ 和全部双角势的形式级数。处方是先按 $p,q$ 取横截面，再对规范群混合因子取相互分离的两组圈，并做指定的有理延拓。此处不假设物理同阶径向展开中完整的三类巨引力子公式。

## 归一化

设 $t=x_1,u=x_2,w=x_3$，取
\[
 \sigma=t^{-1},\qquad \eta=u,\qquad
 \beta=(\sigma/\eta)^{1/2},\qquad
 g_m=1-\frac{(1-p^m)(1-q^m)}{1-w^m},\qquad
 k_m=\frac{1-\sigma^m}{1-\eta^m}.
\]
选择相容的平方根，最后的系数只含整数幂。对 $n$ 变量的对称 Laurent 多项式，$\mathbb M^{(n)}_{v,s}$ 记第一参数 $v$、第二参数 $s$ 的**质量一** Macdonald 常数项配对。即在实参数 $0<v,s<1$ 先用
\[
 \Delta_n(X;v,s)=
       \prod_{i\ne j}\frac{(X_i/X_j;v)_\infty}{(s X_i/X_j;v)_\infty}
\]
乘以 Laurent 多项式，取常数项再除以该密度的常数项。由正交公式，配对值有理延拓。秩为零取空变量。

对 $a,b\ge0$ 令 $X=(X_1,\ldots,X_a),\ Y=(Y_1,\ldots,Y_b)$，幂和写作 $X_m,Y_m$，负下标取逆幂。记
\[
 \begin{split}
 B(X,Y)&=\prod_{i=1}^a\prod_{j=1}^b
     \frac{1}{(1-\beta X_i/Y_j)(1-\beta Y_j/X_i)},\\
 \mathscr A_{a,b}(F)&=
   (\mathbb M^{(a)}_{\eta,\sigma}\otimes
      \mathbb M^{(b)}_{\sigma,\eta})(B F).
 \end{split}                                                      \tag{1}
\]
为定义右边，先取 $0<\eta,\sigma<1$，同组内所有变量等模长，$|X_i|/|Y_j|>\max(\beta,\beta^{-1})$。或把两个组的相对大小倒转，下面所需函数的结果一样。具体如取前一处方，每一对的 $B$ 因子要展开成
\[
        \frac{-\beta^{-1}Y_j/X_i}
         {(1-\beta^{-1}Y_j/X_i)(1-\beta Y_j/X_i)} .              \tag{2}
\]
$F$ 是 Laurent 多项式时，因各组的共同转动，只有有限项能贡献。这样先展开 $B$ 做次数匹配，再作质量一的配对，得到 $\eta,\sigma$ 及相应半幂的有理函数，最后才延拓到 $\sigma=t^{-1}$。不能直接把两组圈放在等模长上。

## 双和的项

定义
\[
 \begin{split}
 J_m&=X_m-\beta^m k_m^{-1}Y_m,\qquad
 J_{-m}=X_{-m}-\beta^m k_m^{-1}Y_{-m}\quad (m>0),\\
 H_{a,b}&=
   \frac{(t;t)_\infty(u;u)_\infty}
         {(t^{-1};t^{-1})_a(u^{-1};u^{-1})_b
                      (t u^{-b};t)_\infty(u t^{-a};u)_\infty}.
 \end{split}                                                      \tag{3}
\]
[分拆边界 (7)](rim.md) 的系数恰为
\[
 \boxed{\quad
 C_{a,b}=H_{a,b}\ \mathscr A_{a,b}\left(
           \exp\sum_{m\ge1}\frac{k_m g_m}{m}J_m J_{-m}
                                       \right).\quad}             \tag{4}
\]
同一个 $C_{a,b}$ 可用于 [双和 (9) 与物理主部 (11)](rim.md)。在给出的横截面，乘积 $ab>P+Q$ 的混合项全为零。单轴无限尾按该文的大秩变量圈处方求和。作为另一种直接检验，(2) 提供每对至少一个 $Y/X$，指数内要抵消全部 $ab$ 个这种次数，至少要付出 $ab$ 次横截面次数。相对两圈倒转时同理。

为看出物理字母，展开 $k_m J_m J_{-m}$，两组内的插入系数分别为 $k_m$ 和 $\beta^{2m}/k_m=(1-u^{-m})/(1-t^m)$，混合插入为 $-\beta^m$。$H_{a,b}$ 正好等于两个纯轴 Macdonald 质量的积，$b$ 组的质量一配对可按同时倒易从 $(\sigma,\eta)$ 改写成 $(t,u^{-1})$，见 [倒易 (4) 的证明](reflection.md)。合并各自背景，两个对角字母为
\[
 1-\frac{(1-t^{-1})(1-p)(1-q)}{(1-u)(1-w)},\qquad
 1-\frac{(1-u^{-1})(1-p)(1-q)}{(1-t)(1-w)}.
\]
两个方向的混合字母都是
\[
                 (tu)^{-1/2}\frac{(1-p)(1-q)}{1-w}.
\]
这里后一句按常数核 $B$ 乘以剩余指数的含义理解。$B$ 的两因子不同时用正幂展开。所得公式精确指明这一轮廓选择，对相反处方的任何其它候选积分没有自动的等同性。

## 超 Macdonald 正交证明

使用 [Atai、Hallnäs 与 Langmann，Lemma 1–2，(31)–(38)、(43)–(46) 及 Theorem 1 的非对角正交性](https://research.chalmers.se/publication/525449/file/525449_Fulltext.pdf#page=13)。其参数 $(q_{\rm AHL},t_{\rm AHL})$ 在这里是 $(\eta,\sigma)$。文中的超幂和等于 $J_m$，因为
\[
       \frac{\eta^{m/2}-\eta^{-m/2}}
            {\sigma^{m/2}-\sigma^{-m/2}}=\beta^m k_m^{-1}.
\]
把稳定首一 Macdonald 多项式 $P_\lambda$ 的幂和变量代入 $J_m$，记结果为 $SP_\lambda$，逆幂和的代入记为 $SP_\lambda^-$。取
\[
      b_\lambda(v,s)=\prod_{\Box\in\lambda}
           \frac{1-v^{\operatorname{arm}(\Box)}
                        s^{\operatorname{leg}(\Box)+1}}
                {1-v^{\operatorname{arm}(\Box)+1}
                        s^{\operatorname{leg}(\Box)}} ,
\quad
 D_{n,\lambda}(v,s)=\prod_{(i,j)\in\lambda}
                \frac{1-s^{n-i+1}v^{j-1}}{1-s^{n-i}v^j}.
\]
若秩足够且在普通的质量一配对中，$P_\lambda$ 自配对为 $D_{n,\lambda}/b_\lambda$。

$SP_\lambda$ 在 $\lambda_{a+1}>b$ 时为零。以上引定理，$\mathscr A_{a,b}(SP_\lambda SP_\mu^-)$ 在 $\lambda\ne\mu$ 时为零，在 $\lambda=\mu$ 但 $\lambda_a<b$ 时也为零。这里先取 $a,b>0$，两个零秩边界直接用普通 Macdonald 配对。剩下的 $\lambda$ 唯一写成
\[
       \lambda=((b^a)+\alpha,\ \delta'),\qquad
                    \ell(\alpha)\le a,\quad\ell(\delta)\le b .
\]
这里 $\delta'$ 是共轭分拆，$\alpha,\delta$ 分别是矩形右侧和下侧的延伸。用质量一的普通范数，将得到
\[
 \begin{split}
 b_\lambda(\eta,\sigma)\,\mathscr A_{a,b}
                   (SP_\lambda SP_\lambda^-)
 &= (\sigma/\eta)^{|\delta|}
               D_{a,\alpha}(\eta,\sigma)D_{b,\delta}(\sigma,\eta)\\
 &=D_{a,\alpha}(u,t^{-1})D_{b,\delta}(t,u^{-1}).                 \tag{5}
 \end{split}
\]
第二等式由 $D_{b,\delta}(1/v,1/s)=(v/s)^{|\delta|}D_{b,\delta}(v,s)$。虽然引用的原定理用实参数和 Hermitian 积分，但在这些实参数上 $SP_\lambda$ 的系数为实，第二因子正是逆幂代入。两侧按 (2) 均为有理式，故按双线性恒等式延拓。公式也证明了所用两种圈次序的结果相等。

单独核对 (5) 的归一化。上引论文的普通范数排印在 (25)–(27) 有歧义。例如按该论文 (5) 的密度在 $n=2,q_{\rm AHL}=t_{\rm AHL}=s$ 时直接取空分拆，未除阶乘时常数项为 $2$，而 (27) 印出的两个分母中后一项的 $t_{\rm AHL}$ 指数若按 $j-i+1$ 读，会得到 $(1-s)(1-s^2)$。下述推导只用质量一的 $D/b$，可用 [Hatsuda (143)–(147)](https://arxiv.org/html/2503.03952v1#A1.E143) 的普通归一化核对。

令 $\gamma=\delta+(a^b)$。将普通 $P_\lambda$ 在两组字母上分解为斜函数，再在第二组用普通 Macdonald 对偶，得上引 Lemma 2 的展开
\[
 SP_\lambda=\sum_{\delta\subseteq\nu\subseteq\gamma}
      (-\beta)^{|\nu|}P_{\lambda/\nu'}(X;\eta,\sigma)
                                  Q_\nu(Y;\sigma,\eta),
                \qquad Q_\nu=b_\nu P_\nu.
\]
斜函数在这里用 $P_\lambda[A+B]=\sum_\kappa
 P_{\lambda/\kappa}[A]P_\kappa[B]$ 定义。两份超多项式可提供的 $Y$ 次数之差至多为 $ab$，恰好只能抵消 (2) 的首项
$(-\beta^{-1})^{ab}\det(X)^{-b}\det(Y)^a$，其中 $\det(X)=\prod X_i$，$Y$ 同理。故第一份取 $\nu=\delta$，第二份取 $\nu=\gamma$，纯幂剩 $\beta^{2|\delta|}$。不含矩形时最高与最低 $Y$ 次数之差小于 $ab$，因此范数为零。

$Y$ 部分用行列式平移，给 $b_\gamma(\sigma,\eta)D_{b,\delta}(\sigma,\eta)$。$X$ 部分要将 $P_{\lambda/\delta'}$ 与 $\det(X)^b P_{\lambda/\gamma'}$ 配对。按上引 Lemma 1，占优序中第一项在 $(b^a)+\alpha$ 以下，第二项在它以上。事实上斜函数的 $P_\kappa$ 分量要求 $\tau\cup\kappa\le\lambda\le\tau+\kappa$，对 $\tau=\delta'$ 用前一式，对 $\tau=\gamma'$ 用后一式。只剩公共端点，两系数为 $1$ 与 $b_{\gamma'}(\eta,\sigma)b_\alpha(\eta,\sigma)/b_\lambda(\eta,\sigma)$，再乘普通范数 $D_{a,\alpha}(\eta,\sigma)/b_\alpha(\eta,\sigma)$。用 $b_{\gamma'}(\eta,\sigma)b_\gamma(\sigma,\eta)=1$，即得 (5)。

稳定 Cauchy 核在一侧先施加 [分拆边界 (1)](rim.md) 所用的代入 $\mathcal A_g$，再把两侧幂和分别换为 $J_m,J_{-m}$，便是 (4) 的指数。逐横截面次数展开，只有有限项。正交性给每个 $\lambda$ 的乘子为 $a_\lambda$ 乘 (5)。另一方面，[分拆边界 (2)](rim.md) 中
\[
    \left.\frac{E_\lambda(\zeta)}{E_{(b^a)}(\zeta)}
                             \right|_{\zeta=t^{-a}u^{-b}}
      =D_{a,\alpha}(u,t^{-1})D_{b,\delta}(t,u^{-1}).             \tag{6}
\]
只要对矩形外每格代入即得。矩形本身的极点系数正是 $H_{a,b}$，见 [分拆边界 (8)](rim.md)。由 (5)–(6) 逐项与 [分拆边界 (7)](rim.md) 对照，得到 (4)。

当 $a>0,b=0$ 时，只需 $\ell(\lambda)\le a$ 及普通范数比 $D_{a,\lambda}(u,t^{-1})$，即 Huang 的单轴对偶指标。当 $a=0,b>0$ 时可直接交换 $t,u$，或在 (5) 中令 $\alpha$ 为空，$\delta=\lambda'$，使用普通 Macdonald 对偶性。$a=b=0$ 给一。这样也说明最终值与选取的相容平方根无关。

这一步只识别 [物理主部 (11)](rim.md) 的两电权项。完整四荷窗口若要由 (4) 判定，还需处理全部三电权与可能的非纯电项，或在横截面双和中以 $P,Q$ 同时增长的方式直接估计完整和。
