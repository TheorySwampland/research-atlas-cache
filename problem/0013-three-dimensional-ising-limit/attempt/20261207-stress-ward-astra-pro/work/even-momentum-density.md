# 中间偶态的总切向动量在原单位剪切中留下磁接触密度

沿用原两窗，法向 $n$，平移方向 $q$，上窗的错位 $m=3R/2$。相邻两层间的物理转移为 $T=e^{-H}$，$S=e^{iP_q}$ 为切向一步平移，$M_x$ 乘该层点自旋。设 $\Phi$ 为下磁窗的奇态，$S^m\Phi$ 为上磁窗在上层坐标中的态。两内自旋间传播的是偶态。在其**总**切向动量上插入有界实偶乘子 $u(P_q)$。对切面方格 $x$ 定义带原格 Ward 因子的读数
$$
 J_R(x;u)=\gamma R\operatorname{Re}\big[
 \langle M_x\Phi,Tu(P_q)M_{x+q}S^m\Phi\rangle-
 \langle M_{x+q}\Phi,Tu(P_q)M_x S^m\Phi\rangle\big].
$$
$\gamma=\sinh(2\beta_c)/4$，原格一步剪切就是 $u=1$ 的整面和。以下顺序是固定格距先取远面元，再放缩。记 $D_R(u)=\lim_{|x|\to\infty}J_R(x;u)$；它也等于耗尽整面时每个格点的平均读数。对于两个正的互补乘子 $u_\pm(k)=(1\pm\cos k)/2$，精确有
$$
 D_R(u_\pm)=\pm\tfrac\gamma2[G(n)-G(n+2q)]\,\mathcal C_R.             \tag{1}
$$
而对任意 $0<a<\pi$ 的真谱投影 $u_a=\mathbf1_{[-a,a]}$，
$$
 D_R(u_a)=\tfrac{2\gamma}{\pi}\sin(a)F(a)\,\mathcal C_R+O_a(R^{-2}),
 \qquad D_R(1-u_a)=-D_R(u_a).                                        \tag{2}
$$
$F$ 是原格单自旋过一层后的单个切向动量密度，$\inf_{0<a<\pi}F(a)\ge c_\beta>0$。在正接触尺度，固定锐带和其补集在无限切面累加各给符号相反的面积极限。符号已在原磁窗确定。此前的[内根相对动量截断](cut-momentum-strip.md)在整面有有限的 Ward 极限；该动量指两个局部乘子转移给磁态的动量，它和偶态总动量之间相差一份外磁态动量。

## 过一层后的谱因子

以 $d\mu_f(E,p)$ 为 $\Phi$ 的能量和 $q$ 向动量正谱，另一切向动量已积分。令 $F(k)dk/(2\pi)$ 为单自旋谱按 $e^{-H}$ 加权后的同一切向边缘，其 Fourier 系数是 $G(jq+n)$。奇外态保留法向缓冲，由[外态谱锥及范数界 (5)](cut-transfer-cone.md)，$\int |p|^d\,d\mu_f\le C_d R^{-d}$ 对每个固定正整数 $d$ 成立，$\mu_f(R|p|>B)\le C e^{-cB}$。原接触为 $\mathcal C_R=R\int e^{-E}\sin p\sin(mp)\,d\mu_f$。直接有
$$
 D_R(u)=-2\gamma R\int e^{-E}\sin(mp)\,d\mu_f(E,p)
       \int_{-\pi}^{\pi}\sin k\,F(k)\,u(k+p)\,\frac{dk}{2\pi}.        \tag{3}
$$
动量相加按 $2\pi$ 周期。先对三角多项式验证：$S^j$ 同时平移右内自旋和整个上磁窗。远面元上的两内自旋与两磁端之间的协方差由 Lebowitz 两个跨组配对上盖，固定 $R,j$ 时趋零。两取向剩下的局部磁腿分别是 $G(n+(j+1)q),G(n+(j-1)q)$，共同磁因子是 $\langle\Phi,T S^{m+j}\Phi\rangle$。代入两份真谱得到 (3)。对锐投影，交叉谱矩的全变差受两侧 $T^{1/2}M_x\Phi$ 等向量的正谱和上盖。通过同一聚类，这些正谱在 $|x|\to\infty$ 的弱极限分别为 $F(k)dk/(2\pi)$ 与相应磁谱的卷积，有绝对连续密度。两个锐端点的邻域因而可在固定 $R$ 下去掉。$J_R$ 在固定 $R$ 时有一致上界，逐远面元极限即给切盘平均极限。

