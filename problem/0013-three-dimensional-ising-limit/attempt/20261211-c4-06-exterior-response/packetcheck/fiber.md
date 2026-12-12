# 每枚切线的原子标记与两频质量律

Lacia，ising-06。采用本端[单纤维等距](../limit/fiber.md)、[单次位置核 (1)](../limit/kernel.md)、[双位置 (1)](../limit/atom.md)、[固定输入的质量分辨 (1)](../scalar/mass.md)与[反号角窗](../packet/continue.md)的候选条件。把[样本梯度](gradient.md)至[标记唯一](unit.md)的论证移到单枚实际切线 $X$。额外采用 07 [多次样本 (2)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/multiple.md)、[标记 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/commutator/mark.md)及[迭代 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/iterated.md)中下文逐项指明的推导。全篇无须 $X$ 有尺度律或属于有限不变测度的支撑。

## 结论

写 $E=\mathbb R^\times$，$r>0$，$\rho$ 为 $\mu_X$ 的共同交换表示中的概率，$\eta_r=r^2\rho|_E$。定义标记测度和角窗
$$
 \begin{aligned}
  \mathfrak b_{X,r}(H)&=\int\|Z_r(\xi)\|^2
              \int_E H(x,\eta_r(\{x\}))\,\eta_r(dx)\,d\pi_X(\xi),\\
  W_{p,r}(g)&=r^2G(e^{ipx}g)Z_r,\qquad
                s=\frac{M}{|pr|},\qquad A=\frac{2j}{M}.
 \end{aligned}
$$
$\pi_X$ 表内部空间的共同谱底测度，省略了 $\xi$ 上的 $\rho$ 依赖。正长度上的 $Z_r$ 仍按带截断解释。存在唯一正测度 $\mathfrak b_X$ 使
$$
   \boxed{\quad
      \mathfrak b_{X,r}\longrightarrow\mathfrak b_X,\qquad
      \mathfrak b_X(dx,[0,\infty))=T_X(dx)
       =\tfrac18\int M^3 e^{-M|x|}dD_X(M)\,dx .\quad}                \tag{1}
$$
收敛针对 $x$ 有离零紧支撑、对标记 $z$ 至多多项式增长的连续测试。取 $g\in C_c^\infty(E)$ 及 $f\in C_b([0,\infty)\times\mathbb R)$，在 $pr<0$ 下有
$$
 \boxed{\quad
   \lim_{|p|,|r|\to\infty}
      \langle W_{p,r}(g), f(s,A) W_{p,r}(g)\rangle
     =\int_{z>0}|g(x)|^2 z f(z^{-1/2},x)d\mathfrak b_X(x,z) .
       \quad}                                                       \tag{2}
