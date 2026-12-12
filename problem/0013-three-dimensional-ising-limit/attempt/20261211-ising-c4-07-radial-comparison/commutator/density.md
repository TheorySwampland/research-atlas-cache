# 互异位置与分离质量的联合绝对连续

本端 ising-c4-07，Lacia。取[多次乘子的图域 (1)–(5)](power.md)及其候选条件，另用[有限散度的秩判据 (1)](rank.md)。本页加强 [06 的相位共振 (1)](../../20261211-c4-06-exterior-response/scalar/atom.md)，除了质量平方的二重对易子，还用 $J$ 的二重对易子。这里说的分离质量是标量概率给若干互离块的概率质量，物理质量仍记 $M$。

## 结论

在内部交换谱中取一份有限控制测度 $\sigma(d\omega)$。每个谱点的概率 $p=p_\omega$ 有质心零，$G(f)=\mu(f)$ 是 $p(f)$ 乘法。以下先限于 $\lambda=\sqrt{\kappa}>0$，即 $p\ne\delta_0$ 的部分。记
$$
           d\pi_m=\sigma(d\omega)\prod_{i=1}^m p_\omega(dx_i).
$$
允许重数。改变为关于 $\sigma$ 绝对连续的任意有限控制权不影响以下结论。

* 每个整数 $m\ge1$，$\pi_m$ 限于 $x_i$ 两两互异后在 $\mathbb R^m$ 的投影对 Lebesgue 测度绝对连续。若有重复，可先按相同位置分组，在每个等式层只读每组的一个代表，仍有同样的绝对连续性。
* 在恰有 $n\ge2$ 个原子的有限支撑层，按 $x_1<\cdots<x_n$ 编号，写 $w_i=p(\{x_i\})$。则
$$
         \boxed{\quad (x_1,\ldots,x_{n-1},w_1,\ldots,w_{n-1})
              \text{ 的联合分布对 }\mathbb R^{2n-2}
                                   \text{ 的 Lebesgue 测度绝对连续} .\quad} \tag{1}
$$
其余两个量由总概率和质心条件决定。特别任何固定权重的双原子实现都不能在此层占正测度。对于无限支撑的概率，可同时读任意有限个不同的孤立原子的位置及质量，亦有联合绝对连续性。
* 对任意固定实 $h\in C_c^\infty(\mathbb R)$，$p(h)$ 的分布在下述例外层之外绝对连续。例外层是存在 $c,d\in\mathbb R$ 使 $h(x)=cx+d,\ h'(x)=c$ 均在 $p$ 几乎处处成立。特别在 $p(h'^2)=0$ 而 $p(h^2)>p(h)^2$ 的层上亦绝对连续。

第一条排除了互异位置命中任一预先固定的 Lebesgue 零集，包括固定的非平凡线性关系。它没有推出条件于单个 $\omega$ 时 $p$ 自身有密度。

## 读数与两个方向

允许整数 $m,k\ge0$，$m+k=N\ge1$。固定实光滑紧剖面 $h_1,\ldots,h_k$，取
$$
          y=(x_1,\ldots,x_m,p(h_1),\ldots,p(h_k)),
       \qquad H_\varphi=\int \varphi(y)\,dp^{\otimes m}(\mathbf x),
                 \qquad \varphi\in C_c^\infty(\mathbb R^N;\mathbb R).
$$
这里及证明中先在全谱工作，包括可能的 $\lambda=0$。$m=0$ 时没有位置积分。对实 $g\in C_c^\infty(\mathbb R)$，写 $L=G(g)$，
$$
 \begin{aligned}
  \Gamma(g,h)&=p(g'h')-p(g')p(h'),\\
  B(g,h)&=p(x g'h'-(gh)')+p(g')p(h)+p(h')p(g).
 \end{aligned}
$$
在每个样本上有两份实方向 $a_g,c_g\in\mathbb R^N$，
$$
 \boxed{\begin{array}{ll}
   a_{g,i}=g'(x_i)-p(g'),&
      c_{g,i}=x_i g'(x_i)-g(x_i)+p(g), \quad 1\le i\le m,\\
   a_{g,m+j}=\Gamma(g,h_j),&
      c_{g,m+j}=B(g,h_j),\quad 1\le j\le k .
 \end{array}}                                                       \tag{2}
$$
主张 $\pi_m$ 在两组方向联合张成 $\mathbb R^N$ 的层上，推到 $y$ 后绝对连续。

