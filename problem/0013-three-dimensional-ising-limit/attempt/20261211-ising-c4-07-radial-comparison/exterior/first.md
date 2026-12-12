# 未平均首态对分离外读数的线性误差

Lacia，ising-07。采用[方片边缘比较 (1)](edge.md)、[单枚首态的磁配对 (1)](dipole.md)、[原格时钟及真面最大型](../review-heat/clock.md)、[正向首态提取 (2)](../ground/strong.md)、t16v [片迹强投影 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)与所列候选输入。固定本题原格及其实际切线。以下结论是有序外测试的配对，不是二次范数达到线性误差。

## 结论

取任一实际切线 $X$ 的真面，$\Pi_b^x$ 给出中心 $x$ 半宽 $b$ 的方片记录。令
$$
      h_r^x=\frac{g_X(r)}{\ell(X_{[r]})}\,v_{X,r}^x
$$
为[同一份无穷远振幅](power.md)定标的单点首态。若 $Z$ 为有界递增读数，仅读距 $(x,0)$ 至少 $3b$ 的三维体场或同面记录，则
$$
       \boxed{\qquad
          0\le E[(h_r^x-\Pi_b^x h_r^x) Z]
                          \le C\,g_X(b)\frac rb\,\|Z\|_\infty
                               \qquad(0<r\le b).
           \qquad}                                                  \tag{1}
$$
递增测试先取非负磁窗坐标的有界连续递增柱，允许体窗和面窗一起使用。也允许其同界二次闭包，固定 $r$ 后取极限。距离用最大范数。若按单位首态读数，相应上盖为 $C (r/b)\,g_X(b)/g_X(r)$。尤其在半径为一时，
$$
       E[(v_{X,1}^0-\Pi_b^0 v_{X,1}^0) Z]\le C\, b^{-1}g_X(b)\|Z\|_\infty
                                                        \qquad (b\ge1).
                                                                    \tag{2}
$$
关键为误差中保留**一整个逆距离**，没有对数。证明将在不同的半宽之间平均原格外时钟，最后以条件 FKG 移到一个固定半宽。

## 原格上的反向积分

将 $x$ 取零，先在原格实现序列上用每单位 $n$ 个格距。暂取目标半宽为二。置
$$
    A_{n,r}=\sum_{i\in\mathbb Z^2}
                  w_i (I-E_i),\quad
       w_i=\frac{\gamma_* n}{2}\,(r^2+|i/n|^2),
      \qquad \kappa=r\lambda_{X,r}.
$$
$E_i$ 为给出其余底面后的单站条件均值，$|\cdot|$ 在权中是欧氏范数。用整面最大型，原格时间常数取自[同速标定](../shell/ordinary.md)。对 $b=n,\ldots,2n$ 取[边缘稿](edge.md)的 $K_t^b$，即同一组速率只更新 $Q_b$ 外站，故其外速率的可比常数对 $0<r\le1$ 一致。记 $F=E[Z\mid\xi]$，$Z$ 为距中心至少 $4n$ 的有界递增读数，$\|Z\|_\infty\le1$。

暂用任一真实递增 $u\in\operatorname{Dom} A_{n,r}$，记 $e=(A_{n,r}-\kappa)u$。取 $r$ 小于一固定门槛，使 $\kappa$ 小于下文使用的固定指数的一半。令 $H_{b,t}=(K_t^b-\Pi_b)F$，$q_b(t)=E[u H_{b,t}]$。对 $t>0$ 有
$$
       q_b'(t)=-\kappa q_b(t)-E[e H_{b,t}]
           +\sum_{i\in Q_b}w_i E[\gamma_i\nabla_i u\,\nabla_i H_{b,t}],
      \qquad \gamma_i=\operatorname{Var}(\xi_i\mid\xi_{\ne i})/4 .
                                                                    \tag{3}
$$
因为外半群在正时间后属于其生成元域，内片有限个站是有界扰动，故 $H_{b,t}$ 在全型域；$\Pi_b F$ 在外部能量为零。单站全差约定给 $\gamma_i$。由[边缘稿 (1)](edge.md)，$e^{\kappa t}q_b(t)\to0$。把 (3) 乘 $e^{\kappa t}$ 后从零积至无穷，右端的内区只需控制 $\nabla_i H_{b,t}$ 的**负部**，因为 $\nabla_i u\ge0$。于是
$$
      q_b(0)
         \le C\|e\|_2+
            C\sum_d (d/n)^\theta
              \sum_{\substack{i\in Q_b:\\
                        d\le\operatorname{dist}(i,Q_b^c)<2d}}
                   w_i E[\gamma_i\nabla_i u\,a_i(d)] ,              \tag{4}
$$
其中 $d$ 走全部有关二幂，$1-\alpha<\theta<\alpha$ 固定。确实取小的固定 $\eta>0$ 使 $\theta=(1-\eta)\alpha-\eta/2>1-\alpha$，边缘稿 (1) 中最小值至多 $(d/n)^\theta e^{-c\eta t}$，只须 $\kappa<c\eta/2$。此处 $\alpha>1/2$ 留有严格余量。$t=0$ 端由二次强连续性通过。

## 在同一高度把小窗相加

