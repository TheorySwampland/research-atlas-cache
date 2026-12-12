# 二原子开坐标里的两个一阶项

本端 ising-03，Lacia。2026-12-12 UTC。作为[倾斜波](tilt.md)证明的一环，取其二原子分支及记号。主要使用 06 [角向稿 (2)–(8) 及末段](../20261211-c4-06-exterior-response/invariant/angular.md)（Git blob f1d4795b10）、07 [转动链式 (1)](../20261211-ising-c4-07-radial-comparison/commutator/power.md)（d58b13f051）、02 [有界剖面质量型](../20261211-ising-c4-02-entropy/review/internal.md)与[角型局部化](../20261211-ising-c4-02-entropy/seam/connection.md)（142d92ecf7）。**在总量可无穷的测度上，采用 06 末段所述有限窗向量传递，保留 07 转动链式在 $Z_p$ 上对原点取零的光滑紧窗的版本。** 文末说明局部化已磨光的 $J N_v$ 时的用法。物理输入均按候选。$\mu$ 的整个交换谱不要求只有二原子。只在 $Z$ 所见的谱点上使用二原子假设。

## 局部向量公式

取开坐标 $\lambda>0,\ 0<\theta<\pi$，令 $t_+=\sin^2(\theta/2)$、$t_-=1-t_+$，$a_+=\cot(\theta/2),\ a_-=-\tan(\theta/2)$，$x_i=\lambda a_i$。概率为 $\sum_i t_i\delta_{x_i}$。写
$$
      Z=c/\lambda,\qquad T=iC,\qquad {\cal T}=Tc/\lambda ,
$$
其中 $C$ 是 08 [真长度联络](../20261211-ising-c4-08-even-spectrum/ward/connection.md)的型。$\mathcal T$ 按角型对偶读，绝未假设 $Tc$ 是普通向量。对开坐标的光滑紧支函数 $F$，有
$$
 \boxed{\begin{aligned}
 M^2(FZ)&=(-F_{\lambda\lambda}+2F_\lambda/\lambda)Z
                                      -2(F_\lambda/\lambda){\cal T},\\
 J(FZ)&=(F_{\lambda\theta}-F_\theta/\lambda)Z
                               +F_\lambda R_\lambda+F_\theta R_\theta .
 \end{aligned}}                                                     \tag{1}
$$
$R_\lambda,R_\theta$ 是两份局部 $\mathcal V^*$ 元素。所谓局部是可以先给二者乘一个紧支窗，计算在窗内部的系数作用，最后在重叠处结果相同。两行都是在全体图测试上的向量等式，保留在 $c$ 的乘子循环方向之外的分量。

第一行即 06 角向稿 (8) 的齐次版本。具体对 $F=\lambda\xi(\lambda)\eta(\theta)$ 取该稿的 $n=0$，按 $M^2=(1+M^2)-I$ 得出。该稿用到 02 局部化在角梯度为零时给 $[A,\eta]c=0$ 和 $[T,\eta]=0$，从而
$$
      (A-9/4)\eta c=-3T(\eta c),\qquad
      \|T(\eta c)\|_{\mathcal V_A^*}\le C_0\|\eta c\|_{\mathcal N},
        \quad\mathcal V_A=\operatorname{Dom}\sqrt{1+A}.
$$
按此把 $h{\cal T}$ 定义为 $\lambda^{-1}T(h(\lambda,\cdot)c)$。对任一正长度紧带的平滑角坐标测试作有限张量逼近即可。后文另需检验这个定义与读数乘法相容。

## 读数乘法的局部化

