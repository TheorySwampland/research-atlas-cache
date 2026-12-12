# 任意纵窗上的横荷能量

Lacia。沿用题定临界最近邻三维 Ising 自由态的实际切线列、t16w [两端 (1)–(2)][ends] 的能量紧超积与候选输入。再用原列的 [08 饱和式 (3)][sat]、[02 内部式 (1)–(2)][internal]、[07 余弦传播 (3)][wave]。本页与 [07 两段横轴][osc] 用的是同一份有侧对易。以下结果处理任意横窗和纵向 Borel 系数，免去 t16w [纵向对角 (3)][bracket] 的角速率条件，而且保留两个无穷端点。未对只剩一站的谱给出新排除。

## 结论

在 $0\le b\le B<\infty$ 内读实验室慢纵位置 $\xi\in\overline{\mathbb R}$、横位置 $y$ 的交换正算子值测度 $\widetilde\rho$。法向正生成元为 $a$。令
$$
    \mathcal V=\operatorname{Dom}\sqrt a,\qquad
    E(\psi)=\|\sqrt a\,\psi\|^2,\qquad
    H_{\chi,g}=\widetilde\rho(\chi(\xi)g(y)),\qquad H_g=H_{1,g}.
$$
$\chi$ 为任意有界 Borel 实函数，$g$ 为任意实光滑紧支函数。对两个保 $\mathcal V$ 的有界交换自伴元 $F,G$，记
$$
        \Gamma(F,G)=[F,[a,G]],\qquad \Gamma(F)=\Gamma(F,F)
$$
按型理解。这里**不**带 $1/2$，故 $e^{-itF}ae^{itF}$ 中 $t^2$ 的系数为 $\Gamma(F)/2$。

