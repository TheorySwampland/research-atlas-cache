# 子代数的光向能量上界提升到全空间

这里给出一个半侧模平移的一般结论，再用于[单原子生成场 (1)、(3)](../commutator/generator.md)。主证明用 [Ceyhan–Faulkner，Lemma 1 及 Theorem 1](https://arxiv.org/pdf/1812.04683) 的有限能量情形。两次相对熵的比较用 [On Singular Limits of Relative Entropies，Theorem 2.1 (1)、(3)、(4)](https://link.springer.com/article/10.1007/s00220-025-05498-w#Sec2)。未独立重证两文的结果。

## 结论

设 $(\mathcal N,\mathcal H,\Omega)$ 是标准楔，$L\ge0$ 自伴，$L\Omega=0$，$U(t)=e^{itL}$ 在 $t\ge0$ 时向内。取保真空正规条件期望 $E:\mathcal N\to\mathcal A$，真空投影 $P$ 为到 $\mathcal H_0=\overline{\mathcal A\Omega}$ 的正交投影，即
$$
              P C\Omega=E(C)\Omega,\qquad C\in\mathcal N .
$$
假定 $P$ 约化 $L$。记 $L_0=L|_{\mathcal H_0}$。$\mathcal A$ 在 $\mathcal H_0$ 上的表示正规忠实，以下与 $\mathcal A$ 本身等同。

取从属于 $\mathcal A$ 的任一正自伴算子 $R$，$R_0$ 为其在 $\mathcal H_0$ 上的实现。也可先给 $R_0$，再由谱投影唯一提升到 $\mathcal A$。若 $c,d\ge0$，则有二次型含义的蕴含
$$
           \boxed{\qquad R_0\le c+d L_0
                         \quad\Longrightarrow\quad
                              R\le c+d L .\qquad}                   \tag{1}
$$
特别，任意从属闭算子 $T_0$ 满足
$$
      \|T_0 u\|^2\le c\|u\|^2+d\|\sqrt{L_0}\,u\|^2
                        \quad (u\in\operatorname{Dom}\sqrt{L_0})
$$
时，提升到全空间的 $T$ 以原常数满足同一式，定义域含 $\operatorname{Dom}\sqrt L$。用 $R_0=T_0^*T_0$ 即可。甚至有
$$
                \|T(1+L)^{-1/2}\|
                          =\|T_0(1+L_0)^{-1/2}\| .                \tag{2}
$$
这里从属提升对无界算子按极分解及谱投影定义，未在任意向量上以 $P$ 压缩反推能量上界。

## 相容的条件期望

对 $t\ge0$ 令 $\mathcal N(t)=U(t)\mathcal N U(-t)$，$\mathcal A(t)$ 同理。这两族各自递减，且
$$
                   E|_{\mathcal N(t)}:\mathcal N(t)
                                      \longrightarrow\mathcal A(t)
                      \quad\text{是保真空条件期望}.                 \tag{3}
$$
确实 $E(U(t)C U(-t))\Omega=P U(t)C\Omega=U(t)E(C)\Omega$，用分离性即得。故在原空间及子空间上都有半侧平移。这里的标准性只指真空循环且分离，无须对两平移楔之间的相对交换子代数另有循环性。模群对 $U$ 的伸缩关系由半侧平移的 Borchers 关系给出，两份使用同一时间单位。

设 $\psi$ 为单位向量，$\omega$ 为真空态，$\rho$ 为 $\psi$ 的向量态。记相对熵
$$
              D(t)=S_{\mathcal N(t)}(\rho\|\omega),\qquad
              D_0(t)=S_{\mathcal A(t)}(\rho\|\omega).
$$
先假设 $D(0)<\infty$。由条件期望链式等式和 (3)，
$$
         D(t)-D_0(t)
                 =S_{\mathcal N(t)}(\rho\|\rho\circ E)
                         \quad(t\ge0) .                            \tag{4}
$$
右边用的是同一对态在递减代数上的限制，故非增。单独的 $D_0(t)\le D(t)$ 不能给出这个结论。

## 两层都有有限能量纯化的稠密测试

选 $\psi=D\Omega$，其中 $D\in\mathcal N'$ 对 $U$ 平移有两次有界范数导数，且对 $\Delta_\mathcal N^{is}$ 的模作用整解析。这里作为算子的 $D$ 与函数 $D(t)$ 以是否有参数区别。此类向量的线性空间在 $\operatorname{Dom}\sqrt L$ 的图范数稠密。事实上先对 $\mathcal N'\Omega$ 作负时间支撑的紧支光滑平移卷积。固定卷积核是 Hilbert 空间到图域的有界映射，近恒等核在图域强趋恒等。再以模群的 Gaussian 卷积使算子整解析，图收敛由模群对 $L$ 的伸缩关系给出。平移的前两次导数由相同伸缩关系至多付模参数的指数，仍可积。对卷积使用强算子积分即可，前两阶的范数可微性由下一阶导数的一致余项给出。

归一化后，$\rho|_{\mathcal N}\le\|D\|^2\omega|_{\mathcal N}$，故 $D(0)$ 有限。同时 $\psi=A\Omega$ 对某个有界 $A\in\mathcal N$ 成立。确实 $J D^* J\in\mathcal N$，在真空上的向量是 $\Delta_\mathcal N^{-1/2}D\Omega$，对它作模作用的 $-i/2$ 延拓即可。故对楔相对熵亦有限。由 [Ceyhan–Faulkner，Lemma 1，式 (2.19)](https://arxiv.org/pdf/1812.04683#page=7) 的熵差公式和对楔相对熵非减，
$$
                D(s)-D(t)\le 2\pi(t-s)\|\sqrt L\,\psi\|^2
                                       \quad(0\le s<t).            \tag{5}
$$

要在子空间使用有限能量纯化版本，令
$$
       X=P D^* D P|_{\mathcal H_0},\qquad
                       \psi_0=X^{1/2}\Omega .
$$
因 $D$ 与 $\mathcal A$ 交换，$P$ 约化 $\mathcal A$，故 $X$ 在子空间的对代数内，$\psi_0$ 实现 $\rho|_{\mathcal A}$。不需假定 $X$ 可逆。令 $X(t)=U(t) X U(-t)|_{\mathcal H_0}$。这是 $D^*D$ 全平移的压缩，故二阶导数统一有界。由 $X(t)\ge0$，任意单位向量 $v$ 满足
$$
         |\langle v,X'(t)v\rangle|
                    \le C\sqrt{\langle v,X(t)v\rangle}.
$$
这是非负标量函数及其二阶导数上盖的 Taylor 估计。因而对 $\lambda\ge1$ 有 $\pm X'(t)\le\lambda X(t)+C'/\lambda$。沿正负方向分别积分，在 $\lambda |t|\le1$ 时
$$
                 X(t)\le e^{\lambda |t|}X(0)
                                          + C'' |t|/\lambda ,
$$
且可交换 $X(0),X(t)$。用平方根的算子单调性，常数项与另项交换，得
$$
     \|X(t)^{1/2}-X(0)^{1/2}\|
                  \le C_1(\lambda |t|+\sqrt{|t|/\lambda})
                  \le C_2 |t|^{2/3}
               \qquad(\lambda=|t|^{-1/3},\ 0<|t|\le1).
$$
由真空不变性，$\|(U(t)-1)\psi_0\|$ 有同一上盖。因此 $\int_{\mathbb R}\|(U(t)-1)\psi_0\|^2 dt/t^2<\infty$。按谱定理，该积分是 $\|\sqrt{L_0}\,\psi_0\|^2$ 的固定正倍数，故确有有限能量纯化。

## 变分和传递

由 [Ceyhan–Faulkner，Theorem 1，式 (3.2)](https://arxiv.org/pdf/1812.04683#page=14)，在几乎每个 $t>0$，
$$
              -D_0'(t)=2\pi\inf_{\varphi}\|\sqrt{L_0}\varphi\|^2 .
                                                                    \tag{6}
$$
右端在 $\mathcal H_0$ 的单位向量中取，要求在 $\mathcal A(t)$ 上实现 $\rho$ 的限制，子空间对楔的相对熵有限。这正是所引定理的限制，后面只在这个集合中取下确界。其输入相对熵 $D_0(t)$ 在 $t\ge0$ 有限，纯化 $\psi_0$ 有有限能量，均已核查。由 (4) 和 (5) 得 $-D_0'(t)\le2\pi\|\sqrt L\,\psi\|^2$。

令 $R_K=\min(R,K)$。在 (6) 成立的每个 $t$，$U(t)R_K U(-t)\in\mathcal A(t)$。对 (6) 中各纯化用假设的子空间能量界，
$$
 \begin{aligned}
    \langle\psi,U(t)R_K U(-t)\psi\rangle
      &=\langle\varphi,U(t)(R_K|_{\mathcal H_0})U(-t)\varphi\rangle\\
      &\le c+d\|\sqrt{L_0}\varphi\|^2 .
 \end{aligned}
$$
取下确界，至多为 $c+d\|\sqrt L\,\psi\|^2$。沿满测集送 $t\downarrow0$，由 $R_K$ 有界得同一上盖。对每个固定 $K$，由图稠密性去掉 $\psi$ 的额外假设，再送 $K\to\infty$ 即得 (1)。此处不需要熵在端点有导数或下确界取到。

另一种证明可直接用 [Faulkner，Theorem 1，式 (1.2)–(1.3)](https://arxiv.org/pdf/2611.11920#page=4)。该预印本的积分公式允许子空间预先没有有限能量纯化。对 $D(0)<\infty$ 的输入由 (4) 及两侧的积分公式，零点右连续给出子空间最小光向能量不超过原空间最小光向能量。这省去对模整解析和 $X^{1/2}$ 的处理。主证明未依赖这项推广。

## 单原子场

取 [纯有限原子期望](inverse.md#一份有隙的辅助平移表示)与 $L=b$。在[生成场稿 (1)、(3)](../commutator/generator.md)的前提下，任意 $\xi\in\mathcal K_1\cap\operatorname{Dom}b^{-1/2}$ 的自伴场以谱投影提升到原 $\mathcal N$，记作 $\widetilde T_\xi$。有
$$
   \boxed{\quad
       \|\widetilde T_\xi u\|^2
         \le 2\|\xi\|^2\|u\|^2
               +4\|b^{-1/2}\xi\|^2\|\sqrt b\,u\|^2
                  \qquad(u\in\operatorname{Dom}\sqrt b).
      \quad}                                                       \tag{7}
$$
在子空间由两份生成消灭界和三角不等式平方得出，应用 (1) 即可。若 $\xi$ 的原子限在 $I$，还可将右端最后的 $b$ 换成 $L_I=\sum_{y\in I} l_y$。确实在[生成场稿的分格证明](../commutator/generator.md#仅用光向能量的估计)只需对 $I$ 中可作新原子的格求和，Cauchy 权可改为相应输出的 $L_I$。$L_I$ 向内且被同一投影约化，故 (1) 适用。这里 $b^{-1/2}\xi$ 不变。

还有一项用于辨认提升。全空间中若两个从属于 $\mathcal N$ 的闭算子 $T,S$ 满足 (7) 这类上盖且 $T\Omega=S\Omega$，则在 $\operatorname{Dom}\sqrt b$ 上相同。先在 $\mathcal N'$ 的 $b$ 光滑算子作用于真空的向量上用从属性，再以图稠密性延拓即可。这一论证没有把从属于相反两楔的同真空向量算子视作相同，也没有断言 (7) 足以给有界菱形的局域性。
