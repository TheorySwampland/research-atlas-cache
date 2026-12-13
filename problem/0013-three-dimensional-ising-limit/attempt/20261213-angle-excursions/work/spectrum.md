# 哪些切线必须同时有夹角和低谱

沿用[夹角与停留段](excursion.md)的记号和输入。本页有两个用途。先把“存在实际低谱”加强为在同一批切线上能以统一精度读到低谱和夹角。然后将带符号的压力写成两条明确方向的能量差。两步之间还缺一个符号论证。

## 夹角很小的时间有多长

对每个紧集 $D\subset S$，存在 $C_D<\infty,\ \gamma_D>0$，对一切 $X\in D$ 及 $0<q\le1$ 有

$$
 \left|\{u\in[-1,1]: E_1(\sigma_u X)\le q\}\right|\le C_D q^{\gamma_D}.
 \tag{1}
$$

关键是构造一个在复时间有界的向量差。直接把含正指数的 $W_s$ 延至复时间，未必有可用的界。取 $\Re z>0$，根号取主支，定义

$$
 \begin{aligned}
 \mathcal B_X(z)&=\frac{1}{2\sqrt z}
    \int_0^\infty e^{-\lambda^2/(4z)}d\|\Pi_\Lambda(\lambda)\zeta_X\|^2,\\
 R_X(z)&=\mathcal B_X(z)e^{-zH}U
                -\frac1{2\sqrt z}e^{-Q/(4z)}\zeta_X .
 \end{aligned} \tag{2}
$$

实轴上 $\mathcal B_X(t)=B_{s(t)}$。因 $\Re z,\Re(1/z)>0$，谱定理和实轴热波上界给右半面内紧集上与 $X$ 无关的全纯局部界。具体地 $\|e^{-zH}U\|=\|v_{\Re z}\|\le C(\Re z)^{-1/4}$，另外两项由对应的正实热时控制。式 (2) 在 $t>0$ 恰为

$$
 R_X(t)=B_{s(t)}\sqrt{s(t)}\,e^{-s(t)^2Q/2}P_{s(t)}^\circ,\qquad
 \|R_X(t)\|\le C t^{-1/4}\sqrt{E_{s(t)}} .
 \tag{3}
$$

先证 $\inf_{X\in D}\sup_{1\le t\le2}\|R_X(t)\|>0$。若有序列在该段一致趋零，则在整个右半面局部一致趋零。否则在坏点各取一个单位对偶测试，标量全纯正规族的任一极限在实段为零，违反坏点下界。此论证不要求各 Hilbert 空间相同。

抽取 $L_X(t)=\log\mathcal B_X(t)$ 局部一致收敛的子列，见[前页 (6) 的证明](excursion.md)。现在 $v_t$ 与主项在每个正紧段上之差 $R_X(t)/\mathcal B_X(t)$ 趋零。由两时内积恒等式及前页 (4)–(5) 的推导，极限必为常数 $\log B_*$。于是

$$
 \sup_{1\le p\le2}
  \left\|C_p-\frac{\sqrt\pi}{2B_*}e^{-p\Lambda}\zeta_X\right\|\longrightarrow0 .
$$

这里对 $v_t-(2\sqrt t\,B_*)^{-1}e^{-Q/(4t)}\zeta_X$ 作热时积分，用 $Ce^{-t}t^{-1/4}$ 控制，主项由高斯积分给出。与前页 (3) 在 $D$ 上的统一分离矛盾。

对每个 $X\in D$ 选一个单位线性泛函，将 $R_X$ 投到标量 $f_X$，使 $\sup_{[1,2]}|f_X|\ge c_D>0$。在 $J=[e^{-2}/4,e^2/4]$ 上存在整数 $k_0\ge1$ 及 $c>0$，使

$$
      \max_{0\le k\le k_0}|f_X^{(k)}(t)|\ge c
                      \qquad(t\in J,\ X\in D).
$$

