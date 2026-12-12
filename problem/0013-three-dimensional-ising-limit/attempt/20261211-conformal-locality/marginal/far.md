# 同一近零列可用远参考单磁波实现

Lacia。取题定三维最近邻、精确临界零场自由态的一份磁权概率，$d=1/2+\delta$，$0<\delta<1/4$。假定无穷多个固定正整数 $j$ 的磁系数 $c_j$ 在支撑上恒等于一。采用[两个角算子的共同近零列 (1)–(4)](../midpoint/joint.md)、[负高度 (1)–(2)](../midpoint/lower.md)、[角型域上的质量波](../midpoint/multiplier.md#零点沿虚轴向上传播)、[型商 (3)–(4)](quotient.md#内部振子给出的衰减)及其候选前提。本页增加近零列的检验项，全篇用同一份磁权概率。

## 结论

用对数参考长度 $r=\log R$、真长度 $y=\log\Lambda$、质量 $x=\log M$ 的 Lebesgue 表示。$L$ 为从参考长度到全内部空间 $\mathcal H$ 的单磁等距。在参考长度上 $D=\partial_r$，在真长度上 $D=\partial_y$，在质量上 $D=-\partial_x$，三式都用伸缩酉群的平凡化，有 $DL=LD$。$S$ 为静止自旋，$SL=0$。写
$$
       \mathcal V=\operatorname{Dom}\sqrt A,\qquad
       P(t)=A+2tC+t^2 I,\qquad W_s=(1+\Lambda)^{-s}.
$$

存在 $\min(\beta_0,\delta)\le\alpha\le\delta$、[共同近零列](../midpoint/joint.md#必要条件)中的实角向量 $a_n\in\mathcal V_c$ 和实参考波 $f_n\in C_c^\infty(\mathbb R)$，使
$$
 \begin{gathered}
    \|a_n\|=1,\qquad a_n\rightharpoonup0\ \text{于 }\mathcal V,\qquad
    \|\sqrt A a_n\|\to1-\alpha,\qquad
    \|P(i(1-\alpha))a_n\|_{\mathcal V^*}
        +\|\mathsf S(i\alpha)^*a_n\|\to0,\\
    \operatorname{supp} f_n\subset\{r>n\},\qquad b_n=L f_n .
 \end{gathered}                                                     \tag{1}
$$
这里 $\beta_0>0$ 是 [t16v 短长度幂](../../20261211-tangent-uniqueness/harnack/rotation/length.md)。对每个固定 $s>\delta$ 和 $k\in\mathbb N_0$，可同时要求
$$
  \boxed{\begin{aligned}
     &\big\|W_s(D^k b_n-\alpha^k e^{\alpha y}a_n)\big\|
                                  \longrightarrow0,\\
     &\|M^sD^k b_n\|+
          \|e^{-sr}D^k f_n\|_{L^2(dr)}
                                  \longrightarrow0 .
  \end{aligned}}                                                     \tag{2}
$$
首行是整条真长度轴的加权二次范数，特别包含 $\Lambda\downarrow0$。$b_n$ 的质量全图在这里指无常数项的齐次图。事实上 $\|b_n\|\to\infty$，由任意固定 $T$ 下 $\|\mathbf1_{\Lambda\le T}b_n\|\to T^\alpha/\sqrt{2\alpha}$ 可知。因参考支撑在 $R>e^n$，$b_n$ 与参考长度小于 $e^n$ 的一切单磁波严格正交。

## 联合图

先固定 $\delta<q<1$、正整数 $N$ 和 $B>0$。在
$$
              -q<\Im w<0
$$
作联合方程。选实光滑 $\chi(r)$，在 $r\le B+1$ 为一，在 $r\ge B+2$ 为零。写 $p_w(r)=e^{iwr}$，$c(w)=1/b_\delta(w)$，其中
$$
       b_\delta(w)=2^{-iw}
             \frac{\Gamma((\delta-iw)/2)}{\Gamma((\delta+iw)/2)} .
$$
$c(w)$ 在此带全纯。对 $f\in C_c^\infty((B,\infty))$ 定义两个有限直和的列
$$
 \begin{aligned}
      U(f)&=(W_q L D^k f)_{0\le k\le N},\\
      V(f)&=\left(M^q L D^k f,\ M^N L D^k f,\
                         e^{-qr}D^k f\right)_{0\le k\le N} .
 \end{aligned}
$$
$Q$ 为到 $(U(f),V(f))$ 全体的闭线性张成之正交补的投影。$U(\chi p_w)$ 和 $V((1-\chi)p_w)$ 在整带内都是普通二次向量值的全纯函数。第一项在 $r\to-\infty$ 由 $-\Im w>0$，第二项可在参考 $R\asymp H\to\infty$ 上作光滑二幂分割。每份固定单位开环的光滑紧支输入属于参考质量的所有非负整数次幂域，因内点微分式可迭代，分数阶用插值。按伸缩等距，每份分片的 $M^u$ 范数至多
$$
                   C_K H^{-u-\Im w}\qquad (u=q,N,\ w\in K)
$$
对任意带内紧段 $K$，有限次对数导数不改幂。$e^{-qr}$ 的一项同样可和。这里 $V((1-\chi)p_w)$ 只按这些分片之和读，未把无权的 $(1-\chi)p_w$ 当作二次向量。

对 $a\in\mathcal V_c$，记
$$
         T(w)a=\left(W_q(iw)^k e^{iwy}a\right)_{0\le k\le N}.
$$
这是整带内的全纯有界算子族，由两端的指数余量可见。在[联合方程 (4)](../midpoint/joint.md#联合方程)中加一行
$$
   \boxed{\quad
       Q(T(w)h(w),0)
                =c(w)Q\big(U(\chi p_w),-V((1-\chi)p_w)\big).
       \quad}                                                       \tag{3}
$$
右端无需将未知角列延拓至 $w=-i\delta$。

## 初始带的解

先取 $0<-\Im w<b<\min(\beta_0,\delta)$。用原解 $h(w)=c(w)\mathfrak m(w)$。这时
$$
   \left(W_q(iw)^k e^{iwy}\mathfrak m(w)\right)_{0\le k\le N}
               = U(\chi p_w)+U((1-\chi)p_w) .                      \tag{4}
$$
验证无权单磁波在大参考长度上可能不收敛时的读法。对 $R\asymp H$ 的每个远分片 $g_H$，用短长度界
$$
     \|W_q L D^k g_H\|\le
        \|\Lambda^{-b}L D^k g_H\|
           \le C_b\|M^b L D^k g_H\|
                     \le C_{b,K} H^{-b-\Im w}.
$$
用了 $S=0$。因此右边整轴收敛。先在正长度紧带读这份和。删去低于该带的极短参考输入，由单向支撑不改变读数。对余下输入用[负高度的局部列公式](../midpoint/lower.md#磁列在角能量图内)，恰为 $e^{iwy}\mathfrak m(w)$，对 $k$ 次导数则多乘 $(iw)^k$，因删去的低端过渡仍低于该带。穷尽正长度紧带、使用无零长度，得到 (4)。近端分量在普通二次空间收敛，故亦可直接对 $r$ 微分后分片。

把 $(1-\chi)p_w$ 截在逐渐放大的有限参考区间。按上两段同时在 $U,V$ 两列中收敛，故
$$
          Q\big(U((1-\chi)p_w),V((1-\chi)p_w)\big)=0 .
$$
结合 (4) 得到 (3)。以上先在初始带求解，再用 (3) 的已知全纯右端，未假定 (4) 的远端和本身可延至整带。

## 取近核及对角列

把 (3) 和原联合方程一起使用。若加行后的算子在目标紧段 $-i[\min(\beta_0,\delta),\delta]$ 每点均有闭值域和有限维核，则沿此段有局部亚纯解，末端小圆周上有界，第二行给 $\mathsf S(z)^*n=\mathbf e$ 的有界反演，与无穷多阶全一矛盾。证明逐字用[共同近零列的延续论证](../midpoint/joint.md#延续可解性)，小盘均取在上述较窄带内。故在某个 $-i\alpha'$ 可取实弱零角单位列，原两项趋零，并有
$$
                 \|Q(T(-i\alpha')a,0)\|\to0 .
$$
用实列是因为各投影保持实结构。按 $Q$ 的定义可选同一枚实 $f$ 同时使 $U(f)$ 逼近 $T(-i\alpha')a$ 而 $V(f)$ 趋零。

令 $q\downarrow\delta$，$B=N\to\infty$，每次先固定参数再取上述列中误差小于 $1/N$ 的一项，弱收敛以稠密测试表对角化。取子列使 $\alpha'\to\alpha$。原两项的算子范数局部连续，角图范数一致有界，得 (1)。对固定 $s>\delta$，最终有 $q<s<N$，$W_s\le W_q$。由
$$
       \int_{\mathbb R}(1+e^y)^{-2s}
                |(\alpha')^k e^{\alpha' y}-\alpha^k e^{\alpha y}|^2dy
                           \to0
$$
可在真长度侧改回 $\alpha$。全局质量用 $M^s\le M^q+M^N$，参考权用 $e^{-sr}\le e^{-qr}$ 于 $r>B$。再编号即得同时成立的 (2)。

## 径向试腿及局域转动

对实光滑紧支 $g(\lambda)$，近零取常数，或取 Gaussian $e^{-\lambda^2/2}$，设 $z_n=g(\Lambda)b_n$。则
$$
 \boxed{\begin{aligned}
       \|z_n-g(e^y)e^{\alpha y}a_n\|&\to0 ,\\
       \|M z_n\|^2&\to
                    \int_0^\infty |g'(\lambda)|^2\lambda^{2\alpha-1}d\lambda .
 \end{aligned}}                                                      \tag{5}
$$
这给[径向试腿 (1)](../midpoint/radial.md)的另一份实现。第一行由 (2)，第二行用
$$
       \|M z_n\|^2=\Re\langle M^2 b_n,g^2 b_n\rangle+\|g'b_n\|^2 .
$$
第一项趋零因 $\|M^2 b_n\|\to0$ 而 $\|g^2 b_n\|$ 一致有界。对支在任意固定 $\Lambda\le T$ 内、$g=1$ 在该段稍大邻域的测试，还得到质量平方的型读数按测试普通范数一致趋零。这由长度异带的型局域性及 $\|M^2 b_n\|\to0$ 得出。

另令 $\mathcal J=MS$。每个 $b_n$ 的 $\mathcal J$ 严格为零。因此对任一多项式 $p$，$p(0)=0$，若 $h$ 与至所需次数的 $\mathcal J$ 各幂均在质量一阶图中且 $h$ 支在 $\Lambda\le T$，则
$$
  \boxed{\quad
    |\langle p(\mathcal J) h,\mathbf1_{\Lambda\le T}e^{\alpha y}a_n\rangle|
                                \le o_T(1)\|p(\mathcal J) h\| .
         \quad}                                                     \tag{6}
$$
容许测试、多项式及其次数都随 $n$ 改变。确实逐次用[转动支撑 (4)](../midpoint/direction.md#转动的支撑性质)，$p(\mathcal J)h$ 仍支在该段内，与 $b_n$ 的内积为零。差项只用 (2) 的局部普通范数。本页未在乘 $g(\Lambda)$ 后断言其任意自旋图有界，也没有为 $b_n$ 本身的普通范数给统一上盖。
