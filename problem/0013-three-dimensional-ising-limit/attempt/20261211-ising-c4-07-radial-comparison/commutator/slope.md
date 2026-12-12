# 两次远位置读数的比值与同点质量

本端 ising-c4-07，Lacia。取伸缩不变概率，使用 [06 两读数远尾 (1)–(4)](../../20261211-c4-06-exterior-response/light/diagonal.md)、[振荡波投影 (1)](../global/projection.md) 和 [02 长度表示 (3)](../../20261211-ising-c4-02-entropy/contact.md) 的候选条件。以下结论不预设位置律有密度。

## 结论

沿用[反演稿](reciprocity.md)的膨胀位置 $X$、等距嵌入 $\iota$、振荡波 $w_p$。在每个共同谱点的概率 $\rho$ 中读 $x$，令 $W(\rho,x)=\rho(\{x\})$，$\mu^{[2]}(E)=\iota^*W\mathbf1_E(X)\iota$。这是对两次条件独立读数**精确相等**的限制。记 $\mathbb R^\times=\mathbb R\setminus\{0\}$。06 的正测度极限及其分解为
$$
 \begin{aligned}
  R^5\langle Z_1,\mu(R\,dx)\mu(R\,dy)Z_1\rangle
                       &\longrightarrow \beta(dx,dy)
                                 &&\text{于 }(\mathbb R^\times)^2,\\
  \int F\,d\beta &=\sum_{\epsilon=\pm1}\int_0^\infty
           \frac{dr}{r^6}\int F(\epsilon r,\epsilon r u)\,\theta(du),
       &\quad&\int|u|^{5/2}\theta(du)<\infty .
 \end{aligned}                                                       \tag{1}
$$
则有
$$
 \boxed{\begin{gathered}
      \theta\big|_{\mathbb R\setminus\{0,1\}}
              \text{ 有实解析密度},\\
    R^5\langle Z_1,\mu^{[2]}(R\,dx)Z_1\rangle
       \longrightarrow \theta(\{1\})\,\frac{dx}{x^6}
                            \quad\text{于 }\mathbb R^\times .
 \end{gathered}}                                                     \tag{2}
$$
两处收敛均为模糊收敛。故在剩余的严格异点极限中，连比值一也没有奇异质量。一般的模糊收敛不自动允许把极限限制到对角。

## 两个积分核

对非零实数 $p,q$ 写 $a=\max(|p|,|qu|)$、$b=\min(|p|,|qu|)$，令
$F_p=\partial_p^2(p W^{1/2}w_p)$。则
$$
 \boxed{\begin{aligned}
  \langle w_p,Ww_q\rangle
    &=\frac\pi{60}\int_{pqu>0}|u|^2 b
           (10-5b/a+b^2/a^2)\,\theta(du),\\
  \langle F_p,F_q\rangle
    &=\frac{2\pi}5 \frac{\operatorname{sgn}(pq)}{|p q|^3}
                      \int_{pqu>0} b^5\,\theta(du) .
 \end{aligned}}                                                      \tag{3}
$$
特别第一式全部交叉项均非负。第二式含符号，原因在于 $p w_p$ 乘的是有号参数。

取
$$
      g_p(x)=\frac{e^{ipx}-1-ipx+p^2x^2/2}{p^2}.
$$
对紧支离零的光滑 $g$，若 $g(x)=\int \varphi(q)e^{iqx}dq$，令 $B_g=\int q^2\varphi(q) w_q\,dq$。这里与 [06 能量稿](../../20261211-c4-06-exterior-response/light/energy.md) 的 $B_g$ 反号，内积不受影响。06 所引稿 (1) 给
$$
        \langle B_g,W B_k\rangle=\int\overline{g(x)}k(y)\,d\beta .
$$
这也适用于 $g_p$，且 $B_{g_p}=w_p$。具体地，用零点附近为一的光滑紧截断 $\chi$，将 $g_p$ 乘 $\chi(x/T)-\chi(x/\delta)$。右端双线性型由 (1) 和 Cauchy 在 $L^2(dx/x^6)$ 连续，截断在此范数收敛。左端大截断中指数项由 $q\mapsto q^2 w_q$ 连续及多项式增长恢复 $w_p$。其余单项 $x^j\chi(x/T)$ 的像范数为 $O(T^{j-5/2})$，$j\le2$，直接用 $\|w_q\|^2=2A|q|$。小截断中 $g_p(\delta x)\chi(x)$ 的各固定阶光滑范数为 $O_p(\delta^3)$，故像范数为 $O_p(\delta^{1/2})$。

在 (1) 中合并两个符号。由
$$
   \frac{g_p(x)}{x^3}=-\frac i2\int_0^p(1-t/p)^2 e^{itx}dt,
                     \qquad g_q(ux)=u^2 g_{qu}(x)
$$
和 Plancherel，固定 $u$ 的实轴内积在 $pqu<0$ 时为零。其余情形为
$$
        \frac{\pi u^2}2\int_0^b(1-t/a)^2(1-t/b)^2dt.
$$
展开即得 (3) 首式。为求第二式，在正半轴用
$$
   \partial_a^2\big(a(1-t/a)_+^2\big)=2t^2 a^{-3}\mathbf1_{0<t<a}.
