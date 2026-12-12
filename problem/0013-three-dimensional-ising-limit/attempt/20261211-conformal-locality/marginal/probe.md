# 等虚度极点所需的团内方差

采用[右团估计 (1)–(5)](cluster.md)、06 [等虚度 (1)–(2)](../../20261211-c4-06-exterior-response/jet/pole.md)、07 [任意固定阶 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/pole/record.md)及所列候选输入。换用本目录的 $m(h)=\sqrt{hK_X(h)}$，$N$ 表磁质量，$M$ 表全内部质量。固定非负整数 $k$，记
$$
          C_{k,q}=(1-\mu(\cos qx))J[(1+N^2/q^2)^{-k-1}].
$$
令 $a_{k,X}(q)$ 是 07 的余弦系数。$k=0$ 也可取 06 的 $c_X(q)$，两种取法差严格幂小量。

## 逐枚切线的估计

若线段内部缺陷不恒为零，给定任意一对 $L,U$，则[右团读数 (1)](cluster.md#两团的读数)可选取使某个 $\epsilon>0,c>0$ 及一切充分大的 $q$ 满足
$$
 \boxed{\quad
     |1-a_{k,X}(q)|
        \le C q^{-\epsilon}
           + C m(1/q)^2
               \sum_{\substack{i\ge0\\2^i/q<h_0}}
                         e^{-c2^i}\sqrt{n_R(2^i/q)} .
   \quad}                                                           \tag{1}
$$
所有固定阶可以用同一份几何，常数和幂不要求对阶数一致。特别若 $\liminf_{q\to\infty}|1-a_{k,X}(q)|>0$，则存在 $A>0$ 使所有充分小 $h$ 满足
$$
 \boxed{\quad
     n_R(h)\ \ge\
       \frac{c'}{(1+|\log h|)^2\,m(h/(A|\log h|))^4},
   \qquad
     m_*(h)\ \ge\ \frac{c'}{m(h/(A|\log h|))^4}.
   \quad}                                                           \tag{2}
$$
因此对只计右团确有内部分散的未加权管质量，也可取 (2) 第二个上式的下界。左右对调同理。此处没有证明某一阶系数与一分开，也未去掉 (2) 的对数。即使没有系数输入，[穿孔稿 (2)](puncture.md#结论)仍给未加权管的上极限结论。

## 从磁主方向到固定配对

用右团稿固定的 $j,T,\psi$。$\Phi=J1$ 在负图内使用。取 $\beta-1/2<s<1-\beta$；区间非空。由 07 (2) 及
$$
   |1-(1+N^2/q^2)^{-k-1}|\le C_k\min(1,N^2/q^2)
$$
和[磁质量累积 (1)](../light/scalar.md#磁质量)，有
$$
        \|(1+M)^{-s}(C_{k,q}-(1-a_{k,X}(q))\Phi)\|
                                                 \le C q^{-\epsilon}.
$$
另一方面，[负转移 (5)](negative.md#共同频带的加强)给 $D^sT\psi$ 是普通向量，因为 $D\le C(1+a+b)^{1/2}$ 在所需纵频带上成立。故
$$
    \langle j C_{k,q},T\psi\rangle
       =(1-a_{k,X}(q))\langle j\Phi,T\psi\rangle+O(q^{-\epsilon}).
                                                                    \tag{3}
$$
其中 $\langle j\Phi,T\psi\rangle\ne0$。确实[一次负转移 (1)](capture.md#一组固定的测试)用了 $j J[\widehat\gamma(\epsilon_0 hN)]$，该向量在相同负图中趋于 $j\Phi$。此处无需把一个依赖 $q$ 的输入当作固定图测试。

## 极点的余弦原像

在 $t>0$，$(1+z^2)^{-k-1}$ 的余弦原像为 $e^{-t}P_k(t)$，其中 $P_k$ 为 $k$ 次多项式。可由 $k=0$ 的直接积分对分母常数作 $k$ 次微分。以 $\epsilon_0$ 为右团稿的小常数，取 $t$ 的光滑分割 $\eta_i$，首段在 $[0,\epsilon_0/2]$ 为一、支在 $[0,\epsilon_0]$，其余由相邻两次二倍伸缩的差构成，支在 $[\epsilon_0 2^{i-2},\epsilon_0 2^i]$。置
$$
      F_{i,q}(N)=\int_0^\infty
               \eta_i(t)e^{-t}P_k(t)\cos(tN/q)\,dt ,
      \qquad \xi_i=j J F_{i,q}.
$$
两次分部给
$$
  |F_{i,q}(N)|\le C_k e^{-c2^i}(1+N/q)^{-2},\qquad
   \|\xi_i\|\le C_k e^{-c2^i}m(1/q),\qquad
      \mathbf1_{\Lambda'\le\epsilon_0 2^i/q}\xi_i=\xi_i .           \tag{4}
$$
第二式用滑动磁幂按 $N\le q$ 和 $N\asymp 2^j q$ 求和。第三式用[单磁长度支撑 (2)](../light/scalar.md#长度支撑)，首段若偶延拓在原点不光滑，先在 $t$ 作偶近似单位卷积。质量侧只乘一致有界且逐点趋一的因子，按第二式的可积上盖送回，支撑由投影闭性得到。

把 $j C_{k,q}$ 按 (4) 分段。$2^i/q\ge h_0$ 时用普通范数支付指数小尾。其余在[右团估计 (2)](cluster.md#一次移槽)取 $h=2^i/q$。滑动磁幂给 $m(h)\le C m(1/q)$；$(qh)^2=4^i$ 可吸收入指数。第一误差 $q h^2=4^i/q$ 总共只付 $O(m(1/q)/q)$，仍是严格幂小量。由 (3) 即得 (1)。

## 对数尺度

取 $q=A|\log h|/h$，把 (1) 分成 $2^i\le qh$ 与 $2^i>qh$。后段由 $n_R$ 有界，至多 $C m(1/q)^2 e^{-c'qh}$，取固定 $A$ 充分大即可趋零。前段中由 (1) 的[读数定义](cluster.md#两团的读数)，
$$
       \sqrt{n_R(2^i/q)}\le (q h/2^i)\sqrt{n_R(h)} .
$$
若换用不含权重的管质量，只需 $n_R(2^i/q)\le C m_*(h)$，还可把右边换成 (1) 的同一积分中以 $\mathbf1_{\{V_R>0\}}$ 代 $V_R/h^2$ 的读数。由严格正下极限即证 (2)。所用对数确保极点的长时间尾在未经归一的磁范数下趋零。