取[幂稿 (2)](power.md)的测试族 $\mathcal T$，其中每个 $u$ 还可要求 $u\in\operatorname{Dom} M^2$。由局域物理测试的平移光滑性及取共同满测纤维即可，仍然保留普通空间的稠密性。令 $p_u(d\omega)=\|u(\omega)\|^2\sigma(d\omega)$，$d\pi_{m,u}=p_u(d\omega)\,p^{\otimes m}(d\mathbf x)$。有
$$
 \begin{aligned}
   \int \nabla\varphi(y)\cdot a_g\,d\pi_{m,u}
      &=\Re\langle H_\varphi u,M^2 L u\rangle
                   -\Re\langle M^2u,L H_\varphi u\rangle,\\
   \int\left(\nabla\varphi(y)\cdot c_g-\varphi(y)
                 \sum_{i=1}^m(g'(x_i)-p(g'))\right)d\pi_{m,u}
      &=2\Re\langle H_\varphi u,J L u\rangle
                   -2\Re\langle Ju,LH_\varphi u\rangle .             \tag{3}
 \end{aligned}
$$
右端均可按 $\mathcal V,\mathcal V^*$ 配对，$\mathcal V=\operatorname{Dom}(1+M^2)^{1/2}$。第一行是质量型的一半双对易子，第二行用[幂稿 (1)](power.md)的链式法则。对位置槽的单项 $f(x_i)$，
$$
     B(g,f)=p((x g'-g+p(g))f')-p((g'-p(g'))f).
$$
故有 (3) 第二行的零阶项。先对位置槽的光滑紧张量积乘其余槽的多项式使用两式。一般 $\varphi$ 可在所有位置槽的固定大盒上作光滑周期逼近，再在各槽乘一次恒为一于原支撑投影的紧截断，其余槽只须在覆盖 $p(h_j)$ 值域的固定盒上多项式逼近。所需图收敛如下。

记 $\mathcal V$ 图范数为 $\|\,\cdot\,\|_{\mathcal V}$。设 $p_{M^2u}$ 为同样定义的向量权。有
$$
   \|H_\varphi u\|_{\mathcal V}^2
      \le C\int (|\varphi(y)|^2+|\nabla\varphi(y)|^2)
                                \,(p_u+p_{M^2u})(d\omega)\,dp^{\otimes m}.
                                                                         \tag{4}
$$
确实 $|H_\varphi|^2\le H_{|\varphi|^2}$，控制普通范数和质量型中的 $\Re\langle M^2u,H_\varphi^2u\rangle$。余项 $\frac12[H_\varphi,[M^2,H_\varphi]]$ 是以下函数在 $p$ 下的方差，
$$
   z\longmapsto
     \sum_{i=1}^m\int \partial_i\varphi(y)\big|_{x_i=z}\,
                                      \prod_{l\ne i}p(dx_l)
         +\sum_{j=1}^k h_j'(z)\int\partial_{m+j}\varphi(y)\,dp^{\otimes m}.
$$
对张量积直接用乘法法则，方差受 $C H_{|\nabla\varphi|^2}$ 控制。由此得到 (4) 和一般逼近的图收敛，再以有界收敛传递 (3)。

## 在读数空间逼近散度

从 $\mathcal T$ 中取可数稠密族 $u_l$，可含其有理复线性组合。选有限控制测度 $\sigma$ 使每个 $p_{u_l}+p_{M^2u_l}\le C_l\sigma$。例如取这些向量的标量谱测度的正权可和混合，由普通稠密性知与原控制测度等价。记 $\tau=y_*\pi_m$。每个 $u=u_l$ 及 $g$ 给出的两行
$$
 \frac{d\,y_*(a_g\pi_{m,u})}{d\tau},\qquad
 \frac{d\,y_*(c_g\pi_{m,u})}{d\tau}                                  \tag{5}
$$
都在[秩稿](rank.md)的 $\mathcal A_\tau$ 中。

以第二行为例。因 $Lu\in\mathcal D$，$JLu\in\mathcal V^*$。以普通 Hilbert 向量在 $\mathcal V^*$ 中逼近它，误差小于 $\epsilon$。换掉后 (3) 右端及左端移过来的零阶项全是 $\varphi$ 对有限测度的积分。比如与固定普通向量 $w$ 配对的 $\langle H_\varphi u,w\rangle$ 是将 $\langle u(\omega),w(\omega)\rangle\sigma(d\omega)\,dp^{\otimes m}$ 推到 $y$ 后的积分。剩余误差由 (4) 受
$$
 C_l\epsilon\,\|(\varphi,\nabla\varphi)\|_{L^2(\tau;\mathbb R^{1+N})}
