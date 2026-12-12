# 两楔代表差在归一化剪切真空波上趋零

本端 ising-03，Lacia。2026-12-12 UTC。采用[窄横窗稿 (1)–(8)](critical.md)全部候选输入及同一有限中心窗。此处不要求这一中心窗为不变平均，也不用真空三点的色散。所证的向量小量对每枚给定剪切波成立，未得到任意软纵向输入的算子范数估计。

## 结论

采用 $a,k,M$ 适配标架，$R_x=D'-A$，其中 $A\in\mathcal N$，$D'\in\mathcal N'$，$A\Omega=D'\Omega=x$ 为 08 [移频壳](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)中的固定推进 Gaussian 测试。由该稿及[两次换位](critical.md#两楔的统一逼近)使用的前提，$[k,R_x]$ 有界。取
$$
     p\ge2,\qquad 1\le q\le\sqrt p,\qquad
     a'=\frac a{(pq)^2},\quad b'=q^2 b,\quad k'=\frac{k}p,\quad
                                      M'=\frac M p .
$$
相位的横向中心记 $c$。以 $\mathscr H_{\rm sh}$ 表两份真实剪切静止标签的参考空间，带参考测度
$$
                 \frac{da'}{a'}\,dk'\,dM',\qquad a',M'>0 .
$$
对每个固定 $F\in\mathscr H_{\rm sh}$，记 $\mathcal I_{p,q,c}F$ 为其在原单位窗中的嵌入，两个剪切行各取
$$
           p^{-1}e^{-ikc}F(a',k',M') .
$$
这一定义按 02 [有限窗 (3)](../../20261211-ising-c4-02-entropy/balance/ward.md#有界质量嵌入)的共同有界映射读取。即先从光滑紧支函数出发，再按参考空间范数延拓，不要求实际单纤维质量谱有密度。对任意固定有界区间 $J$，
$$
     \boxed{\quad
         \lim_{p\to\infty}\sup_{1\le q\le\sqrt p,\ c\in J}
                \|R_x\,\mathcal I_{p,q,c}F\|=0 .
         \quad}                                                      \tag{1}
$$
当 $q\to\infty$，这给 $b$ 趋零的波。取 $q=1$ 时仍成立，允许原 $b$ 在固定正紧带。两种情形都需要横频和质量的共同单位 $p$ 趋无穷。

## 改变法向与横向单位的比例

令 $\delta=(pq)^{-2}$。首先对固定 $\psi\in C_c^\infty(\mathbb R)$、$\vartheta\in C_c^\infty(0,\infty)$ 和任一正紧 $b$ 带 $I$，有
$$
 \lim_{p\to\infty}\sup_{1\le q\le\sqrt p}
     \int_J \|\mathbf1_I(b)\,q^2\vartheta(\delta a)
                          H_{\psi(p(\,\cdot-c))}x\|^2dc=0 .          \tag{2}
$$
说明[窄横窗稿](critical.md)的改动。把该稿 (3) 的 $V_\delta$ 乘 $\sqrt q$，作用在 $p^{-3/2}\psi(p(y-c))$ 上即为 (2) 所用的向量。按同一 $l=Lp$ 分频，舍去的两份原函数在此规范下各至多为
$$
              C\sqrt q\,\delta^{-1/4}/l
                            \le C/L ,
$$
因为 $q/\sqrt p\le1$。两次法向分部的误差与小质量删项各付 $O(\sqrt q\,\delta^{1/4})=O(p^{-1/2})$，高带换位另付 $O_L(\sqrt q\,\delta^{3/4}p)=O_L(1/(\sqrt p\,q))$。横窗的各固定阶费用仍为 $\delta$ 的固定逆幂。

真空移频差为
$$
                 \sqrt q\big(W_\delta(g)
                       -e^{-ilZ_N} W_\delta(e^{ily}g)\big)
$$
其中 $g=p^{1/2}G_L(p(\cdot-c))$，$G_L$ 是窄横窗稿 (5) 所用形状。在该式中改用本页的 $a',b',k',M'$，因 $\sqrt q\,\delta^{1/4}p^{-1/2}=p^{-1}$，整体系数不变。纵向阶跃在 $b=b'/q^2$ 的两份频率分别为 $\delta b' /q^2$ 和 $b'/(q^2\delta)=p^2 b'$，故仍一致趋于零和无穷。低 $M'$ 与高 $M'$ 的参考范数误差按同一 $\min(1,L/M')$ 界处理。

此时换回的局部荷为 $L_{p,q,c}=q^2H_{h_c}$，其中 $h_c(y)=h(p(y-c))$，$h$ 如窄横窗稿末节。其在 $x$ 上的期望至多 $C_x q^2/p\le C_x$。故该稿 (6)–(7) 原样给高局部荷紧性。对低荷，用 $\sqrt{q^2G_{h_c}}$，传播速度为 $O(pq)$，精确对应 $\sqrt{\delta}$。于输入 $q^2G_{h_c}\le D_t$ 上有
$$
     q^4|G_{\psi(p(\cdot-c))}|^2
                     \le C D_t q^2 G_{|\psi(p(\cdot-c))|}.
$$
展开右侧并对 $c$ 积分，代价为 $O(D_t q^2/p)$。当 $q^2/p\to0$ 时已趋零。当 $q^2/p$ 有正下界时，保留输入指标，由纯奇异性同样趋零。对任意 $q$ 序列先抽出该比值的收敛子列即可。由此得 (2)。

对任意固定 Schwartz 函数 $\psi$ 也有 (2)。确实用 08 壳稿 (4) 得
$$
       \|q^2\vartheta(\delta a)H_{\psi(p(\cdot-c))}x\|
           \le C_{x,\vartheta}
                 (q p^{-1/2}\|\psi'\|_2+q p^{-1}\|\psi\|_\infty).
$$
先作紧支逼近再去尾即可。这一步容许下一节精确选择横频。

## 纯剪切的差

固定 $l_0\in\mathbb R$，取 $\widehat g_0\in C_c^\infty(\mathbb R\setminus\{0,-l_0\})$，横向 Fourier 取负号。写
$$
          l=p l_0,\qquad g(y)=p^{1/2}g_0(p(y-c)).
$$
$g$ 和 $e^{ily}g$ 都有形如 $p^{-3/2}\psi(p(y-c))$ 的两次原函数，至多相差单位相位 $e^{ilc}$，其中 $\psi$ 固定 Schwartz。应用 (2)，再用[窄横窗稿 (3)](critical.md#以移频差表示壳)两次及上节换位，得到
$$
 \lim_{p\to\infty}\sup_{1\le q\le\sqrt p}\int_J
     \left\|\mathbf1_I(b) R_x\sqrt q
            \big(W_\delta(g)-e^{-ilZ_N}W_\delta(e^{ily}g)\big)
                                               \right\|^2dc=0 .      \tag{3}
$$
这里有一处须单独处理。当 $q$ 只在有界范围变化时，将 $e^{-il Z_N}$ 移过 $\mathbf1_I(b)$ 后未必仍限制在正紧带，因为 $\sqrt b$ 的改变量上盖为 $O(|l|/(pq))$。下面直接把 (2) 改成不截 $b$ 的式子。

大 $b$ 端用 (2) 中的向量乘 $b$ 后在全空间的统一上盖，替换 $x$ 为 $b x$，这仍是同类有限和。上盖由上一节最后的 $\sqrt a$ 图估计给出。小 $b$ 端对 $x_\epsilon=\mathbf1_{\{0<b\le\epsilon\}}x$ 使用同一实型计算
$$
   \|\sqrt a H_f x_\epsilon\|^2
       =\Re\langle ax_\epsilon,H_f^2 x_\epsilon\rangle+
                          \tfrac12\langle x_\epsilon,b G_{(f')^2}x_\epsilon\rangle .
$$
对 $f=\psi(p(\cdot-c))$ 的实虚部分，先乘 $(q^2\sqrt\delta)^2=q^2/p^2$ 再对 $c\in J$ 积分。首项至多 $C\|a x\|\|b^2 x_\epsilon\|$，第二项至多 $C(q^2/p)\|\sqrt b x_\epsilon\|^2$，因为 $\int |f'(y)|^2dc\le p\|\psi'\|_2^2$。故小端也一致趋零，$b=0$ 处 $H_f$ 为零。这证明 (2) 的全空间版，于是 (3) 也可直接去掉 $\mathbf1_I(b)$。

记 $m=M',\ k_0=k'$。按窄横窗稿 (5) 及上节的统一换元，(3) 中 $R_x$ 的输入逼近于
$$
  \mathcal I_{p,q,c}\!\left[
   u(a')\,\widehat g_0(k_0)
    \left(\frac{m^2 U+m k_0 V+k_0^2 W}{m^2+k_0^2}
          -\frac{m^2 U+m(k_0+l_0)V+(k_0+l_0)^2 W}
                      {m^2+(k_0+l_0)^2}\right)\right].
                                                                    \tag{4}
$$
其中 $u$ 为 $a'$ 的任意光滑正紧带测试。事实上 $\chi$ 可任取，参考法窗 $\widehat\rho_0$ 在所需紧段无零点，阶跃因子 $m_\delta(b)$ 趋于固定非零常数，故可实现 $u$。逼近误差在全 Hilbert 范数中对 $q,c$ 一致趋零，截掉 $m$ 的两端后用有界紧段一致收敛即可。适配于 $a$ 的静止空间中，$T_{yy}$ 对应于空间向量 $e_i'-(k/M)e_z'$ 的两次收缩。故 $U,W$ 是两个正交单位轴上的对角读数，$V$ 是非零常数倍的非对角读数。特别 $W-U,V$ 独立张成两个剪切标签，(4) 中的差没有标量迹标签。

## 稠密性与横移

式 (4) 的方括号在 $\mathscr H_{\rm sh}$ 中线性张成稠密。先对每个 $k_0\ne0$ 固定，记
$$
              d_t(m)=\frac{t^2}{m^2+t^2}(W-U)
                          +\frac{mt}{m^2+t^2}V .
$$
只用有理 $l_0$ 即得 $d_{k_0}-d_t$ 在 $t$ 稠密集上的读数。$d_t$ 在 $L^2(dm)$ 连续，且 $t\to0$ 时范数为 $O(\sqrt{|t|})$，故线性闭包包含所有 $d_t$。取 $t$ 与 $-t$ 就分开两行。两行的标量函数族在 $L^2(dm)$ 都稠密。若 $v$ 与某行正交，则有限复测度 $v(m)dm/(1+m^2)$ 或 $m v(m)dm/(1+m^2)$ 对常数与全部 $(m^2+t^2)^{-1}$ 的积分为零。具体先在 $t=1$ 得常数项，再用两份分母作差，$t=1$ 可连续取回。这些函数的闭线性张成含有其有限乘积，由分式分解及重参数极限即可，故在单点紧化上一致稠密，推出 $v=0$。再用任意 $u,\widehat g_0$ 和可数个有理 $l_0$ 消去对 $a',k_0$ 的积分，零点与被排除的单个 $k_0$ 都是零集。这证明稠密性。

于是 (3) 去带后给任意固定 $F$ 的 $c$ 平均结论，因为各嵌入的算子范数一致有界。最后
$$
  \big|\|R_x\mathcal I_{p,q,c+h}F\|-\|R_x\mathcal I_{p,q,c}F\|\big|
               \le |h|\,\|[k,R_x]\|\,
                                \|\mathcal I_{p,q,c}F\| .
$$
确实 $\mathcal I_{p,q,c+h}=e^{-ihk}\mathcal I_{p,q,c}$。对包含 $J$ 的稍大区间使用平均版即可得 (1)。

**边界。** (4) 中的差消去迹标签，故没有用稠密性得到该标签的结论。也未得到剪切空间单位球上的算子范数小量或 $q>\sqrt p$ 的一致结论。
