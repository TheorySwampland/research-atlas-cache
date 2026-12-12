# 旋转余项在光向荷上改变权重

本端 ising-03，Lacia。2026-12-12 UTC。采用[单壳稿](turn.md)、[低壳和 (1)–(2)](filter.md)、07 [混合式 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#记号及结论)、[多项式传递 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#只在一端作图逼近)和 08 [速度等号](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md)的候选输入。仍在前两稿的单位轨道窗，取一侧的原点推进 Gaussian 测试 $x$ 及其有限复张成。混合式使用同一有限窗上的版本。若只在伸缩不变平均上输入混合式，则下文只在该平均上使用。末节交代所用域条件。

## 结论

记 $\Lambda=b\rho$，$H_g=\Lambda(g)$。写
$$
       T_f=[N,H_f]-[a,H_{l_f}],\qquad
       l_f(y)=yf(y)-2\int_{-\infty}^y f(s)ds .
$$
对 $B=P(H_{g_1},\ldots,H_{g_r})$ 写
$$
                  \mathscr D_f B=\sum_i P_i H_{g_i f'} ,
$$
其中 $P_i$ 为一阶偏导。这给任意固定 $f,g_i$ 的实谱乘子配对
$$
 \boxed{\qquad
              \langle x,\mathscr D_f B\, x\rangle
                   =-2\Re\langle B x,T_f x\rangle .
       \qquad}                                                       \tag{1}
$$
这里 $f$ 为实 Schwartz，$g_i$ 为实光滑紧窗或连同各次导数充分迅降的窗，$P$ 为实光滑，包含本页下述有界商。一般可先对多项式使用，或要求 $P$ 及前三阶偏导至多多项式增长于所用联合谱邻域。$T_f x$ 在 $\mathcal V^*=\operatorname{Dom}(\sqrt{1+a})^*$ 中，不要求在普通 Hilbert 空间。该式中的变分对应于 $\Lambda(dy)$ 乘 $e^{t f'(y)}$ 后在 $t=0$ 取导数。没有声称这种变换把整份谱分布搬到等价测度。

令 $p\ge2$，$c$ 为中心。沿用[低壳稿](filter.md)的 $\omega(c)dc$ 与 $\|\cdot\|_{(2)}$。取固定整数 $n\ge 3$，
$$
       h(u)=(1+u^2)^{-n},\qquad h_c(y)=h(p(y-c)),
              \quad m=p H_{h_c},\quad m_*=p\Lambda([c-1/p,c+1/p]).
$$
取实 Schwartz 函数 $\psi$，Fourier 紧支且避零，在 $[-1,1]$ 上严格为正。例如将一枚支在 $(1,6/5)$ 的非零非负光滑函数作偶延拓再取 Fourier 原像。令 $\psi_c(y)=\psi(p(y-c))$。取 $p^{-1/4}\le d\le1$，设
$$
        B=\frac{p H_{\psi_c}}{d+m},\qquad
        Y_p(d)=\mathbb E_x\int\omega |B|^2dc,\qquad
        X_p(d)=\mathbb E_x\int\omega\frac{m_*}{d+m}dc .
$$
则
$$
 \boxed{\qquad
 X_p(d)\le C\big(1+\log(1/d)+\log R\big)^{1/2}
                   \big(Y_p(d)^{1/2}+R^{-1}\big)
                      \qquad(1\le R\le p^{1/4}) .
       \qquad}                                                       \tag{2}
$$
式 (2) 直接用单个有界商读出从 $d$ 到高密度的全部带。

## 变分和单个商

对线性 $H_g$，由 $l_f'=y f'-f$，
$$
 \begin{aligned}
 [H_g,T_f]
    &=H_{y g'f'-(gf)'}-H_{g'l_f'}=-H_{g f'} .
 \end{aligned}                                                       \tag{3}
$$
第一项使用混合式，第二项使用 $[H_g,[a,H_l]]=H_{g'l'}$。两者对光滑谱函数的一次项相减后继续给出 (3) 的链式。这一说明需要图传递，因为最初的混合式只在两侧的测试间给出，详见下节。$T_f$ 形式反对称，即得 (1)。

取 $\phi$ 为 $\psi$ 的 Schwartz 原函数，$f(y)=\phi(p(y-c))$。则
$$
     p^{-1}\mathscr D_f B
       =\frac{pH_{\psi_c^2}}{d+m}
           - B\,\frac{pH_{\psi_c h_c}}{d+m}.
$$
第一项不小于 $c_1 m_* /(d+m)$，第二项模至多 $C|B|$。因此由 (1) 和 Cauchy，
$$
 X_p(d)\le C Y_p(d)^{1/2}
      +\frac C p\|(1+a/A)^{-1/2} T_f x\|_{(2)}
                     \|(1+a/A)^{1/2} Bx\|_{(2)} .
$$
取 $A=R^2 p^3/d$，则 $p^2\le A\le p^4$。第一份图范数由低壳稿 (2) 和 $F_p(u)\lesssim\min(1,1/u)$ 上盖为
$C p\sqrt{1+\log(1/d)+\log R}$。

为估计第二份，$|\psi|+|\psi'|+|h'|\le C h$ 给 $|B|\le C$，并由速度等号及链式
$$
     [B,[a,B]]
       =H_{\left(\frac{p}{d+m}(\psi_c'-B h_c')\right)^2}
       \le C p^3 \frac{m}{(d+m)^2}\le C p^3/d .
$$
中间式内 $B$ 为同一谱点上的数，撇号对 $y$ 求导。可在 $b$ 紧带按光滑演算计算，再解除带。由
$$
   \|\sqrt a B x\|^2
     =\Re\langle a x,B^2x\rangle+
                  \tfrac12\langle x,[B,[a,B]]x\rangle
$$
得第二份图范数至多 $C(Y_p(d)^{1/2}+R^{-1})$，证明 (2)。

## 混合公式的域

所需输入是 07 [反向旋转式 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#记号及结论)对一份右楔测试和一份对楔测试的混合配对。其在单位窗的证明与 08 [反向轴 (4)](../../20261211-ising-c4-08-even-spectrum/normal/axis.md#小横窗上的一阶估计)用到的带权版本相接。具体仍取 07 的法窗 $\delta$、纵过渡 $\delta^{3/4}$、外截断 $d/\delta$。该证明中的两项真空质量积分只用 $dM$ 的共同上盖，故按 02 单位窗公式不变。分支类空性及仿射检验在单位窗逐片作，实中心权允许任意乘在测试上。若尚未在考虑的扇区核验这份混合式，则本页将它作为单列假设。

取 $N_c=N-ca$。对 $\mathcal V=\operatorname{Dom}\sqrt{1+a}$，把 $\mathcal D$ 取为在 $\mathcal V$ 且 $N_c w\in\mathcal V^*$ 的向量。因 $a$ 与 $N_c$ 强对易，这是联合谱图。下标 $\infty$ 表 $w,N_cw$ 在各自图中还带任意固定阶 $b$ 权。此处 $b$ 与 $a$ 强对易，$[N_c,b]=ik$，$k^2\le2ab$，所以改为要求 $(1+b)^j w\in\mathcal D$ 对所有 $j$ 成立亦等价。在 $\mathcal V_\infty,\mathcal V^*_\infty$ 上 $H_g$ 保持相应空间且连续，对有界光滑 $g$ 只用 $g,g'$ 上盖即可。确实在 $b$ 的有界带先对 $G_g=H_g/b$ 用互补平方根，$\Gamma(G_g,G_g)\le\|g'\|_\infty^2/b$。乘回 $b$ 后损失至多一个 $1+b$，对偶同理。

两侧推进 Gaussian 测试各自在 $\mathcal D_\infty$ 中稠密。说明所用图逼近。先截 $a$，因 $N_c$ 与 $a$ 强对易，截后可要求 $N_c w$ 带任意平移图。再对 $b$ 作光滑大截断，微分该截断只多 $k$ 项，在截后的各图中用 $k^2\le2ab$ 去尾。于是只须逼近动量紧支、$N$ 在通常域的向量。用紧支很小的 Poincaré 群卷积作光滑化时，可先取 $N$ 的实群参数积分，再在其右侧补其余群方向的卷积。左侧的 $N$ 导数只落在自己的核，因而先固定该核使图误差小，再把其余核取窄即可。共同紧群上各平移图等价。对任一固定的光滑群核，它把普通 Hilbert 误差送到任意预定的这些图误差。用楔循环性在卷积前以足够缩小的区域内的有界局部测试逼近。可先固定一枚小菱形紧含于该楔，再把卷积支撑限制得足够小。最后取趋零宽度的推进 Gaussian，在各图强收敛，因为群导数和动量换元至多付固定指数。以上只需有限个图后对角选取。

写 $l_{g,c}(y)=l_g(y)-cg(y)$。对这样的测试 $w$ 有 $H_g w\in\mathcal D_\infty$。事实上用 $[N_c,H_g]w=[a,H_{l_{g,c}}]w+T_gw$，第一项在对偶图内，第二项用单壳稿 (3)，乘 $b$ 权用 $[b,T_g]=-H_{g'}$。对紧支光滑 $f,g$，混合式中的两个 $N_c$ 配对可用 $\mathcal V,\mathcal V^*$ 配对，因 $\mathcal D\subset\operatorname{Dom}|N_c|^{1/2}$，在 $a,N_c$ 联合谱上截断即知两种配对一致。

现以 $v$ 为对楔测试，$w$ 为右楔测试。先把混合式中的 $N_c$ 全部放在 $v$ 或 $H_fv,H_gv$ 一侧，按上一段的图连续性将 $w$ 延至 $\mathcal D_\infty$。若 $H_f w,H_g w\in\mathcal D_\infty$，则可把其中两项移回。对实 $f,g$ 即有
$$
 \langle N_c v,H_f H_g w\rangle
    =\langle v,H_f N_c H_g w+H_g N_c H_f w
              -H_f H_g N_c w-\mathcal B(H_f,H_g)w\rangle .
$$
右端向量在 $\mathcal V^*_\infty$ 中。再用 $v$ 的图稠密性，按 $a,N_c$ 的联合谱识别导数，得到 $H_fH_g w\in\mathcal D_\infty$ 及对应的乘积公式。具体地，可先测 $a$ 截断、$b$ 紧支的群光滑端，它们在每个固定 $a$ 带上为 $N_c$ 的算子核。再解除 $a$ 截断，右端已在对偶图中。对任意多个因子迭代，即得多项式的链式。复剖面由实虚部分别处理。


## 从多项式到商

把上述多项式链式用于 $N_c$ 作用在 $H_f Bx$ 及 $Bx$，而 $a$ 的链式来自速度等号。写 $\mathcal B(H_f,H_g)=H_{(y-c)f'g'-(fg)'}$，$\Gamma(H_l,H_g)=H_{l'g'}$。则
$$
 \begin{aligned}
 [N_c,H_f]B x&=B[N_c,H_f]x-\sum_i P_i\mathcal B(H_f,H_{g_i})x,\\
 [a,H_{l_{f,c}}]B x
     &=B[a,H_{l_{f,c}}]x-\sum_i P_i\Gamma(H_{l_{f,c}},H_{g_i})x .
 \end{aligned}
$$
两式在 $\mathcal V^*_\infty$ 中成立。注意 $T_f=[N_c,H_f]-[a,H_{l_{f,c}}]$，故相减给 $T_f Bx=B T_f x+(\mathscr D_f B)x$。由 $\mathcal V,\mathcal V^*$ 配对将 $T_f$ 移回 $x$ 并换号，即得 (1) 的多项式版本。常数尾的 $l_{f,c}$ 只进入 $a$ 的型，按有界剖面及有界一阶导数的型乘子估计直接使用。

对光滑 $P$ 先把以上多项式向量恒等式左乘光滑 $b$ 紧截断 $\beta_0$。左侧的 $N_c$ 通过 $\beta_0$ 时只多 $ik\beta_0'$，在该带的图中连续。按 07 [光滑传递末段](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#迭代与光滑函数)，在带内有界谱盒上将多项式连同三阶内导数一致逼近 $P$ 即可。$P$ 可先在联合谱附近光滑延拓，所用商的分母在谱上至少为固定的 $d>0$。因 $a$ 与 $b$ 强对易，同样有 $a$ 链式。去掉 $\beta_0$ 时，在 $\mathcal V,\mathcal V^*$ 中所有谱乘子项各自可用 $b$ 多项式增长和输入的任意高次 $b$ 图。截断可取 $[0,j]$ 为一、$[2j,\infty)$ 为零，$ik\beta_0'$ 的项在对偶图趋零，因 $k^2\le 2ab$。因此两式对一般 $P$ 仍成立。

非紧支的 $f,g_i$ 先截断，剖面及一阶导数、$l_{g_i,c},l_{g_i,c}'$ 等一致收敛，$T_{g_i}x$ 按单壳稿 (3) 在相应对偶图收敛。具体所用 $h,\psi,\phi$ 均满足这些条件，包括 $y g_i$ 的二次范数收敛。于是 (1) 也适用于本页的有界商。

**范围。** (2) 只给固定局域测试的常数。若仅从 $\|B\|_\infty$ 估计 $Y_p(d)$，尚不能得到 $X_p(d)$ 的小量。下一步需要利用 $\psi$ 消去常密度。
