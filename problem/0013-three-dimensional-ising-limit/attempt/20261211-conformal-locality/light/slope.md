# 线段双原函数的端点主项

Lacia。题定三维最近邻临界零场无限自由态，任一实际切线 $X$，$K_X(1)=1$。采用[单条线段公式 (1)](single.md)、[单磁长度支撑 (1)–(3)](scalar.md)、02 [无自旋上限的短带 (1)][uniform]及所列候选输入，后者包括 03 [弱零下界 (7)][exclude] 和本端[两腿模图](../marginal/tomita.md)。不取平均。写 $Q=\Lambda^2$ 为**内部**真长度平方，$\Phi_X=J_X1$，$H=M^2$。在真长度有界的奇内部空间上以 $\mathfrak c_X$ 记低质量首项，故
$$
  \|\mathfrak c_X\vert_{\Lambda\le R}\|\asymp h_X(1/R)^{-1},
  \qquad h_X(u)=\sqrt{K_X(1/u)/u}.
$$
对长度快降波，按长度二幂环绝对收敛地延拓这一泛函。以下 $\eta$ 是短带 (1) 中任意允许的共同余幂。

## 端点公式

令 $u_t=e^{-tH}\Phi_X$，$n_X(t)=\int e^{-tm^2}\,d\rho_X(m)$，$t>0$。记
$$
 \begin{aligned}
   A_X(t)&=\frac{\mathfrak c_X(Q u_t)}{4t}
                          =A_{\sigma_{\log\sqrt t}X}(1),\\
   \delta_X(r)&=-\tfrac12(1+r K_X'(r)/K_X(r)),\\
   d\pi_{X,r}(l)&=\frac{2\sqrt\pi}{K_X(r)}
                   l^{-1/2}e^{-r^2l} n_X(1/(4l))\,dl .
 \end{aligned}
$$
$\pi_{X,r}$ 是概率。$A_X(1)$ 为切线上的连续实函数，沿伸缩有共同解析邻域。在 $r>0,\ 0<w<1/2$ 有
$$
 \boxed{\qquad
       \frac{P_X(r,w)}{wK_X(r)}
         =\delta_X(r)-\int A_X(w/(4l))\,d\pi_{X,r}(l)
                              + O(w^{\eta/2}) .
                 \qquad}                                           \tag{1}
$$
余项对切线和 $r$ 一致，可施任意固定次 $r\partial_r,w\partial_w$ 不改幂。因此 $P_X$ 到两端一致 Lipschitz（先除 $K_X(r)$）。写 $\mathcal D=w\partial_w$，有
$$
     -\frac{w}{K_X(r)}\partial_w^2P_X(r,w)
       =\int (\mathcal D^2+\mathcal D) A_X(w/(4l))\,d\pi_{X,r}(l)
                      + O(w^{\eta/2}) .                              \tag{2}
$$
右端允许按 $\log w$ 振荡。此处不从 Lipschitz 推出端点导数存在。

## 首项的证明

在小固定复扇区内，$u_a$ 由余弦传播分片，$j=0,1,\ldots$ 的长度上端为 $R_j=C2^j\sqrt{|a|}$，各片范数至多 $C e^{-c4^j}h_X(1/\sqrt{|a|})$，按[单磁支撑稿末节](scalar.md#Gaussian-的图上盖)用相对滑动幂即可。乘上 $Q$ 仍在相同带内，费用 $R_j^2$。因此 $A_X(a)$ 一致有界，扇区内全纯，固定一枚参数时连续性由 02 短带代表的强连续及长度有界连续演算给出。具体每片可先用长度光滑外截到两倍带。伸缩式用[换单位](../disk/inverse.md#精确的平均)，磁点与首项泛函的因子相消。楔实结构给实参数时为实。

对 $\Re a,\Re b>0$ 在上述小扇区内，$|a|\le|b|$，有
$$
 \left|\langle u_{\bar b},Q u_a\rangle
             -4a A_X(a)n_X(b)\right|
    \le C |a| h_X(1/\sqrt{|b|})^2 (|a|/|b|)^{\eta/2}.                \tag{3}
$$
确实在质量上端 $L_k=2^k/\sqrt{|b|}$ 的二幂环（$k=0$ 含低端），第 $j$ 片减首项后的范数至多
$$
 C R_j^2 e^{-c4^j}\frac{h_X(1/\sqrt{|a|})}{h_X(1/R_j)}
                     h_X(L_k)(R_j L_k)^\eta .
$$
$R_jL_k\le1$ 用短带 (1)，反之用普通范数、首项上盖及滑动幂。乘入另一槽的 $C e^{-c4^k}h_X(L_k)$，双和即得 (3)。所有估计也适用于相对小复邻域。

在线段公式代 $a=w/(4l),\ b=(1-w)/(4l)$。真实长度项用 (3)，将 $n_X(b)$ 换成 $n_X(1/(4l))$ 只花 $C w h_X(\sqrt l)^2$。参考导数项精确为
$$
       4ab\int m^2 e^{-(a+b)m^2}d\rho_X(m)
            =w(1-w)\,\partial_l n_X(1/(4l)).
$$
由磁谱规范及 Gaussian 积分，
$$
       2\sqrt\pi\int_0^\infty l^{-1/2}e^{-r^2l}
                    n_X(1/(4l))dl=K_X(r).
$$
按 $l$ 分部积分，参考项贡献 $w(1-w)K_X(r)\delta_X(r)$。又 $n_X(1/(4l))\asymp h_X(\sqrt l)^2$，故误差由同一积分支付。得到 (1)。在 $w$ 近零的相对复邻域用 Cauchy 估计，$r$ 导数用高斯衰减，离端点正距时直接用单条公式。得 (2)。

## 对数平均和低质量迹

$\pi_{X,r}$ 在 $r^2l$ 的对数坐标有一致有限一阶矩，来自滑动幂。因此 $L\ge1$ 时
$$
 \boxed{\quad
 \frac1L\int_{e^{-L}/2}^{1/2}\frac{P_X(r,w)}{wK_X(r)}\,\frac{dw}{w}
   =\delta_X(r)-\frac1L\int_{e^{-L}}^1 A_X(r^2 w)\,\frac{dw}{w}
       +O(1/L) .
      \quad}                                                        \tag{4}
$$
取同一 $X$ 下两个固定 $r$，两份 $A$ 的平均之差趋零。故只要左边对每个固定 $r$ 都趋零，即得该条切线二点为纯幂。此项不处理纯幂二点仍有高阶变化的可能。

按 02 [单磁零向迹 (2)][trace]的接触单位，令 $\mathcal U_\Theta(z)$ 取第二虚度 $z>0$，第一槽零向，$2b\lambda=M^2+z$。有
$$
 \begin{aligned}
   a_X(z)&=z^2\int_0^\infty t e^{-zt} A_X(t)\,dt,\\
   \big\|\mathbf1_{M\le u}\big(\mathcal U_\Theta(z)
                     -(\tfrac12+a_X(z))\Phi_X\big)\big\|
      &\le C h_X(u)(u/\sqrt z)^\eta,\qquad 0<u\le\sqrt z .           \tag{5}
 \end{aligned}
$$
在 $z=1$ 对 $Q u_t$ 用 (3) 证明中的单槽式，取 $L_k=u$，对 $t$ 以 $e^{-t}dt$ 积分，其余含 $M^2$ 的项直接估计。一般 $z$ 换单位。若 $A_X$ 为常数，$a_X$ 同值。反之由 Laplace 唯一性亦然。若 $X$ 固定且维数为 $d$，参考长度作用于热波给 $A_X=d-1/2$。一般切线尚未证明此量恒定。

[uniform]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
[exclude]: ../../20261211-ising-c4-03-even-channel/remote/exclude.md
[trace]: ../../20261211-ising-c4-02-entropy/front/magnetic.md