$$
第一阶导数在 $a=t$ 连续。对两槽各微分两次的 Fourier 侧积分给
$$
 \frac{\pi u^2}2\operatorname{sgn}(pq)
      \int_0^b \frac{4|u|t^4}{|p|^3|qu|^3}dt .
$$
化简即第二式。严格地说，可先将 $\theta$ 限于离零紧环，在每一固定开象限内作分布微分。首尾两式在参数紧片上都有 $C|u|^{5/2}$ 上盖，故可去截断。导数向量的存在和连续性见下节。

## 固定传递差

在以下乘法公式省略 $\iota$。导数为
$$
  F_p=e^{-ipX}H_p,\qquad
  H_p=W^{1/2}
   \left[-p X^2 Z_p-2i X(Z_p-p v'_p)-2v'_p-pv''_p\right].           \tag{4}
$$
关键是 $W X^2\le \Lambda^2$，因为单点对二阶矩的贡献不超过全矩。故
$\|W^{1/2}X^2 u\|\le\|\Lambda^2u\|$，
$\|X u\|=\|\Lambda u\|$。在每个实半轴，$\Lambda^k Z_p$ 对 $k=1,2$ 局部实解析。用 02 长度表示，在参考长度 $s$ 上将 $|p|$ 延为 $\pm p$，于一个不穿虚轴的紧小圆盘内，$s>l$ 的两个输入合计平方范数至多 $C l^{-1}e^{-cl}$。据该稿的参考投影比较，在 $\Lambda>l$ 亦成立。因此每个二幂长度片上全纯，乘 $\Lambda^k$ 后局部一致可和。$v'_p,v''_p$ 本身的解析性由质量有理波直接得到。于是 $H_p$ 在 Hilbert 范数局部实解析。先在正长度紧带及有界位置上求导，再按这些连续上盖用分布导数去带，得到强连续的 (4)。这里 $v_p$ 在零长度没有分量，参见[完整向量式](../global/vector.md)与 [06 零原子](../../20261211-c4-06-exterior-response/scalar/atom.md)。

当 $p-q$ 固定时，$\langle F_p,F_q\rangle=\langle H_p,e^{i(p-q)X}H_q\rangle$ 因而实解析。由 (3) 此核为 $-1$ 次齐次，故 $pq\ne0$ 且 $p\ne q$ 时在两个参数共同实解析。确实只需除以 $|p-q|$ 归到差为 $\pm1$ 的截面，无需对 $e^{i(p-q)X}$ 作任何复延拓。

在 $q=1$、$p=\epsilon z$、$z>0$，$\epsilon=\pm1$，置
$$
 D_\epsilon(z)=\frac{5\epsilon z^3}{2\pi}\langle F_{\epsilon z},F_1\rangle
       =\int_{\epsilon u>0}\min(z,|u|)^5\,\theta(du).
$$
于是 $D_\epsilon'(z)/(5z^4)$ 几乎处处等于 $\theta\{u:\epsilon u>z\}$。其负分布导数为相应半轴上 $|u|$ 的测度，故除 $\epsilon z=1$ 外均有实解析密度。即得 (2) 首行。

## 恢复精确同点

令 $d\tau(s)$ 为 $u>0$ 上 $u^{5/2}\theta(du)$ 在 $s=\log u$ 下的推前。按 (3)，
$$
 \langle e^{t/2}F_{e^t},F_1\rangle
         =\frac{2\pi}5\int e^{-5|t-s|/2}d\tau(s).
$$
左端是实偶函数，由齐次性和交换两槽得到。取对称差商，$s\ne0$ 的被积项趋零，且有常数上盖。向量 $e^{t/2}F_{e^t}$ 的范数恒定，因此
$$
       \lim_{h\to0}|h|^{-1}\|F_{1+h}-F_1\|^2=2\pi\theta(\{1\}).
$$
由 (4) 的解析性可把 $H_{1+h}$ 换成 $H_1$，范数代价 $O(|h|)$。在 $H_1$ 内除 $-W^{1/2}X^2Z_1$ 外每项均在 $X$ 域，再多付 $O(|h|)$ 即可删去。记偶测度 $m(dx)=\langle Z_1,\mu^{[2]}(dx)Z_1\rangle$，偶性由横向反射和实结构合用。遂得
$$
    R\int(1-\cos(tx/R))x^4\,m(dx)\longrightarrow
                          \pi\theta(\{1\})|t| .
$$
左端对所有 $t,R$ 受 $C|t|$ 控制，小 $|t|/R$ 用所证极限，其余用 $\int x^4dm<\infty$。对每个离零光滑紧测试取偶部，以其 Fourier 密度配对并用零点值为零，按
$\int(1-\cos(tx))dx/x^2=\pi |t|$ 得
$R^5 x^4 m(R\,dx)\to\theta(\{1\})\,dx/x^2$。由正性可扩展至连续紧测试，除去 $x^4$ 即证 (2)。

**范围。** 这里未推出 $\theta$ 在离开一的区间上非零或恒为零，也没有排除 $B>0$。反演的输入是同一标量位置律的两次读数，不能用边际律的乘积代替。