下面核对 $F$ 的正则性及严格下界。沿 $q$ 转移，将原单自旋的坐标法向移一步，给 $G(jq+n)=\int_0^1 t^{|j|}d\zeta(t)$ 的有限实有号测度；按 $q$ 镜，两态各为固定格层的单自旋，谱交叉测度的总变差受单点态正谱上盖。后者在 $t=1$ 无原子，因为 $G(jq)\to0$。于是 $F$ 是 Poisson 核 $(1-t^2)/(1-2t\cos k+t^2)$ 关于 $\zeta$ 的积分，在 $0<|k|\le\pi$ 实解析。将 $n$ 作为转移时间，[一层谱预算 (3)](flat-magnetic-estimate.md)给出以二维切向 Haar 归一的单点谱 $d\nu_{\boldsymbol k}(\lambda)$，满足 $\int(\lambda^{-1}-\lambda)d\nu_{\boldsymbol k}\le C_\beta$，几乎处处成立。记 $g(\boldsymbol k)=\int d\nu_{\boldsymbol k}$。对格层上任意有限和 $\sum b_i\sigma_i$，先选系数平方和较大的一种棋盘奇偶类，条件化其余所有自旋。同类站条件独立，每个方差至少为 $\operatorname{sech}^2(6\beta_c)$。全方差公式、Plancherel 给 $g\ge c_0=\operatorname{sech}^2(6\beta_c)/2$ 几乎处处。Cauchy–Schwarz 随即给
$$
 \int\lambda\,d\nu_{\boldsymbol k}\ge
 \frac{g(\boldsymbol k)^2}{C_\beta+g(\boldsymbol k)}
 \ge \frac{c_0^2}{C_\beta+c_0}.
$$
对第二个切向动量平均，利用上面的实解析性，得到 (2) 所用的逐点下界。特别 $G(n)-G(n+2q)=2\int\sin^2 k\,F(k)dk/(2\pi)>0$。

在 (3) 取 $u_\pm$，由 $F$ 偶及余弦加法公式立得 (1)。对 $u_a$，内积分是 $[-a-p,a-p]$ 上 $\sin k F(k)$ 的积分除 $2\pi$。在 $p=0$ 它为零；其导数为 $-\sin a F(a)/\pi$。在固定小邻域为奇解析函数，线性项以外是 $O_a(|p|^3)$。将线性 $p$ 换成 $\sin p$ 亦花三阶误差。用外磁态的三阶谱矩及紧外能尾即得 (2)。

## 增长切块及宽度为一个宏观动量单位的锐带

对 $u_\pm$ 还可在**原窗的任意固定宏观切块**上先送 $R$ 至无穷。实际上对任一 $x$，(1) 两边的差均满足
$$
 |J_R(x;u_\pm)-D_R(u_\pm)|\le C\delta_R\epsilon(cR)
                         (1+|x|/R)^{-2},\qquad
 \delta_R=\chi_R/R^2 .                                                \tag{4}
$$
取切面原点在两窗投影的固定宏观邻域。余项仅含 $j=0,\pm1$，局部自旋对的间距有界，上磁窗最多移动一步，仍有法向缓冲。应用[相邻根避让对有界程偶量的比较 (3)](fixed-root-cancellation.md)，每个磁端对的协方差至多 $C\epsilon(cR)a_l^2$，$a_l=\chi_l/l^3$，$l\asymp R+|x|$。乘回原磁窗总权 $O(R/a_R)$，用 $a_l\le C\delta_R/l$ 得 (4)。弱分支即使用 $\epsilon\le1$ 也趋零。沿 $\mathcal C_R\ge c>0$ 的记录，正面积切块中的两个实际有向读数均有确定的面积首项，符号相反，每个的幅度为 $\Theta(R^2)$。在所有这些面元上先相加才恢复原单位剪切。

若正 Coulomb 分支成立，记 $A_c=\lim_{j\to\infty}jG(jq)>0$。对任意固定 $b>0$，在原非零接触尺度还有
$$
 D_R(\mathbf1_{|P_q|\le b/R})=
      \frac{4\gamma A_c b}{\pi}\,\frac{\log R}{R}\mathcal C_R
          +o_b(\log R/R).                                            \tag{5}