采用 06 [二原子坐标的实现](../20261211-c4-06-exterior-response/invariant/binary.md#倾斜读出权重导数)。任一开坐标紧片连同稍大邻域可由有限个离零紧窗的读数盒覆盖。先在正负各选一枚窗，在所需位置邻域为一。由两窗的读数及各自乘位置的读数，求出正负两点的坐标，再恢复 $\lambda,\theta$。只在两份质量都下有正界处作除法。在二原子面上，只要两窗均有正质量，位置本身由该除法准确恢复，即使所用窗在实际位置的值小于一。可在盒中作光滑延拓，使支撑在两窗读数均有正下界的集合内，二原子面上的支撑紧含于开坐标。允许对有限组坐标窗同时作此操作。由此实现的全谱乘子作用在 $\mathcal V$ 及其对偶上有界。

若 $F,G$ 均由此类读数给出，则按 06 角向稿 (3)–(4) 及质量型的乘积法则，在二原子向量 $Z$ 上有
$$
 \begin{aligned}
 J(FG Z)&=G J(FZ)+F J(GZ)
                       +(F_\lambda G_\theta+F_\theta G_\lambda)Z,\\
 M^2(FG Z)&=G M^2(FZ)+F M^2(GZ)-2F_\lambda G_\lambda Z .
 \end{aligned}                                                       \tag{2}
$$
第二行也可直接用 $M^2 Z=0$ 的局部调和式及质量的二重对易子。所有乘子在全谱的支撑都使真长度有正下界，$FZ$ 和 $GZ$ 作为向量在两端只见开坐标紧片。因此可先截在稍大的正长度紧带，去截断时调和项只测到离开 $FZ,GZ$ 支撑的测试，按长度局部性为零。若 $G$ 在二原子面上恒为零，(2) 给 $GJ(FZ)=GM^2(FZ)=0$。若 $G$ 仅在 $F$ 支撑邻域内为零，先在二原子面上将 $G$ 乘与 $F$ 分离的截断。分离的两乘子可选在全读数盒上支撑分离。此时 $GJ(FZ)=0$ 可直接从 06 角向稿 (3) 得到，因为所有系数在 $G$ 的支撑上消失，质量项同理。另一做法是在 (2) 中先以一个在 $F$ 支撑附近为一、且与 $G$ 的二原子支撑不相交的乘子作用在等式两边，再用读数盒中的支撑局部性。由此 $J(FZ), M^2(FZ)$ 允许在二原子开坐标直接乘局部光滑系数。若系数在盒中延拓时也需要在读数全零处取非零值，可使用常数加上述乘子的形式。

取第一行质量公式，令 $F_\lambda/\lambda$ 在某个局部盒内为一。$\mathcal T$ 此处的读数乘法与上述角定义相容，可如下验证。对任意坐标窗 $G$，其乘子在每个固定 $\lambda$ 上与 $T$ 按型对易，因它为无量纲位置的光滑紧窗 $g(\lambda y)$ 的读数的光滑函数。08 联络型 (3) 先对多项式成立，再在紧 $\lambda$ 带上用一阶导数逼近。故 $G T(h c)=T(G h c)$，右侧只取二原子面值。真长度光滑乘子也按同一解释作用。因此第一行的右端是局部模上的等式。

由 (2)，映射
$$
          F\longmapsto J(FZ)-(F_{\lambda\theta}-F_\theta/\lambda)Z
$$
满足一阶 Leibniz 法则。它对固定紧片上的平滑函数拓扑连续。事实上以同一组光滑读数恢复坐标，06 角向稿 (3) 中的 $J(G_j Z)$ 为固定图对偶，一阶导数系数连同其乘子范数由 $F$ 的前二阶一致范数控制，二阶项为固定支撑上的普通向量。故可先对坐标多项式应用 Leibniz 法则，再以紧盒上的光滑逼近传递。将映射分别作用到局部等于 $\lambda,\theta$ 的两枚紧支函数即得 $R_\lambda,R_\theta$，从而有 (1) 的第二行。局部乘子恒一时导子取零。

## 两相位的系数

在任意开坐标紧片内，取 $Q_v$ 为[主稿 (2)](tilt.md)。有
$$
 \boxed{\begin{aligned}
    Q_v&=\sum_{i=\pm}e^{ivx_i}(H_i+v^{-1}G_i),\\
    H_i&=-2t_i\left(a_i^2{\cal T}+a_i R_\lambda
                                 -\lambda(1+a_i^2)R_\theta/2\right),\\
    G_i&=-2it_i a_i\left({\cal T}/\lambda-R_\theta\right).
 \end{aligned}}                                                     \tag{3}
$$
核算时取 $F=1-\sum_i t_i e^{ivx_i}$。在此紧片 $v\partial_vF=\lambda F_\lambda$。常数一贡献为零。对单个 $F_i=-t_i e^{ivx_i}$ 写 $k=i v a_i$，有
$$
      t_i'=t_i a_i,\quad a_i'=-(1+a_i^2)/2,\quad
      (F_i)_\lambda=kF_i,\qquad (F_i)_\theta=(a_i+\lambda k')F_i .
$$
在 $v^2Q_v$ 中，按 (1) 不含 $\mathcal T,R_\lambda,R_\theta$ 的显式 $Z$ 项系数除以 $F_i$ 后为
$$
   -\lambda k^3+2k^2-2k/\lambda+v^2\lambda k
                          -2iv(k a_i+\lambda k k'-a_i/\lambda)=0 .
$$
其余项直接代入给 (3)。若两份 $H_i$ 在全部紧片上为零，用 $a_+ a_-=-1$、$a_++a_-=2\cot\theta$ 解两个线性方程，得到
$$
           R_\theta={\cal T}/\lambda,\qquad
           R_\lambda=-\cot\theta\,{\cal T}.
                                                                    \tag{4}
$$
于是两份 $G_i$ 也为零。

## 在参数分布上插入坐标窗

说明 (3) 的局部替换为何可在全图对偶中用。取局部读数窗 $\chi$，再取 $\chi_1$ 在同一读数盒上在 $\chi$ 支撑附近恒一，二原子面上的两支撑均在同一个稍大的开坐标紧片。在 $v$ 用紧支光滑系数磨光后，$u=\int \eta(v)N_v\,dv\in\mathcal V$，$J u\in\mathcal V^*$，由主稿 (2) 前的相位微分，或 06 角向稿末段的分部积分。$M^2$ 的局部性直接给 $\chi M^2 u=\chi M^2(\chi_1 u)$，可用一枚介于两窗之间的平滑读数的二重对易子。对 $J$ 采用本端复核时得到的下述做法，只需作用在调和波上的链式。

写 $u=\mu(f)Z$，$f(x)=\int\eta(v)(1-e^{ivx})dv=c_0+g(x)$，其中 $g$ 为 Schwartz 函数。取 $f_R=f(x)\rho(x/R)$，$\rho$ 光滑紧支且在零附近等于一。对固定 $R$，07 链式在 $Z_p$ 上允许光滑紧窗 $f_R(0)=0$，按 06 [实位置测试 (1)](../20261211-c4-06-exterior-response/limit/endpoint.md)送 $p\to0$，可如 06 角向稿末段用于 (2)。在二阶项中还须有短端的上盖。这里对 $\chi,\chi_1$ 及其构造所用的离零窗，和 $f_R$ 的 $\mathcal B$ 混合项均为 $O_R(\min(1,\lambda^2))$，由短端离零窗的读数及导数读数为 $O(\lambda^2)$ 得到，单个 $f_R$ 本身的读数也如此，因质心为零。故按转动链式展开有
$$
       \chi J(\mu(f_R)Z)=\chi J(\chi_1\mu(f_R) Z).
$$
乘 $\chi$ 后，在 $\chi_1$ 的导数上所有项皆消失。右侧的 $\chi_1\mu(f_R)Z$ 在 $R$ 充分大时恒等于 $\chi_1 u$，因为只在二原子面上的固定坐标紧片读取。

左侧有 $J(\mu(f_R)Z)\to Ju$ 在 $\mathcal V^*$ 中成立。事实上 $g(x)(\rho(x/R)-1)$ 在 Schwartz 空间趋零，另一项是常数乘 $\rho(x/R)-1$。以后者为例，其向量为 $-\int R\widehat\rho(Rq)N_qdq$，用 $\rho(x)=\int\widehat\rho(q)e^{iqx}dq$ 的规范。用 06 角向稿末段的相位公式分部积分，$J$ 像的图对偶范数为 $O(R^{-1/2})$。具体地，令 $D_1=\sqrt{1+M^2}$，小 $q$ 时
$$
  \|D_1^{-1}(M^2+q^2)N_q\|
         \le\|MN_q\|+q^2\|N_q\|=O(|q|^{3/2}),
  \quad \|D_1^{-1}(M^2+q^2)\mathscr R(q)U'_q\|=O(|q|^{1/2}),
$$
分别乘 $R^2|\widehat\rho'(Rq)|,R|\widehat\rho(Rq)|$ 后可直接积分，分部时的 $2qN_q$ 项更小。大 $q$ 时只付多项式。相同的分部上盖处理 Schwartz 误差。故可去截断得到 $\chi J u=\chi J(\chi_1 u)$。

磨光后的局部公式于是给 (3) 的参数分布等式。局部坐标波随 $v$ 在任意正紧带上平滑，左端 $Q_v$ 在图对偶连续，故等式可逐个 $v>0$ 使用。