$$
控制。将这个实泛函从所示测试的闭张成延到整个二次空间，按 Riesz 表示为 $\int (r\varphi+e\cdot\nabla\varphi)d\tau$，其中 $\|(r,e)\|_2\le C_l\epsilon$。因此 (5) 第二行减去 $e$ 后，乘回 $\tau$ 的散度是一份有限测度，且 $e$ 的一次范数趋零。第一行只用 $Lu\in\mathcal V$，使 $M^2Lu\in\mathcal V^*$，同证。

对 $g$ 取可数份光滑紧支稠密表，在每一固定紧盒中可作一阶一致逼近。由[秩稿 (1)](rank.md)，在 $\tau$ 的奇异部分，(5) 全部行同时秩亏。故有 Borel 零 Lebesgue 测度集 $S$ 承载奇异部分，及 $S$ 上可测单位向量 $e(y)$ 正交于这些行，取可数 Gram–Schmidt 后在正交补中按首个非零坐标投影归一即可。在 $S$ 外延为零。

需排除在推前时仅因不同谱点抵消而秩亏。对每个有界 Borel 测试 $a(y)$，
$$
                \int a(y)e(y)\cdot c_g\,d\pi_{m,u_l}=0 .
$$
把内层样本先按 $p^{\otimes m}$ 积分，所得乘子有界。因 $u_l$ 普通稠密，它的所有对角向量配对为零，故乘子几乎处处为零。对 $a$ 取可数生成代数，得在几乎每个固定 $\omega$，$e(y)\cdot c_g=0$ 于 $p^{\otimes m}$ 几乎处处。这里 $y$ **保留全部样本坐标**，故固定 $\omega$ 时不再有条件平均的损失。$a_g$ 同理，再对全部光滑 $g$ 用连续性。于是 $\pi_m$ 几乎所有映到 $S$ 的样本都只能落在 (2) 秩亏的层上，证明主张。

## 满秩的应用

先取 $k=0$。若 $l\in\mathbb R^m$ 湮灭全部 $a_g$，则
$$
              \sum_i l_i\delta_{x_i}=\left(\sum_i l_i\right)p .
$$
确实两端差测度的分布导数为零，且为有限测度。再湮灭 $c_g$ 使 $\big(\sum l_i\big)p(xg')=0$。对 $\lambda>0$ 可取 $g$ 为 $x^2$ 的大紧截断，$p(xg')\to2\lambda^2>0$。所以 $\sum l_i=0$，由互异得 $l=0$。重复位置按所选代表积分，其余样本积分至多一，得第一条及相应等式层结论。

再考虑有限个互离的块，取光滑紧支 $h_i$ 使在 $p$ 的支撑上它们分别等于相应块的指示函数，且 $h_i'=0$。设每块有正质量且还留有正质量在块外。只用固定可数份有理区间与光滑截断，就能覆盖以下孤立原子的情形。对质量槽有 $a_{g,m+i}=0$，$c_{g,m+i}=-\operatorname{Cov}_p(g',h_i)$。后者随着 $g$ 变化张成全部质量方向，因为若某个线性组合与所有 $g'$ 协方差为零，则同样由有限测度的分布导数为零知该组合同于常数。块外质量为正迫使常数为零，逐块再得全部系数为零。

若另读 $m$ 个互异位置，且 $p$ 不支在它们上，前述 $a_g$ 已张成全部位置方向。于是 (2) 中联合方向满秩。对有限支撑取前 $n-1$ 个原子各为一块，并读相应 $n-1$ 个位置。条件抽样恰好按序抽到它们的概率是 $\prod_{i<n}w_i>0$，去掉该严格正权保持绝对连续，得 (1)。无限支撑层对任意有限组孤立原子同理。此处未把无间隙的非孤立原子质量当成光滑乘子。

最后 $m=0,k=1$ 时，若全部 $a_g$ 均为零，则 $h'=c$ 于 $p$ 几乎处处。于是 $B(g,h)=p((cx-h+p(h))g')$。其对全部 $g$ 为零等价于 $h=cx+p(h)$ 于 $p$ 几乎处处。由 (2) 的主张即得第三条。

**范围。** 各条均在上游候选条件下成立。满秩只给绝对连续性，未给有界密度或定量距离指数，也未排除权重连续变化的离散概率。