$$
这里 $D_R$ 仍先取整面平均，公式不要求对锐窗在固定宏观切块上换序。沿 $q$ 的镜正性使 $j\ge0$ 时 $G(jq+n)$ 非增，红外上盖给 $G(jq+n)\le C/(1+j)$。对其余弦级数从 $j\sim1/|k|$ 起作 Abel 求和，尾为 $O(1)$；前段把 $\cos jk$ 换为一也只花 $O(1)$。由[正分支的磁二点及固定格移](fixed-shift-spectrum.md)，$jG(jq+n)\to A_c$。于是 $F(k)/\log(1/|k|)\to2A_c$，且 $F(k)\le C\log(2+1/|k|)$。在 (3) 置 $v=Rp,w=Rk$。对有界 $v$，内积分乘 $R^2/\log R$ 一致趋于
$$
        \frac{2A_c}{2\pi}\int_{-b-v}^{b-v}w\,dw=-\frac{2A_cb}{\pi}v .
$$
用对数上盖在固定 $w$ 紧集先得 $L^1$ 收敛，即可对移动的积分端点一致。对所有 $v$，同一乘积绝对值至多 $C_b(1+|v|)$，因为宽 $2b/R$ 的任一区间内 $F$ 积分至多 $C_b(\log R)/R$。外磁态的指数尾可在取 $R$ 极限后去掉。最后以 $R\sin p$ 代 $v$ 的代价为 $O(R^{-2})$，证明 (5)。

这些面积项来自两内自旋彼此配对、两磁端彼此配对的磁矩。按取向在无过滤的 $T$ 中这份磁矩逐面元相消，既定的四点连通缺额仍是 $rN_1-\mathcal C_R$。即使把偶态总动量窗口缩到 $b/R$，直接在无限切面只保留该谱投影仍保有式 (5) 的面积项。若沿此谱变量继续求缺额，必须先在同一投影内扣去 (3) 所给的磁矩，再估计余下的带符号和。

## 一片原通量已为绝对小量的远环

在正 Coulomb 分支，极窄的**光滑**偶态动量窗还可直接在一个明确的有限远区取出。固定非零实偶 $\phi\in C_c^\infty(\mathbb R)$，$0\le\phi\le1$，令 $u_R(k)=\phi(Rk)$（按周期延拓）。取 $L=\lceil R^{3/2}\log R\rceil$，$\mathcal A=\{x:L\le |x|_\infty<2L\}$。在原非零接触记录上有
$$
 \begin{aligned}
 \sum_{x\in\mathcal A} J_R(x;u_R)
 &= |\mathcal A|\frac{\log R}{R}
    \left[\frac{2\gamma A_c}{\pi}\!\left(\int_{\mathbb R}\phi\right)
                    \mathcal C_R+o(1)\right],\\
 \left|\sum_{x\in\mathcal A}
           [J_R(x;u_R)+J_R(x;1-u_R)]\right|&=O((\log R)^{-2}).
 \end{aligned}                                                        \tag{6}
$$
因此在这一个原磁窗、原归一化的有限切环，两份正谱乘子分别给出正负 $\Theta(R^2\log^3 R)$，完整带符号剪切的绝对值趋零。

第一行的系数沿用 (5) 的计算，把 $[-b-v,b-v]$ 的指示换成 $\phi(w+v)$。偶性给 $\int w\phi(w+v)dw=-v\int\phi$。要将整面密度传到 $\mathcal A$，记 $d_R(j)$ 为 $u_R$ 的 Fourier 系数，则 $|d_R(j)|\le C_N R^{-1}(1+|j|/R)^{-N}$。在 $|x|\ge L$、$|j|<L/4$，$S^j$ 平移的局部对与两外磁端之间的四个跨组距离仍全部 $\gtrsim L$。Lebowitz 协方差上盖与滑动红外给
$$
 |J_R(x;u_R)- D_R(u_R)|\le C R^2\delta_R/L^2 + C_N R(R/L)^N.
$$
第一项因每对远磁腿各至多 $C\delta_R/L$，原磁权为 $O(R/a_R)$，$a_R=\delta_R/R$，且 $\sum_j|d_R(j)|\le C_\phi$。第二项取 $|j|\ge L/4$，局部乘子范数为一，外态范数一致有界，施加 Fourier 尾即可。取 $N=6$ 后右边为 $o((\log R)/R)$，在整个环一致。第二行中的两个乘子精确相加为一；[原完整剪切的空间尾 (5)](translation-current-estimate.md)至多 $C R\chi_R/L^2$，甚至允许在 $\mathcal A$ 内对原面元逐个取绝对值。式 (6) 无需估计投影后任一单独部分在无限切面的有号总和。
