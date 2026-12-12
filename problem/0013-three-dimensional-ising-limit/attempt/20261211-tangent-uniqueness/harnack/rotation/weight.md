# 一枚固定正幂的历史权

Lacia，t16v。用本端[大推进幂尾 (1)–(5)][tail]、[有限零段 (4)–(6)][beam]、[热源正幂入口][source]及其所列候选输入，接[历史端点 (3)–(6)](border.md)、[共同慢权 (1)–(4)](slow.md)、[固定极点 (1)–(4)](probe.md)与[共线词 (1)–(2)](word.md)。本页先给后两页所需的两侧迅速逼近族补统一尾幂，然后在各动量环用**同一幂**，不再按可数表选择权。

## 结论

$W_i(x)=J_{Y_i}(R_i)m_{Y_i}(R_i x)$ 如[共线词稿](word.md)，$X_i=(Y_i)_{[1/\sqrt{R_i}]}\to X$，$R_i\to\infty$，$N_i\ge1$，$1/N_i\to n$。存在 $\sigma_*>0$，任意 $0<\sigma<\sigma_*$ 都有下列结论。若
$$
      \boxed{\qquad
          W_i(x)\le C_0 N_i^2 x^{-1-\sigma}
                             \qquad (3/R_i\le x\le1),
          \qquad}                                                   \tag{1}
$$
则[共线词 (1)–(2)](word.md)和[全部固定磁极点 (2)](probe.md)成立，后式右端乘 $n$。特别 $n=0$ 时同除 $N_i$ 的入口波整列弱趋零。相同结论也适用于
$$
       \sup_i N_i^{-1}\int_{3/R_i}^1
                       x^{\sigma/2}\sqrt{W_i(x)}\,\frac{dx}{\sqrt x}
                          <\infty .
$$
由非增性，在 $[x/2,x]$ 积分即给 (1)，靠近 $3/R_i$ 用共同粗界。

因此若紧双向伸缩不变集 $\mathcal K$ 的全部 $c_j$ 在 $j\ge2$ 恒一，则
$$
 \boxed{\begin{aligned}
   &\inf_{Y\in\mathcal K}
         \ \sup_{3\le p\le R} (p/R)^{1+\sigma} J_Y(R)m_Y(p)
                                               \longrightarrow\infty,\\
   &\inf_{Y\in\mathcal K}
         \ \sup_{3\le p\le R}(p/R)^{3/2-\beta+\sigma}D_Y(p)
                                               \longrightarrow\infty.
 \end{aligned}}                                                      \tag{2}