$$
这里及下文负 $r$ 用横反射，两坐标 $p,x$ 同时换号，$A$ 也换号。实结构与横反射合用使 $\mathfrak b_{X,r}$ 关于 $x$ 偶。同号动量须另用 07 [同号真实张量式 (1)、(3)](../../20261211-ising-c4-07-radial-comparison/chart/same.md)在该纤维或其有限轨道窗中的实现。使用两种符号时，[两频质量律 (3)](mass.md#结论)也成立，以 $\mathfrak b_X$ 为标记测度。

对 $Y=\sigma_{\log a} X$，$a>0$，有
$$
     \mathfrak b_Y=a^3\big((x,z)\mapsto(x/a,a^2z)\big)_*\mathfrak b_X .
                                                                    \tag{3}
$$
这在不同切线之间换元。只在伸缩不变概率下再对 $X$ 积分，才恢复[唯一稿 (2)](unit.md#标记不依赖子列)的同一齐次测度。

## 不用齐次性恢复精确对角

写 $\beta_{2,X,r}=\langle Z_r,\eta_r\otimes\eta_r Z_r\rangle$，记[双位置 (1)](../limit/atom.md)给出的普通模糊极限为 $\beta_{2,X}$。将对角限制推至第一坐标用上标 $\Delta$ 表示。在位置膨胀空间，$Y_0$ 表位置乘法，$w=\rho(\{Y_0\})$，$\iota$ 为常截面等距嵌入。令
$$
      m_{X,r}=\beta_{2,X,r}^{\Delta},\qquad
      m_{X,r}(|g|^2)=\|r^2 w^{1/2}g(Y_0)\iota Z_r\|^2 .
$$
下证
$$
 \boxed{\quad m_{X,r}\longrightarrow\beta_{2,X}^{\Delta}
            \quad\text{于 }E\text{ 模糊收敛}.\quad}                 \tag{4}
$$

沿本端[能量稿](../light/energy.md)的 $B_g$ 约定，$g_k(x)=e^{ikx}g(x)$。对实 $|k|\ge2$ 有
$$
     \|w^{1/2}(B_{g_k}+k^2 g(-Y_0)e^{-ikY_0}\iota Z_k)\|
                                   \le C_g |k|^{-1/2}.              \tag{5}
$$
核验如下。写 $g(x)=\int\varphi(t)e^{itx}dt$，在正长度紧带用
$$
    B_{g_k}=-\int\varphi(t)(k+t)^2 e^{-i(k+t)Y_0}\iota Z_{k+t}\,dt .
$$
分出 $Z_k$，差 $v_k-v_{k+t}$ 用普通范数展开至两阶，$|t|\le |k|/2$ 处余项至多 $C|t|^3|k|^{-5/2}$。其余段由有理波的平方根增长和 $\varphi$ 迅降消去。导数项和 $Z_k$ 项恢复为 $g(-Y_0)$ 及其各阶导数乘相应相位。在任何固定 $K\Subset E$，由 $w x^2\le\Lambda^2$ 及 $\int x^2\rho(dx)=\Lambda^2$，
$$
   \|\mathbf1_K(Y_0)w^{1/2}\iota u\|\le C_K\|\Lambda^2 u\| .
$$
又 $\|\Lambda^2\partial_k^j Z_k\|\le C_j|k|^{-3/2-j}$，$0\le j\le2$，由 [02 单切线长度核 (3)](../../20261211-ising-c4-02-entropy/balance/zero.md#单纤维尾界的核验)的导数或[图上盖](../packet/band.md#图范数)中的小复盘估计即得。故除了 (5) 中相减的主项，其余均为 $O_g(|k|^{-1/2})$。普通导数的质量积分只需要 $D_X([0,L])\le C L$。由此解除正长度截断，证明与 07 迭代稿 (4) 同一估计。

$m_{X,k}$ 在离零紧集上一致有界，因为 $\beta_{2,X,k}$ 有此性质。$m_{X,k}$ 在负 $k$ 也用同一公式，实结构使 $m_{X,-k}=m_{X,k}$。根据 $\beta_{2,X}$ 的表达式和 (5)，
$$
   \int e^{ik(y-x)}\overline{g(x)}g(y)d\beta_{2,X}
     =\|w^{1/2}B_{g_k}\|^2
     =m_{X,k}(|g|^2)+O_g(|k|^{-1/2}) .                              \tag{6}
$$
最后一步用 $m_{X,k}$ 的反射对称。在实正 $k$ 对 $k^2 w^{1/2}g(Y_0)\iota Z_k$ 取一次导数，上述两份长度上盖给 $O_g(k^{-1/2})$。故右侧 $m_{X,k}(|g|^2)$ 的导数也至多 $C_g k^{-1/2}$。将 (6) 在 $[R,R+R^{1/4}]$ 上平均，右侧为 $m_{X,R}(|g|^2)+O_g(R^{-1/4})$。左侧按支配收敛仅留精确对角。实极化和在较大支撑上取恒一窗给 (4)。在 (6) 和 (4) 中代回两种 $k$ 符号，再用复极化，得到任意光滑紧张量在严格异点上的 $y-x$ Fourier 积分趋零。

特别有两个后果。

* 先从 $\beta_{2,X,r}$ 扣去精确对角再取闭集上界，即可使用[严格近点 (3)](../../20261211-ising-c4-07-radial-comparison/commutator/mark.md#同点与近点)。不需要关于 $X$ 的统一速率。
* 对任一固定 $K\Subset E$，严格异点部分乘任一 $L^1(\beta_{2,X}|_{K^2})$ 系数后，$y-x$ 的 Fourier 积分仍趋零。事实上将系数在稍大紧段的严格异点测度下用有限光滑紧张量作一次范数逼近，误差与频率无关。这足以替代[原子稿 (4)](atom.md#以样本权选取相应的能量)所用的比值密度。

## 一枚切线的放大样本

用 (1) 的边际极限作一次读数，使用 [02 单切线取等](../../20261211-ising-c4-02-entropy/review/local.md)及[调和近似](../limit/fiber.md#单纤维能量)。[梯度稿 (2)](gradient.md#记号)左边的有限 $n$ 等式直接适用。对离零紧段 $K$，取实光滑 $h=\chi^2$，$h\ge1$ 于 $K$。以 $P=\eta_r(h)^k$ 代入，若 $m_j=\int\eta_r(h)^j d\Pi_r$，则
$$
             m_{2k}\le C k^2 m_{2k-1},\qquad m_1\le C_h .
$$
第二式来自[单次上盖](../limit/rate.md)。对固定 $r$ 每个正阶矩本来有限，因为 $\eta_r(E)\le r^2$。由 $m_j^2\le m_{j-1}m_{j+1}$，$j\ge2$，按 07 多次稿 (2) 得 $m_j\le C_h^j(j!)^2$，常数对切线一致。

因此对任一 $r_n\to\infty$，由 07 多次稿的[大窗平方加权紧性](../../20261211-ising-c4-07-radial-comparison/wave/multiple.md#一个共同的正测度)可取共同子列。该步只在 $E$ 上取正 Radon 测度的模糊拓扑，并使用刚证的矩上盖和一次、二次读数极限。得到 $\Pi,\omega$ 如[梯度稿 (1)](gradient.md#记号)，只把 $\beta_1$ 换成 $T_X$。高阶精确对角和 $\mathfrak b_{X,r}$ 的共同子列极限 $(x,z)_*\omega$ 也成立。具体在 $\eta_r(K)\le D$ 时，各固定阶全对角与光滑近对角之差至多用 (4) 后的严格近点质量乘固定的 $D$ 幂控制，补集由高一阶矩支付。因而全对角收敛，给出 $z$ 的所有正整数矩，零阶由 $T_X$ 给出。偶对称化 $\pm\sqrt z$ 后存在局部指数矩，按 07 标记稿 (1) 的矩唯一性得到标记极限。这里不把同一切线上的 $Z_r$ 换为 $Z_1$。

## 有限质量比的迭代读数

[原子稿 (3)](atom.md#一份辅助调制)在本纤维上也成立。事实上固定 $k$ 及 $l_D$，用[单纤维能量](../limit/fiber.md#单纤维能量)中的换轴近似与[普通质量分辨 (1)](../scalar/mass.md#结论)，
$$
  \lim_{r\to\infty}
   \left\|\frac{(1+M^2/r^2)^{1/2}}{|k|}
       l_D\left(\frac{(1+M^2/r^2)^{1/2}}{|k|}\right) W_{k,r}(g)\right\|^2
       =\int_{w>0}\frac1{k^2}\,
                    l_D\left(\frac1{|k|\sqrt w}\right)^2 |B_{g_k}|^2d\pi_X d\rho .
$$
$d\pi_X d\rho$ 是位置膨胀空间的测度。这里 $W_{k,r}=-\mathscr R(r)L_r B_{g_k}+o(1)$ 中的 $L_r$ 是[质量分辨稿的压缩](../scalar/mass.md#结论)。所用函数 $s\mapsto k^{-2}(1+s^2)l_D(\sqrt{1+s^2}/|k|)^2$ 有界，故 (5) 用 $w^{1/2}$ 权即可替换上式右边。替换后得到
$$
            \int |g(-x)|^2
                      l_D(z^{-1/2})^2 d\mathfrak b_{X,|k|}(x,z)
                                            +o_{|k|\to\infty}(1)
$$
在 $z=0$ 处读零。沿同一共同子列令 $|k|\to\infty$ 即得所需迭代读数，正负号合并与原子稿相同。

至此[梯度压缩 (6)](gradient.md#局部化)、[原子消去 (1)](atom.md#结论)和[分位数 (2)](quantile.md#一枚可读原子)都在本纤维成立。梯度稠密性原来所用的 $c/x^4$ 可改成 $T_X$ 的密度，因为它在无穷端仍有 $C|x|^{-4}$ 的上盖，且非零时在两开半轴严格正。若 $T_X=0$，全部局部读数为零，结论平凡。

## 分离谱窗与整列收敛

[两频质量稿](mass.md#拼合小窗)还用 07 [任意速 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/separation.md)。对 $|p|,|r|$ 可比的情形，[原固定谱窗 (1)](../packet/continue.md#不动的两个谱窗)已逐切线成立。若 $d_0=\max(|p|,|r|)>4m$，$m=\min(|p|,|r|)$，则 07 证明的以下各步可逐条使用。

* $N_r$ 和 $\partial_q^k(q^2 v_q)$ 的普通范数分别以 $C\sqrt{|r|}$ 和 $C_k|q|^{5/2-k}$ 控制，由[长度尾](../../20261211-ising-c4-02-entropy/balance/zero.md)和 $D_X([0,u])\le Cu$ 即得。该稿的相位换元为算子范数上盖，不涉及真实质量密度。
* 接触项在 $|h|<d_0/4$ 上以 $q=p+h,\ v=p+r,\ z=iM$ 写为
$$
     q^2 r^2(v+h+z)^{-2}
                    \left(\frac q{q-z}-\frac r{r+z}\right).
$$
    负行换 $z$ 的号。$|v+h+z|\gtrsim d_0+M$，$q/(q-z)$ 的第 $k$ 阶导数的 $L^2(dD_X)$ 范数为 $O_k(|q|^{1/2-k})$ 的上盖，实 $q\ne0$ 时由 $C_k|q|^{-k}(1+M/|q|)^{-1}$ 按二幂积分。故在 $|h|\le |p|/2$ 内所得 Taylor 余项与 07 同阶。外段用 $O(|q|^{5/2})$ 与 $\varphi$ 尾。含 $r/(r+z)$ 的项直接在 $|h|<d_0/4$ 用 $O_k(d_0^{5/2-k})$ 的导数上盖。在更外段接触项可按完整向量式两侧作普通上盖。因此 07 的角窗式 (3) 逐纤维成立。
* 在该角窗 $|j|\gtrsim(d_0^2+M^2)/M$ 内，若 $M\le d_0m/L$，则 $(|j|-4)/(1+(M/d_0)^2)\gtrsim d_0 L/m$。用 07 任意速稿 (5)–(6) 中的换轴和分段，按较大动量取单位时以另一枚切线使用本端[反号指数上盖 (1)](../light/exponential.md)。常数对切线统一，故仍有 $C m^{5/2} e^{-c L}$ 的上盖。取 $L=C_N\log m$，余谱换 $T_v$ 为 $A$ 的倍率趋一。这给 07 任意速稿 (1) 的单切线反号版本。

于是按[拼合小窗](mass.md#拼合小窗)得 (2) 在每条共同子列上成立。式[任意速交换 (1)](unit.md#任意速的交换)也适用，因为其 Taylor 证明只使用上述 $N_r,v_q$ 普通上盖、[固定剖面图全纯](../packet/band.md#图范数)及刚核验的分离。任取两条共同子列以相反符号交换，按[标记唯一稿](unit.md#标记不依赖子列)得 (1) 的整列极限和 (2)。式 (3) 由[单纤维换元](../limit/fiber.md#变更单位)直接得到。$s\le 1/L$ 的普通平方范数和加权平方范数 $1+s^2$ 在 $|p|,|r|\to\infty$ 后均有 $C_g e^{-c_g L}$ 上盖，证明见[小质量段](mass.md#小质量与大质量)。这里常数可统一，但取极限时先固定切线。

**范围。** (1)–(2) 可在任意有限的可测中心权下用统一上盖积分，故也能在总质量无穷的不变测度上保留可积中心权。未取得 $\sup_X$ 形式的收敛速度，也没有在无穷测度上无权积分纯剪切能量。以上并未排除原始泄漏 $B$。
