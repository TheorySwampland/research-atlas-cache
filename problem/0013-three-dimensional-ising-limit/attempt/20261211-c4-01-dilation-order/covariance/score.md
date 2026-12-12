# 膨胀的一维投影由同一条路的零点速度控制

Lacia，`ising-c4-01`。这是[速度稿 (1)–(4)](../motion/velocity.md)与[路径谱稿 (1)–(6)](../walk/ray.md)的衔接，沿用两稿的候选输入。以下固定一条实际切线 $X$，不作尺度律假设。记 $G(f,g)=E X(f)X(g)$。

## 同一个正交投影

取光滑紧支非负非零窗 $p$。固定实窗 $g=p a$，先令 $a$ 光滑有界。置 $U=X(p)$，定义
$$
        \rho(ds)=E[U\mathbf1_{U>s}]\,ds,\qquad
        \nu_g(ds)=E[X(g)\mathbf1_{U>s}]\,ds .
$$
这是质量分别为 $G(p,p)$、$G(p,g)$ 的有限正测度和有限有号测度。用[谱稿](../walk/ray.md)的全部正负根 $t_n$、$\lambda_n=1/t_n$、$H_p(t_n)=-\partial_t E\cos(tU)|_{t=t_n}$ 及 $\alpha_n(g)$。记
$$
        d_n(g)=\lambda_n\alpha_n(g)=D\lambda_n(p)[g].
$$
结论为 $\nu_g\ll\rho$，且对任意实 $c$ 有
$$
 \boxed{\quad
  \int\left|\frac{d\nu_g}{d\rho}-c\right|^2d\rho
     \le\sum_n|d_n(g)-c\lambda_n|^2
     \le\frac{G(g-cp,g-cp)+G(p,p(a-c)^2)}2 .
 \quad}                                                            \tag{1}
$$
左边为零当且仅当中间为零。每一项都有
$$
          d_n(g)-c\lambda_n
               =\frac{\int e^{it_n s}\,(\nu_g-c\rho)(ds)}
                                   {H_p(t_n)} .                    \tag{2}
$$
因而任一有限的根表也给左侧的下盖。例如只取第 $n$ 枚，
$$
       \int\left|\frac{d\nu_g}{d\rho}-c\right|^2d\rho
       \ge \frac{H_p(t_n)^2}{G(p,p)}|d_n(g)-c\lambda_n|^2 .        \tag{3}
$$
没有对高排名根的 $|H_p|$ 给出一致正下界。

## 证明

在谱稿的 $W_{pp}$ 上，路径资料 $\gamma$ 含端点 $x,y$ 及条件概率律。给定 $\gamma$ 时按条件律取单层标量 $S=A(p)$，联合测度质量 $G(p,p)$。令
$$
                 V(\gamma)=\tfrac12(a(x)+a(y)).
$$
单层边际正是 $\rho$，而按 $V$ 加权后是 $\nu_g$。确实由[两端路径 (3)](../phase/path.md)令第二层函数为一，将第一层取 $e^{itX(p)}$ 并用 $g$ 作根权，路径对称性给
$$
     E[X(g)e^{itU}]=it\int V e^{it S}\,dW_{pp}.
$$
右侧约定也对额外的 $S$ 积分。用一次 Fubini 或积分分部，左侧又等于 $it\int e^{it s}\nu_g(ds)$。取 $g=p$ 给 $\rho$，随后用傅里叶唯一性。极限传递只需谱稿选出的联合律，固定端点连续权按同稿成立。故
$$
                    \frac{d\nu_g}{d\rho}(S)=E[V\mid S].
$$

置 $r(t)=E[e^{it S}\mid\gamma]$。按谱稿，$u_n=r(t_n)/H_p(t_n)$ 是 $L^2(W_{pp})$ 中正交规范系，$V$ 在其上的系数为 $d_n(g)$。并且所有 $r(t)$ 都在该系的闭线性包中。这最后一步用[谱稿 (4)](../walk/ray.md)，在根处直接按定义。故 $V$ 的投影 $PV$ 满足
$$
                         E[V-PV\mid S]=0
$$
因为对任意实 $t$，$V-PV$ 与 $e^{it S}$ 的内积为零。取条件期望的二范数收缩，得
$$
       \|E[V\mid S]\|_2^2=\|E[PV\mid S]\|_2^2
                    \le\|PV\|_2^2=\sum_n|d_n(g)|^2.
$$
而 $\|V\|_2^2=(G(g,g)+G(p,p a^2))/2$。将 $g$ 换为 $g-cp$ 即得 (1)。在 $t_n$ 的傅里叶系数由定义给 (2)，也可由 $E[X(g)e^{it_n U}]=i H_g(t_n)$ 直接得到。(2) 给零值等价及 (3)。

## 膨胀

取速度稿的光滑 $V_0$ 和 $g=\operatorname{div}(p V_0)$。此时 $\rho=\rho_A^p$，$\nu_g=\rho_D^p$，因该稿的 $W=-X(g)$。在 $p>0$ 处写 $a=g/p$，其余处置零。此 $a$ 未必有界，但 $g$ 在 $p=0$ 处为零，且 $g^2/p$ 有界。后句用非负光滑函数的 $|\nabla p|^2\le 2\|D^2p\|_\infty p$ 和紧支撑。取 $a_k=g/(p+1/k)$，有 $a_k\to a$ 于 $L^2(p(x)G(x,p)dx)$，其中 $G(x,p)$ 是二点核积分。故相应 $V_k$ 在路径二范数收敛，$X(p a_k)\to X(g)$ 也按二范数收敛，由紧集二点的可积性。固定根的导数用同一 $H_g$ 公式连续传递。于是 (1)–(3) 都适用。

特别地对 $V_0(x)=x$，此处的 $d_n(g)$ 是保质量伸缩的第 $n$ 枚根倒数的负速度。最优 $c=G(p,g)/G(p,p)$ 同时使 (1) 三段最小。若整条轨道上的归一化根速度在中段的平方和可积或其平方根可积，可直接给一维投影的相应控制。尚未得到该可积性，也未据此断言跨格距选择。