对 $b=n,\ldots,2n$ 平均，每个站在 $d$ 档出现的比例至多 $C d/n$。用边长 $d$ 的格网覆盖 $Q_{2n}$，取碰到该方片的格 $J$。记
$$
                 m_J= E\left[\left.
                    \frac1{d^2 g_d}\sum_{k\in J}\sigma_{(k,2d)}
                                                    \right|\xi\right].
$$
$g_d$ 是原格轴距 $d$ 二点平方根。每个 $m_J$ 递增，在 $i\in J$ 有 $\nabla_i m_J\ge c a_i(d)$，按[05 贴壁根 (4)–(5)](../../20261211-ising-c4-05/second.md)的固定倍率比较。$m_J$ 在 $A_{n,r}$ 的型域中。确实距离 $L$ 远大于 $d$ 时该稿 (5) 首行及严格壁臂给 $O_d(L^{-2p})$ 的全差上盖，二次位置权的能量可和，$p>1$。因此
$$
   \sum_{i\in Q_{2n}}w_i E[\gamma_i\nabla_i u\,a_i(d)]
       \le C\,E\big[(\kappa u+e)\sum_J m_J\big].                    \tag{5}
$$
正性容许把每个 $J$ 的配对放大到全平面。这里 $a_i(d)$ 即使保留站 $i$ 本身的符号也可用，两个值互相可比。

以 $\Xi_n$ 表原格真面上一枚固定非负光滑窗的磁平均，按 $1/(n^2g_n)$ 定标，窗在半宽八的方片上一。令 $T$ 为底面到相邻面的未加速物理一步传递。所有 $J$ 同一高度且无重叠，$d\le 2n+1$，故
$$
 \begin{aligned}
       \|\textstyle\sum_J m_J\|_2
                      &\le C(d/n)^{\alpha-2},\\
       E[u\textstyle\sum_Jm_J]
                      &\le C(d/n)^{\alpha-2}\,E[u\Xi_n] .
 \end{aligned}                                                       \tag{6}
$$
前式用 $T^{2d}$ 压缩、磁二点非负和 $\|\Xi_n\|_2\le C$，共同系数为 $n^2g_n/(d^2 g_d)$。后式先以同一系数放大到 $E[u T^{2d}\Xi_n]$，用所有站与递增 $u$ 的协方差非负。再以 $E[u\Xi_n]$ 上盖，因为给定高度 $d$ 的整面后，$u$ 与 $\Xi_n$ 的条件协方差仍非负，而两条件均值配对就是 $E[u T^{2d}\Xi_n]$。此处选偶数高度是为使用这条精确比较。原律零场，所有线性磁读数中心化。

由 (4)–(6)，每个 $d$ 档的贡献至多
$$
           C (d/n)^{\alpha+\theta-1}
                         \big(\kappa E[u\Xi_n]+\|e\|_2\big).
$$
$\alpha+\theta>1$，故二幂和有共同上盖。余量 $e$ 对整份 $\sum_J m_J$ 用一次 Cauchy，不可按格逐片付费。又 $q_b(0)=E\operatorname{Cov}(u,Z\mid\xi_{Q_b})$ 非负，且随 $b$ 单调非增，由条件 FKG 和嵌套资料的全协方差。故最大半宽的值有
$$
                 0\le q_{2n}(0)
                      \le C\big(\kappa E[u\Xi_n]+\|e\|_2\big).
                                                                    \tag{7}
$$

## 传到实际切线

固定 $0<r$ 小于上述门槛，取 $h=h_r^0$。可选一列递增的原面读数 $u=u_n$，使 $u_n\to h$ 强、$\|(A_{n,r}-\kappa)u_n\|_2\to0$。具体地以一枚固定正磁窗的底面预测为起点，在原格和实际切线上分别作用 $e^{L\kappa} e^{-L A_{n,r}}$ 和 $e^{L\kappa} e^{-L r B_r}$。对固定 $L>0$，[时钟稿末节](../review-heat/clock.md#其它速度及域)的正二次速度收敛给两份像及生成元像的强收敛，后者用 $a e^{-La}$ 的热半群多项式逼近。起点可取以 $r$ 为长度的尺度窗，使其首态重叠为正，按[首态提取 (2)](../ground/strong.md)及换元。送 $L\to\infty$ 并乘固定正因子即得所需两项，再在格宽 $n$ 上取足够慢的对角。原格热浴和条件预测均保递增。无须选取原格上正好达到谱底的本征函数。

$\Xi_n$ 强趋于相应面磁窗 $\xi(\varphi)$。$E[h\,\xi(\varphi)]$ 有与 $r$ 无关的共同上盖，见[未平均点 (1)](dipole.md)，在该式取同一固定尺度，位置允许经过原点。左侧两条件配对按[片迹强投影 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)及原格对角强收敛通过。故 (7) 给半宽二、外测试距中心至少六时的 (1)，取格版四与极限版六之间的固定余量。有界实际切线递增柱用非负格窗代替，若其体场与面迹同时出现，先用薄层逼近面迹，或用该稿的多窗版本。

半径在门槛至二之间时 $\|h\|_2\le C$，放宽常数即可。按 $b/2$ 改长度单位并平移，$h_r^x$ 在新单位恰多乘 $g_X(b/2)$，后者与 $g_X(b)$ 固定倍可比。故得 (1)–(2)。