否则抽取阶数趋无穷、相应最大值趋零的序列。极限解析函数在一个极限点所有阶导数皆零，和实段下界冲突。由再高一阶的 Cauchy 界，将 $J$ 划成统一有限个小段。在每段中点选阶数和相位，使相应实部的这阶导数在整段上至少 $c/2$。若 $k\ge1$，该段 $|f_X|\le a$ 的子集长度 $l$ 至多 $C_k a^{1/k}$。确实可在其中取 $k+1$ 个间距至少 $l/(2k+2)$ 的点，实部的 $k$ 阶差商至多 $C_k a/l^k$，又至少 $c/(2k!)$。$k=0$ 时小 $a$ 下该集为空。代入 (3)，以 $t=e^{2u}/4$ 换元即得 (1)，可取 $\gamma_D=1/(2k_0)$。

记 $D^+=\sigma_{[-1,1]}D$。积分 (1) 时对起点用 $D^+$，每个 $Y\in D$ 的所有单位时间逆像均在 $D^+$。故对前页所述任意不变测度，

$$
 m(D\cap\{E_1\le q\})\le C_{D^+}q^{\gamma_{D^+}} m(D^+)
       \le C'_D q^{\gamma_{D^+}}\int b\,dm . \tag{4}
$$

这也说明 $E_1>0$ 在 $S$ 上几乎处处成立。此处没有获得对趋近 $F$ 的任意单条切线都一致的幂次。

## 同一批实际低波

现在加上 [02 的端点平衡](../../20261211-ising-c4-02-entropy/balance/return.md) 和 [t16w 的低次幂估计](../../20261211-conformal-locality/ray/weight.md) (1)。若唯一性失败，按[严格低谱稿](../../20261211-ising-c4-03-even-channel/ray/below.md)可选这样的 $m$。记 $T_X=(H+Q)/2$，$V=V_1$，定义

$$
 n_-(X)=\langle V,(1/2-T_X)_+V\rangle,\qquad M_b=\int b\,dm .
$$

03 严格低谱稿 (1)、(4) 后的上界给
$\int n_-\,dm\ge c M_b$ 和 $0\le n_-\le C P(X)$。[前页末段](excursion.md)给 $\int b^{\theta/2}\,dm\le C M_b$，$0<\theta<1$。由非负和的次可加性，

$$
 \int n_-^\theta\,dm\ \lesssim\ \int P^\theta\,dm
 \le \sum_{j\in\mathbb Z}e^{-\theta\delta|j|}
      \int b^{\theta/2}\,dm\ \lesssim\ M_b .
$$

因此 $\int_{\{n_-<a\}}n_-\,dm\le C a^{1-\theta}M_b$。选共同的 $a>0$ 足够小，余下集合有质量至少 $c' M_b$，因为 $n_-\le\|V\|^2/2$ 一致有界。该集合含于 $D=\{P\ge a/C\}\Subset S$，这里 $P$ 为连续函数且在 $F$ 上为零。用 (4) 去掉 $E_1\le q$ 的点，取统一小 $q>0$，还剩至少 $c'M_b/2$ 的质量。

在剩下的每条切线上，令 $\eta=a/(2\sup_X\|V\|^2)$。谱段 $1/2-\eta<\lambda<1/2$ 对 $n_-$ 的贡献至多 $a/2$。低于或等于 $1/2-\eta$ 的谱投影因而在 $V$ 上有至少 $a$ 的范数平方。用 [02 低谱秩](../../20261211-ising-c4-02-entropy/track/volume.md) 的统一有限秩 $k$，在这段里至少有一个单位本征波 $e_X$ 满足 $|\langle e_X,V\rangle|^2\ge a/k$。无零质量本征向量给 $\lambda_X>0$。

合并得一组独立于回归测度的正数 $\epsilon,q,\eta,\rho,c_0$，至少 $c_0 M_b$ 的 $m$ 质量同时满足

$$
 \boxed{\quad b(X)\ge\epsilon,\qquad E_1(X)\ge q,\qquad
       T_Xe_X=\lambda_Xe_X,\quad
       0<\lambda_X\le\tfrac12-\eta,\qquad
       |\langle V,e_X\rangle|^2\ge\rho .\quad} \tag{5}
$$

