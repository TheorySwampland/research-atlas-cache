# 用负转移的固定输出读短长度逃逸

沿用[重原子 (1)–(4)](heavy.md)及其前提，采用 02 [有界位置乘子的强连续性 (1)](../../20261211-ising-c4-02-entropy/infinite/operator.md)、[单磁长度支撑 (1)–(2)](../light/scalar.md)与[零长度排除 (1)](../midpoint/exclude.md)。本页只假定同号环带上盖 $A(d)\le C d^a$ 于某个 $a>4\delta$，其中 $\delta=\beta-1/2$。不设极点系数条件。

## 一份固定内部向量

若所取切线上线段内部缺陷不恒为零，则存在一枚翻号奇内部向量 $v$，对 $\delta<s<1-\beta$ 有 $v\in\operatorname{Dom}M^s$。设
$$
    g(h)=\|\mathbf1_{\Lambda\le h} v\|,\quad
      W_*=\sup_x\mu(\{x\}),\quad m(h)=\sqrt{hK_X(h)} .
$$
有某个 $\epsilon,\zeta>0$ 使
$$
  \boxed{\begin{aligned}
       &\langle J1,v\rangle\ne0,\qquad
          \lim_{h\downarrow0}m(h)g(h)=\infty ,\\
       &\left\|\mathbf1_{\{\Lambda\le h,\ W_*\le1-h^\zeta\}}v\right\|
                             \le C h^{\delta+\epsilon}.
  \end{aligned}}                                                     \tag{1}
$$
$J1$ 是磁波的负图向量。与[红外检验 (2)–(4)](../light/residue.md)不同，此处的 $v$ 属于整份内部空间，来自正长度应力波上的一次降频。若可在无穷小的一列上得到 $g(h)=O(1/m(h))$，即使常数不小也足够排除缺陷。

