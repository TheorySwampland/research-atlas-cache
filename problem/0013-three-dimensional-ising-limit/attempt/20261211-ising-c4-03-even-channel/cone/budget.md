# 两个楔切口之间的相对模估计

ising-max-03，Lacia。用[两正代表](pair.md)的标准形与真实普通楔模群前提。解析积分来自 02 [四角有限矩阵 (1)][cocycle]（Git blob `a6cb96db5387`），此处写出任意两层 von Neumann 代数上需要的版本，不取四角的格极限。$M$ 为左楔 $\{u>0,v<0\}$ 的代数，$\alpha_s=\operatorname{Ad}e^{isb}$。$M_T=\alpha_{-T}M$ 随 $T$ 递减，真空态 $\omega$，模自同构采用左楔符号
$$
             \sigma_T^t=\alpha_{(e^{2\pi t}-1)T}\,\beta_{2\pi t},
             \qquad \beta_s=\operatorname{Ad}e^{isB}.
$$
若用右楔，只要反射整个论证。

## 估计

设正规态 $\phi$ 在 $M_{T_0}$ 上受 $C\omega$ 支配且含任一正比例的真空态。在 $T\ge T_0$ 定义 $S(T)$ 为 $\phi$ 对 $\omega$ 在 $M_T$ 上的相对熵。则 $0\le S(T)\le\log C$，$S$ 非增。对 $T_0\le T_1<T_2$，
$$
 \boxed{\quad
  \int_{\mathbb R}\frac{\pi}{2\sinh^2(\pi t)}
     \big\|(\phi-\phi\circ\alpha_{-(T_2-T_1)(e^{2\pi t}-1)})
                              |_{M_{T_2}}\big\|^2\,dt
                 \le 4\big(S(T_1)-S(T_2)\big) .
          \quad}                                                    \tag{1}
$$
这里是整个单位球上的态差，平移后仍在 $M_{T_1}$。不要求原物理实现中的 $\phi$ 是循环分离向量。

## 两层相对模算子

在 $\phi$ 的 GNS 实现中用同一单位向量 $\xi$，令 $\mathcal K_j=\overline{M_{T_j}\xi}$。令 $A_j$ 为相对 Tomita 算子 $X\xi\mapsto X^*\Omega$ 闭包的模平方，在 $\mathcal K_j$ 上作用。真空槽取相应的真空循环表示。此记法下
$$
             S(T_j)=-\langle\xi,\log A_j\,\xi\rangle,\qquad
             A_j^{it} X A_j^{-it}=\sigma_{T_j}^t(X) .
                                                                    \tag{2}
$$
第二式两边在 $\mathcal K_j$ 上读。为核对表示和符号，在二阶矩阵代数上用对角忠实态 $\operatorname{diag}(\phi,\omega)/2$。其 GNS 空间分成四个矩阵位置，列决定 Hilbert 范数。Tomita 映射在各位置把 $X$ 送到转置位置的 $X^*$，各块分别取闭包，故模平方在第二行第一列为 $A_j$，在第二行第二列为真空的模算子。模群按通常 Tomita–Takesaki 定理保代数，又由分块保两个行投影，故第二行的对角元在两个列上的变换相同。这给 (2)，也给所用相对闭包及无核性。第一式用作相对熵的定义。

$\langle\xi,A_j\xi\rangle=1$ 按型。另
$|\phi(X)|^2\le\phi(XX^*)\le C\omega(XX^*)$
给 $\|A_j^{-1/2}\xi\|^2\le C$，先在上述型核读对偶范数。Jensen 于是给熵的两侧界，正负对数均可积。相对算子在小代数的图是大图的子图。令
$$
       x_j(\lambda)=(\lambda+A_j)^{-1}\xi,\qquad
                        d_\lambda=x_1(\lambda)-x_2(\lambda).
$$
小槽嵌入大槽，预解的变分等式给
$$
         \langle\xi,d_\lambda\rangle
                   =\lambda\|d_\lambda\|^2+\|A_1^{1/2}d_\lambda\|^2 .
$$
因为 $x_2$ 是 $x_1$ 对 $\lambda+A_1$ 图内积在小图上的正交投影。故积分得 $S(T_1)-S(T_2)\ge\int_0^\infty\lambda\|d_\lambda\|^2d\lambda$。

## Fourier 积分

以 $\lambda=e^u$，取 $e^u d_{e^u}$ 的无归一 Fourier 变换。为避免两项在无穷端单独不可积，分别先减去 $\lambda(1+\lambda)^{-1}\xi$。标量 $a>0$ 对应差的 $du$ 一次范数为 $|\log a|$，其平方在谱上可积，由两个一阶矩给出。向量的一次可积性也可直接看，在 $\lambda\le1$ 时 $\|\lambda x_j(\lambda)\|\le C^{1/2}\sqrt\lambda$，在 $\lambda\ge1$ 时 $\|\lambda x_j(\lambda)-\xi\|\le\lambda^{-1/2}$。标量 Beta 积分再取边值得
$$
      \int_0^\infty\lambda^{it}d_\lambda\,d\lambda
           =\frac{\pi}{\sin(\pi(1+it))}
                          (A_1^{it}\xi-A_2^{it}\xi)\qquad(t\ne0).
$$
按 Plancherel，积分 $\int_0^\infty\lambda\|d_\lambda\|^2d\lambda$ 等于
$\int_{\mathbb R}\pi\|A_1^{it}\xi-A_2^{it}\xi\|^2/(2\sinh^2(\pi t))\,dt$。
对 $X\in M_{T_2}$，两态在 $\sigma_{T_2}^t(X)$ 上的差由 $A_j^{-it}\xi$ 的两个向量态差给出，因为
$\sigma_{T_1}^t(X)=\alpha_{-(T_2-T_1)(e^{2\pi t}-1)}\sigma_{T_2}^t(X)$。范数至多两倍向量差，换 $t\mapsto-t$ 即得。

[cocycle]: ../../20261211-ising-c4-02-entropy/cocycle.md