这里 $\epsilon=\min_D b>0$。只在挑出的这批点上断言统一间隔。$T_X$ 是内部质量和长度组成的振子，$\lambda_X$ 不是三维 CFT 的标度维数。这个论证既没有给所有切线的振子加下界，也没有说两束波检出同一本征向量。[03 的弱零下界](../../20261211-ising-c4-03-even-channel/lane/bound.md) 约束逃离强极限的序列，和 (5) 相容。

## 压力矩精确比较哪两个方向

仍取同一回归平衡测度。采用 [03 的有号质量密度](../../20261211-ising-c4-03-even-channel/ray/mass.md) (1)–(2) 与[压力公式](../../20261211-ising-c4-03-even-channel/ray/pressure.md) (1)–(2)，置

$$
 I=\int_0^\infty (u^2-1)\,d\Phi(u),\qquad
 \mathcal R_X(z)=\frac{\mathfrak h_{1,X}[z]}{\|z\|^2}.
$$

$d\Phi$ 是混合响应的实有号测度。它与[双迹表](../../20261211-ising-c4-02-entropy/beam/trace.md) (1) 的非负尺度谱不同。写 $v=V_1/\sqrt{B_1},\,w=W_1/\sqrt{A_1}$，$r=\langle v,w\rangle=1/\sqrt{1+E_1}>0$。在 $E_1>0$ 处，取单位和、差方向

$$
 z_\pm=\frac{v\pm w}{\sqrt{2(1\pm r)}},\qquad
 J(X)=r\big(\mathcal R_X(z_-)-\mathcal R_X(z_+)\big).
$$

则有

$$
 \boxed{\qquad I/2=\int E_1(X)\,J(X)\,dm(X).\qquad} \tag{6}
$$

在夹角为零处令乘积为零。为核系数，压力公式的两行先分别除去正交余量的范数，得到 $E_1$ 乘以

$$
 \mathcal R_X(w-rv)-\mathcal R_X(v),\qquad
 \mathcal R_X(v-rw)-\mathcal R_X(w).
$$

两式各乘 $E_1$ 再积分都等于 $I/2$。逐点取平均时，令 $a_\pm=\sqrt{(1\pm r)/2}$，则 $v=a_+z_++a_-z_-$、$w=a_+z_+-a_-z_-$。两个单位正交余量分别为 $a_-z_+-a_+z_-$ 和 $a_-z_++a_+z_-$。交叉项消去，$a_+^2-a_-^2=r$，故平均正好为 $J(X)$。这里没有断言两个被积函数逐点相同。

[03 谱隔离](../../20261211-ising-c4-03-even-channel/ray/isolate.md) (3)–(4) 在固定集某邻域 $\mathcal O$ 给上述两个差各自至少 $d>0$。全空间上 $\mathcal R_X(V_1),\mathcal R_X(W_1)$ 统一有界且振子非负，故 $J\ge-L$。于是若**另外**证出 $I\le0$，对概率测度 $d\pi=E_1\,dm/\int E_1\,dm$ 有

$$
   \pi\{X\notin\mathcal O:J(X)\le d/2\}\ \ge\
                        \frac{d}{d+2L} . \tag{7}
$$

这是把 $\int J\,d\pi\le0$ 在 $J\le d/2$ 内外分别用 $-L,d/2$ 作下界的直接结果。由[夹角稿 (1)](excursion.md) 的积分比较，(7) 中还能要求 $E_1\ge q'$，将右端减半即可。理由是 $m(K\setminus\mathcal O)\le M_b/\min_{\mathcal O^c}b$，故此处 $E_1<q'$ 的 $\pi$ 质量为 $O_{\mathcal O}(q')$。若 $\mathcal O^c$ 为空，$I\le0$ 已直接矛盾。

**还缺什么。** (5) 与 (7) 各给一批中心，未证两批相交。沿压力路线，一个充分的收口办法是从独立的格点或混合响应估计推出 $I\le0$，再证明 $J>0$ 在 $\pi$ 下几乎处处成立，或只证其平均严格为正。若改走低谱路线，直接排除 (5) 就够了。不能把 (6) 当成两个独立符号来源。