用[重原子稿](heavy.md#环带和重原子)的 $j,u_*$，取
$$
             v=\int\overline{j(b',Y')}\ u_*(b',Y')\,db'\,dY'/b'.
$$
其质量图由[负磁窗 (5)](negative.md#共同频带的加强)给出。第二行用[重原子 (2)](heavy.md#环带和重原子)，因 $W_*$ 与 $\Lambda$ 不受外部质心平移影响，直接用 Cauchy 即可。第一行的非零配对见[两团定位稿 (1)](capture.md#一组固定的测试)。

选 $\gamma$ 为实偶光滑概率密度，支在 $(-1,1)$。写 $v_h=J[\widehat\gamma(hN)]$，则 $v_h$ 支在 $\Lambda\le h$，$\|v_h\|\le C m(h)$。有
$$
            \|\mathbf1_{\{W_*>1-h^\zeta\}}v_h\|=o(m(h)).
                                                                    \tag{2}
$$
事实上在 $X^{[1/h]}$ 上，$v_h/m(h)$ 是固定质量测试 $J[\widehat\gamma(N)]$，$W_*$ 不变，长度至多一。此测试沿任何收敛的切线列强收敛，精确说是乘任意一枚固定归一的外部光滑紧支 $b,k$ 窗以后。可先在 $N$ 处截大端用共同的单磁 Schwartz 测试，因 $N^2=2ab-k^2$，$\widehat\gamma$ 偶，且 $b$ 与零有距；其余由磁谱共同上盖控制。

在新单位下若 $W_*>1-h^\zeta$，主原子离零至多 $C h^{\zeta/2}$，由方差和质心。给定任意固定 $r>0$，取实连续 $f_r$ 在 $[-r,r]$ 为一，支在 $[-2r,2r]$，取值于 $[0,1]$。该事件在长度至多一处的投影小于等于 $2\mu(f_r)$，当 $h$ 充分小时成立。沿收敛的切线列，用 02 有界位置强连续性将固定 $r$ 的期望送到极限切线。再送 $r\downarrow0$，由[位置零集 (2)](../../20261211-c4-06-exterior-response/scalar/atom.md#一枚位置)和零长度排除有 $\mu(\{0\})=0$。紧性即得 (2)。因而
$$
      0<c\le|\langle v_h,v\rangle|
               \le C h^\epsilon+o(1)\,m(h)g(h).
$$
首个下界来自 $v_h\to J1$ 在 $M$ 的负 $s$ 阶图收敛。证得 (1)。

## 取一列短长度

存在 $h_i\downarrow0$，对每个固定 $R\ge1$ 和充分大的 $i$，
$$
                g(Rh_i)\le C R^\delta g(h_i) .
                                                                    \tag{3}
$$
取 $m(h)g(h)$ 在 $[h',1]$ 的上确界的半近似点 $h_i$，先送 $h'\downarrow0$ 再取子列。由 (1) 这些点趋于零，滑动上幂给 (3)。以下在换单位前写公式，实际读 $M_i=h_i M$，$\Lambda_i=\Lambda/h_i$，$\mu_i(f)=\mu(f(\cdot/h_i))$，即切线 $X^{[1/h_i]}$ 上的标准单位。

取 $v_i=\mathbf1_{\{M\le1/h_i\}}v$，光滑实窗 $\chi$ 在 $[0,1]$ 为一、在 $[2,\infty)$ 为零且 $0\le\chi\le1$。置
$$
              z_{i,R}=\chi(\Lambda_i/R)v_i/g(h_i).
$$
对任一固定 $R\ge1$ 有
$$
 \boxed{\begin{aligned}
  1 &\le\liminf_i\|z_{i,R}\|\le\limsup_i\|z_{i,R}\|\le C R^\delta ,\\
  \limsup_i\|M_i z_{i,R}\|&\le C R^{\delta-1},\\
  \lim_i\|\mu_i(f) z_{i,R}-f(0) z_{i,R}\|&=0
                          \qquad(f\in C_b(\mathbb R)).
 \end{aligned}}                                                      \tag{4}
$$
这里每个固定 $R$ 的序列与任意强收敛的标准单位内部测试的配对趋于零。即使统一有限质量及长度也没有由本式得到强预紧。

确实 $\|v-v_i\|+\|M_i^2 v_i\|\le C_s h_i^s$，除以 $g(h_i)$ 后趋零。故首行由 (3)，再由[长度型 (3)](../../20261211-ising-c4-02-entropy/review/internal.md#无界抛物线)有
$$
   \|M_i z_{i,R}\|^2
       \le \frac{\|M_i^2 v_i\|}{g(h_i)}\|z_{i,R}\|
         +\frac{\|\chi'\|_\infty^2}{R^2}
            \frac{\|\mathbf1_{R\le\Lambda_i\le 2R}v_i\|^2}{g(h_i)^2}.
$$
此处 $\Gamma_{\chi(\Lambda_i/R)}=R^{-2}|\chi'(\Lambda_i/R)|^2$，因为对 $\Lambda^2$ 的二重对易子平方梯度为 $4\Lambda^2$。用 (3) 即得第二行。末行用 (1) 在 $2R h_i$ 的上盖，异常集的范数除以 $g(h_i)$ 趋零。其余谱点的主原子离零在新单位至多 $C_R h_i^{\zeta/2}$，余质量趋零。最后对固定 $f_r$，$z_{i,R}$ 可以用 $\mu_i(f_r)z_{i,R}$ 换掉，普通范数误差趋零；把乘子移到任意强收敛的标准单位测试上，先取列极限再送 $r\to0$，即得所说的弱消失。这里也可先乘固定外部单位波消除不同切线的标架选择。

## 余下的限制

沿一条足够慢的对角列 $R_i\to\infty$，可在 (4) 内使 $M_i$ 的范数趋零，且位置概率在固定有界连续测试上仍只读零。对角时只需对可数个 $f_{1/n}$ 逐一满足，因概率为正且质量一，便足够处理所有有界连续测试。注意 $\Lambda_i$ 的上盖为 $2R_i$，随列增长。即使 $R$ 固定，(4) 末行也不许用 $x^2$ 代 $f$，因为极小一份质量可在越来越远的位置携带整个二阶矩。由[真空零壳排除](../../20261211-ising-c4-07-radial-comparison/massless/fiber.md)也不能排除这种强收敛测试不可见的序列。