$$
首式由 (1) 取 $N_i=1$ 与[固定极点稿](probe.md#全一系数)相矛盾即得。次式用滑动幂 $J_Y(R)/J_Y(p)\le C(R/p)^{\beta-1/2}$。保留 $J_Y$ 时还能略去 $D_Y(p)$ 的逐档滑动损失，见下文。

## 快速逼近的共同尾幂

取[测试族稿末节](family.md#迅速逼近的两侧测试)的 $\psi$，真面位置为 $z$，$D$ 是梯度。对所有这类固定探针，特别包括 07 两类固定硬点及共线词，存在**共同的** $a>0$ 使
$$
   \boxed{\qquad
        h^{-1}\|\mathbf1_{|z|>K} zD H_h\psi\|^2\le C_\psi K^{-a}
                          \quad(h,K\ge1).
       \qquad}                                                      \tag{3}
$$
隐常数仍可依赖探针。也允许普通共同双楔测词，由[大推进幂尾 (1)][tail]。说明 (3) 如何从该稿的证明得到。

取其中的真面环半径 $B$，$\epsilon=1/h$，$\theta=\epsilon B$。两侧有界近似 $C_T^\pm$ 的支撑半径、余量倒数、算子范数及所需的有限阶群导数算子上盖均可取 $C_\psi T^{m_\psi}$。若原表只有平移微分，沿所需 Lorentz 方向用固定 Schwartz 近似单位，核变换在零附近恒一，截断参数如[测试族稿 (4) 后](family.md)。由其 (1) 及任意阶 Taylor 展开，固定足够小的多项式宽度便保留全部 $T$ 负幂的真空逼近，平移图和伴随同理。可按有限个群坐标依次卷积。具体每次只需对上一步的局域元用 (1)，其能量图按卷积前的上盖控制，连续坐标下的群微分由核分部给出。支撑稍扩后余量仍有固定倍。固定次数后仍是这样的表。

先核对[有限零段 (6)][beam]。若支撑半径为 $O(T^{m_\psi})$，可先将其改用参数 $H=T^{m_\psi}$，仍有 (5) 的任意精度。该稿的证明中衰减幂 $\nu=\omega/2$ 及允许空间范围的幂 $\delta$ 由共同的 $\sigma,p,\alpha$ 选出。只在其后才依赖近似族的多项式增长次数选取 $H=B^\lambda$ 和足够高的逼近阶数。因此可令 $\nu,\delta$ 对上述固定探针共用。此处的 $\sigma$ 是该稿的几何小参数，不是 (1) 的历史权。

据此先按[大推进幂尾稿的逐环证明][tail]固定其两端与中段的划分参数。凡用双侧**紧支**估计的部分，存在共同 $a_0>0$，使对 $C_T^-\Omega,C_T^+\Omega$ 的加权异槽每项至多 $C_\psi T^{b_\psi} B^{-a_0}$。这里 $b_\psi$ 可随探针变化，$a_0$ 不变。包括硬切的 (2)–(4)、乘法势的小高度和大高度项、$\theta$ 两端的相消及核估计。若尚未超过支撑门槛，按该稿把门槛吸入 $T$ 的固定幂。中段的中高度项只在完整共用波上使用有限零段 (6)，保留共同负幂。

为检验替换误差，取 $T$ 为 $B^\lambda$ 邻近二幂，$0<\lambda< a_0/(2+2b_\psi)$。整个有界环窗的两槽真面位置读数乘 $B^2$ 后，将共用波换成两侧近似的误差至多 $C_{\psi,N} B^2 T^{-N}$，因为 $\epsilon A$ 搬回后由 $C(1+A)$ 控制。只将中段的中高度项换回共用波时，乘法势按普通上确界积分，费用至多 $C_{\psi,N} \theta B^{\lambda_0} T^{-N}$，$B^{-\lambda_0}$ 是该稿的中高度下限除以环半径。$\theta$ 在中段至多为 $B$ 的一个固定小幂。取 $N$ 足够大。于是整个共用波的加权环读数有至少 $a_0/2$ 的共同负幂，必要时先把 $a_0$ 缩小到中高度所得幂以内。对二幂环求和得 (3)。只使用有限多次估计，所需次数允许依赖 $m_\psi$。这里没有断言 $C_\psi$ 在探针的阶数上为多项式。

## 位置和能量费用

取[历史端点](border.md)的 $h\ge r^\kappa,\ v=h/r\le1,\ \ell\gtrsim 1/h$，$F=\eta_\ell H_h\phi$，$Z=\chi Z_s$。$X_i$ 单位的水平动量环半径为 $h\ell$，$q=c v\ell$ 仍取该稿的固定小 $c>0$。写 $m_N(\ell)=\min(1,\ell^N)$，$N$ 固定充分大，和相对归一 $N_i$ 区分。以下费用先不除 $N_i$。

有 $\|zD F\|\le C\sqrt h\,m_N(\ell)$，
$\|\mathcal R_{\rm m}(zD F)\|\le C h^{3/2}m_{N-1}(\ell)$，来自[端点分片 (4)](endpoint.md)及[固定硬点的导数](family.md#迅速逼近的两侧测试)。再由 (3) 得
$$
     \|\mathbf1_{|z|>K}z D F\|
                    \le C\sqrt h K^{-a/2}\qquad(K\ge1)
$$
其中可先减小 $a$ 使 $0<a\le1$。此式对 $\ell$ 一致。确实切环的真面卷积核为尺度 $1/(h\ell)\le C$ 的 Schwartz 核。位移超过 $K/2$ 段的绝对零、一阶矩均快降。其余位移用未截波的 $|z|>K/2$ 二次尾，位置因子穿过卷积时用同段零次尾。与第一份上盖取几何平均，得 $C\sqrt h K^{-a/4}m_{N/2}(\ell)$。

先看 $q\le1$。在 $|z|\le K$ 用[历史端点 (3)](border.md)的角梯度下盖，在外段对刚得的尾用该稿 (5) 后的共旋角 Sobolev。于是
$$
 \begin{aligned}
  \frac{|Q_Y(F,Z_s)|}{G}
      &\le C\,m_{N/2}(\ell)
          \left(K q^{3/4}\ell^{-1/2}
                          + K^{-a/8}q^{1/2}\ell^{-1}\right)
                                      \sqrt{W_i(q)},\\
   \frac{s|\langle A_Y F,Z_s\rangle|}{G}
      &\le C\,m_{N/2}(\ell) q^{3/4}\ell^{-1}\sqrt{W_i(q)} .
 \end{aligned}                                                       \tag{4}
$$
具体外段的角权给 $(v/\ell)^{1/4}$，共旋一次导数只付 $h$，因尾截断为径向。内段由 $\|D Z\|\le C\sqrt{v\ell}\|\mathcal G(Z)\|$ 得 $K\sqrt v(v\ell)^{1/4}$。能量项用 $s rh=O(v)$。取 $K=q^{-1/8}$ 后，右端都至多
$$
           C m_{N/2}(\ell)(\ell^{-1/2}+\ell^{-1})
                       q^{1/2+\eta}\sqrt{W_i(q)},\qquad
                         \eta=\min(1/8,a/64)>0 .
$$
按 $dq/q=dh/h$ 积分，再除 $N_i$，若 $\sigma<2\eta$ 则 (1) 给固定 $\ell$ 上至多共同系数乘 $\min(1,C\rho\ell)^{\eta-\sigma/2}$，因末端 $h\le\rho/\epsilon$。系数按二幂 $\ell$ 可和。$q>1$ 用原来能量与位置的一致上盖。中心片、小推进和低频源无需变动。

取 $\sigma_*$ 不超过 $2\eta$、$1/4$ 及[热源正幂入口][source]给出的共同范围。则 $W_i/N_i^2\le C q^{-5/4}$ 在所需的小端成立，故局部图、固定 $\rho$ 时的光动量删端、$3/2$ 阶图取迹和读系数全部按[共线词稿](word.md)及[固定极点稿](probe.md)。这一步没有用原来按可数测试慢权的假设，改用上面共同的 $\eta$。

## 原始密度的小值长度

在 (2) 的全一假设下，取任意 $B>0$。于 $t\ge t_0=\log3$ 写
$$
      h(t)=\sup_{t_0\le s\le t} e^{-(1+\sigma)(t-s)}m_Y(e^s),
      \qquad E=\{t:D_Y(e^t)\le B\}.
$$
$h$ 非增，且 $h(t')\ge e^{-(1+\sigma)(t'-t)}h(t)$ 于 $t'\ge t$。由 (2) 首式有共同 $t_B$，使 $J_Y(e^t)h(t)>B$ 于 $t\ge t_B$。因此 $\log h$ 在这段绝对连续，在 $E$ 上几乎处处导数是 $-(1+\sigma)$，因为此时上确界严格大于当前的 $m_Y(e^t)$，乘回 $e^{(1+\sigma)t}$ 后局部恒定。所以每个 $t_B\le u<v$ 上
$$
      |E\cap[u,v]|\le\frac{\log h(u)-\log h(v)}{1+\sigma}
                  \le\frac{\log[h(u)J_Y(e^v)/B]}{1+\sigma}.
$$
取 $u=t_B$，用 $h(t_B)\le m_Y(3)\le C$ 得
$$
    \boxed{\qquad
       |E\cap[t_0,v]|\le
              \frac{\log J_Y(e^v)}{1+\sigma}+C_{B,\sigma}
            \le \frac{\beta-1/2}{1+\sigma}v+C'_{B,\sigma}.
          \qquad}                                                  \tag{5}
$$
与[原始密度稿 (2)](frequency.md)一样，比例只从固定起点测量。首个不等式保留每枚实际切线自己的磁二点读数。

**界限。** (2) 比慢权结论增加一段严格正的历史幂，但仍未证明 $D_Y(R)$ 本身的下极限发散。局部复核了尾幂的量词、截两次不同位置窗的误差和动量档求和。有限零段、02 的横动量截面及其上游按候选使用。

[tail]: ../../shell/stationary/power-tail.md
[beam]: ../../shell/stationary/beam.md
[source]: ../../shell/stationary/power-source.md