所有 $H_{\chi,g}$ 保持 $\mathcal V$。其 $\Gamma$ 为有界算子，满足
$$
 \boxed{\begin{aligned}
    \Gamma(H_{\chi,g},H_{\eta,l})
            &=\Gamma(H_{\chi\eta,g},H_l),\\
    0\le\Gamma(H_{\chi,g})&\le\|\chi\|_\infty^2 H_{(g')^2}.
 \end{aligned}}                                                     \tag{1}
$$
对每个 $g$，$S\mapsto\Gamma(H_{\mathbf1_S,g})$ 是纵轴紧化上的正算子值测度。所有这些 $\Gamma$ 与所有 $H_{\eta,l}$ 对易。对 $F=H_{\chi,g}$，
$$
 \boxed{\begin{aligned}
 E(e^{itF}\psi)&=E(\psi)+t\langle i[a,F]\rangle_\psi
                             +\tfrac12t^2\langle\Gamma(F)\rangle_\psi,\\
 \|\sqrt a\,e^{itF}\psi\|&\le
          \|\sqrt a\,\psi\|+
                    |t|\,\|\chi\|_\infty\|\sqrt{H_{(g')^2}}\psi\|/\sqrt2 .
 \end{aligned}}                                                     \tag{2}
$$
若 $F,G$ 的纵系数支撑不交，还有
$$
         E(e^{iF+iG}\psi)+E(\psi)
                   =E(e^{iF}\psi)+E(e^{iG}\psi).                    \tag{3}
$$
对任意有限个不交组，即使它们的横窗不同，能量增量都直接相加。下文不要求超积的总二次项仍等于 $H_{(g')^2}$，也没有把 (1) 右侧自行换成 $H_{\chi^2,(g')^2}$。

## 半轴恒等式怎样给出域

先给独立的 Hilbert 空间引理。取 $Z=e^{iua}$，$u>0$。有两个交换酉 $U,V$，令 $W=UV$。假设对所有 $u>0$，
$$
                              [Z U Z^*,V]=0 .
$$
只要 $\psi,W\psi\in\mathcal V$，就有
$$
 \boxed{\quad U\psi,V\psi\in\mathcal V,\qquad
                 E(U\psi)+E(V\psi)=E(W\psi)+E(\psi).\quad}         \tag{4}
$$
设 $A=U^* Z U,\ D=V^* Z V,\ C=W^* Z W$。由交换有 $C=A Z^* D$，故
$$
                            A=C D^* Z.
$$
取 $\psi$ 的矩阵元和虚部，将 $A-D^*$ 留在左侧。右侧为 $(C-1)+(Z-1)$ 的虚部及三项余量的虚部。三项分别为
$$
    (C-1)(D^*-1),\qquad (D^*-1)(Z-1),\qquad (C-1)D^*(Z-1).
$$
以 $\epsilon^{-1}e^{-u/\epsilon}du/u$ 积分。先从 $\delta>0$ 起积，再令 $\delta\downarrow0$。对单个酉群的虚部，标量乘子为
$$
     w_\epsilon(x)=\epsilon^{-1}\arctan(\epsilon x),\qquad x\ge0.
$$
确实可对 $x$ 微分后从零积分恢复。起点 $\delta$ 的截断乘子一致受 $C/\epsilon$ 控制，只须在 $u x=1$ 处分开并对后段用单调振荡积分。故单项可各自取谱极限。写 $D_\epsilon=\langle V\psi,w_\epsilon(a)V\psi\rangle$，有
$$
    \|(D^{\pm1}-1)\psi\|\le C(1+u/\epsilon)\sqrt{\epsilon D_\epsilon},
$$
由 $|e^{iux}-1|^2\le C(1+u/\epsilon)^2\arctan(\epsilon x)$ 即得。另两种差分对 $\psi$ 的范数至多 $C\sqrt{u\,E(W\psi)}$、$C\sqrt{u\,E(\psi)}$。因此三项余量可绝对积分，总上盖为
$$
         C\sqrt{(E(W\psi)+E(\psi))D_\epsilon}
                            +C(E(W\psi)+E(\psi)).
$$
左侧为 $\langle U\psi,w_\epsilon(a)U\psi\rangle+D_\epsilon$，故两项有共同上盖。令 $\epsilon\downarrow0$ 得到所需域。此时三个差分皆为 $o(\sqrt u)$，用谱支配即可。回到矩阵元的虚部除以 $u$ 取极限给 (4)。这一步也可将 $u$ 全部反号。

## 总剖面在超积的二次项

在原列，$T=H_g$ 的二次项为 $H_{(g')^2}$，即 $\Gamma(T)=H_{(g')^2}$。在 $b$ 有界带上，原列能量上盖和相位的传递、截断能量的下半连续性给超积中
$$
 \begin{split}
   \|\sqrt a\,e^{itT}\psi\|&\le\|\sqrt a\,\psi\|+
                     |t|\|\sqrt{H_{(g')^2}}\psi\|/\sqrt2,\\
   E(e^{itT}\psi)+E(e^{-itT}\psi)&\le
                2E(\psi)+t^2\langle H_{(g')^2}\rangle_\psi .
 \end{split}                                                        \tag{5}
$$
具体先取 $a$ 有界带上的代表。$H_g$ 在该带的输入上有共同半阶图上盖，故其酉按原列传递，右侧的有界乘子也如此。左端先以 $\min(a,L)$ 测，再令 $L\to\infty$。最后对 $\psi$ 作能带逼近。$T$ 保图由第一式及 $[-B\|g\|_\infty,B\|g\|_\infty]$ 上恒等函数的光滑紧支延拓作 Fourier 积分得到。

要从 (5) 得到二次多项式，还要消去三重对易子。在原列 $\cos(r\sqrt a)$ 相对 $T$ 的谱支撑扩张至多 $|r|\sqrt{B/2}\|g'\|_\infty$，用 [07 余弦传播 (3)][wave]。所以
$$
            \|\operatorname{ad}_T^3\cos(r\sqrt a)\|
                                 \le C_{B,g}|r|^3 .
$$
取长度 $|r|(1+\sqrt{B/2}\|g'\|_\infty)$ 的等宽谱分段，只有固定条数的邻对角块。在每块两端从 $T$ 减去同一分段中心，各付 $O(|r|)$，最后沿每条对角线按正交直和取上盖。所有有界因子保能量紧，故此界传给超积。在 $\mathcal V$ 的两槽用 $2(1-\cos(r\sqrt a))/r^2$ 趋于 $a$，得三重对易子为零。$T$ 保图，故可在图上对指数级数展开，给出 (2) 第一式对 $T$ 成立。由所有 $t$ 上的非负性和 (5) 第二式，
$$
                   0\le \Gamma(T)\le H_{(g')^2}.
                                                                    \tag{6}
$$

## 一次纵切口与有限分割

取任一初段及其补集，在这两份纵窗上把 $H_g$ 分作 $T=L+R$。对 $U=e^{itL},V=e^{itR}$，[两端 (2)][ends] 正给 (4) 所需的半轴交换，移过公共平移即可。因此两份指数保图，费用由 (4)–(5) 一起控制。按固定 $B,g$ 取谱上的恒等函数作 Fourier 积分，得 $L,R$ 本身也保图，费用对切口一致。每个纵区间读数是两个初段之差，故也保图。对两段互不交的读数，横窗可各取不同，(4) 再次适用。也可直接对有侧交换取型导数，得 [分离项 (4)][split] 的零交叉项。

取任意有限有序分割，写 $F_j$ 为各段上同一横窗 $g$ 的读数。$U_j(t)=e^{it F_j}$ 在 $\mathcal V$ 图上有整的指数级数。按 (4) 逐段合并，
$$
    E\big(\prod_j U_j(t_j)\psi\big)
            =E(\psi)+\sum_j D_j(t_j),\qquad
       D_j(t)=E(U_j(t)\psi)-E(\psi).
$$
右端各函数皆实解析。任意固定 $t_j$ 后同时加 $s$，由总荷项的结论，所得为 $s$ 的二次以下多项式。因此 $\sum_j D_j'''(t_j)=0$，各 $t_j$ 独立可取，故每项为常数。每个 $E(\psi)+D_j(t)$ 在整根实轴非负，三次项必为零。得到
$$
       0\le \Gamma(F_j),\qquad \sum_j\Gamma(F_j)=\Gamma(T).
$$
同时 $\Gamma(F_j)$ 与 $F_j$ 对易，因三重对易子为零。用任意实线性组合的横窗代入，三重对易子的对称性及极化给出全部同段的对易。和异段的对易由零交叉项及各荷交换得到。故 (1)–(3) 对所有有限的分段常数纵窗成立，所需图界与分段数无关。

## 所有 Borel 纵窗

固定有限张横窗表，令 $F_S=H_{\mathbf1_S,g}$。若 $S_j$ 递增或递减，设每一步的读数均已与现有的有限张窗表满足分段结论，即在全部 Boolean 细分中有 (1)–(3)。则 $F_{S_j}$ 在普通范数逐向量强收敛，图上也逐向量强收敛。事实上各 $\Gamma(F_{S_j})$ 单调有界，差集 $D=S_n\triangle S_m$ 在 $m,n\to\infty$ 时满足 $\Gamma(F_D)\to0$ 强。又有
$$
  \|\sqrt a\, F_D\psi\|^2
      =\Re\langle\sqrt a\,\psi,\sqrt a\, F_D^2\psi\rangle
                 +\tfrac12\langle\Gamma(F_D)\rangle_\psi .
$$
第一项也趋零，因为 $F_D^2\psi$ 在图上有界而普通范数趋于零。这里用 (2) 和上述固定大小的 Fourier 延拓取得共同图上盖。对 $S_j$ 先和现有的任意一格取交，同一论证仍成立。因此有限分割的结论可按图强收敛传到加进极限集合后的表上。上盖和对易可按矩阵元传递，因所有算子在相应图上共同有界。

精确地，可取包含区间代数的极大 Boolean 代数，使其中每份有限分割满足上述分段结论，链的并仍可用。前段证明这个代数对单调极限封闭，故含全部 Borel 集。于是 $S\mapsto\Gamma(F_S)$ 可列相加，交叉项也由极化恢复。对任意有界 Borel 系数再作一致简单逼近，系数之差的图算子范数由其上确界的共同倍数控制，对归一化差用 (2) 及 Fourier 积分即可。证得所述结果。

此处的半轴引理可以直接用于正负无穷端切口。若一份向量只读到某一站，它没有强制别站也有质量。尤其 [06 轻团 (1)][light] 的权重趋零可以在形成 $\widetilde\rho$ 时已经不可见。尚不能对这种原列乘上无界纵系数。

[ends]: ../../20261211-conformal-locality/horizon/ends.md
[bracket]: ../../20261211-conformal-locality/horizon/bracket.md
[split]: ../../20261211-conformal-locality/horizon/split.md
[osc]: ../../20261211-ising-c4-07-radial-comparison/pole/oscillator.md
[sat]: ../../20261211-ising-c4-08-even-spectrum/ward/saturation.md
[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[wave]: ../../20261211-ising-c4-07-radial-comparison/wave/propagation.md
[light]: ../../20261211-c4-06-exterior-response/disk/light.md
