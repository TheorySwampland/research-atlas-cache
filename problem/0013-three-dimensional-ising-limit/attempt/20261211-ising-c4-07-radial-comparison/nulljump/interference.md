# 正负质量干涉的有界误差

Lacia，ising-c4-07。承接[有符号轴 (5)、(9)–(10)](reverse.md)。这是独立的解析引理。记 $L$ 为自伴算子，$\xi\ge4$，$I=[-\xi/2,\xi/2]$。令 $\eta\in\mathbf1_I(L)\mathcal V$，$\|\eta\|=1$，且对某 $\epsilon>0$ 有 $\langle\eta,|L|^{1+\epsilon}\eta\rangle\le C_0$。记 $D$ 为任意收缩，不要求与 $L$ 对易。则有
$$
    \boxed{\displaystyle
      \left|\int_{\mathbb R} P_1(t-\xi)
        \langle\overline a(t-L)\eta,\,
                         D\overline b(t-L)\eta\rangle\,dt\right|
                 \le {C_{\epsilon,C_0}\over\xi^2}.}
    \tag{1}
$$
$a,b$ 为[主稿 (5)](reverse.md#两种-mellin-公式)的 Gamma 因子，$P_1$ 是高一的 Poisson 核。取 $D=ES^*$ 即可将主稿 (10) 的误差换为 $O(\xi^{-2})$。

## 相位的两次分部

先令 $L$ 只有有限个谱值 $\lambda,\mu$。对 $D$ 的 $(\lambda,\mu)$ 块，相应的乘子是
$$
 \begin{aligned}
     K(\lambda,\mu)
      &=\int P_1(t-\xi)\,a(t-\lambda)\overline{b(t-\mu)}\,dt\\
      &={i\over4\pi}\,G(\lambda-\mu)\,J(\lambda,\mu),\\
     G(z)&=e^{-\pi z/2}\Gamma(1+iz),\\
     J(\lambda,\mu)&=\int_{\mathbb R}
          {e^{-|x|}\over 2\cosh(x/2)}
          \exp i\{(\lambda-\xi)x-(\lambda-\mu)\log(1+e^x)\}\,dx .
 \end{aligned}                                                      \tag{2}
$$
这里内积对第二变量线性。确实用 Beta 公式展开两个 Gamma 因子的乘积，参数为 $1/2+i\lambda-it,1/2-i\mu+it$，积分变量取 $e^x$。交换积分由 $P_1$ 和 $1/(2\cosh(x/2))$ 可积得到，再用 Poisson 变换即可。

所谓乘子上盖 $K_0$ 指把各块乘以相应数值后，算子范数至多为原范数的 $K_0$ 倍。若核为 $\sum_j f_j(\lambda)g_j(\mu)$，可用
$$
    \left(\sup_\lambda\sum_j|f_j(\lambda)|^2\right)^{1/2}
    \left(\sup_\mu\sum_j|g_j(\mu)|^2\right)^{1/2}
$$
上盖，由 Cauchy 即得。可积核和与核的乘积也分别按和、乘积估计。

在整个 $I\times I$ 上，$J$ 的乘子上盖为 $C/\xi^2$。令 $\ell(x)=\log(1+e^x)$，相位导数为
$$
             -B(x)=-\xi+(1-\ell'(x))\lambda+\ell'(x)\mu .
$$
$0\le\ell'\le1$，故 $B^{-1}$ 在乘子范数里按几何级数展开，上盖 $2/\xi$。$B',B''$ 上盖 $C\xi$，所以对 $B^{-1}$ 的一、二阶导数仍有 $C/\xi$ 上盖。指数在每个 $x$ 是两个单位模因子的乘积。将 (2) 的积分在两半轴各分部两次，用 $\partial_x e^{i\phi}=-iB e^{i\phi}$。第一遍在零处的边界项因振幅连续抵消，第二遍零处的导数跳跃项有两个 $B^{-1}$ 因子。两半轴上的振幅和头两阶导数各自绝对可积。逐项使用上述乘子界即得结论。

## Gamma 因子的两个谱带

在 $1+|\lambda|\asymp N$，$1+|\mu|\asymp R$ 的二幂带上，$N,R\ge1$，有乘子上盖
$$
                  \|G(\lambda-\mu)\|_{\rm mult}
                            \le C\sqrt{N R}\log(2+N+R).
     \tag{3}
$$
不妨 $N\le R$。对 $\lambda=N y$ 乘一个在所用 $|y|\le2$ 上为一且支于 $|y|<3$ 的固定光滑截断。按 $y$ 的长度八周期展开，记 Fourier 系数为 $c_j(\mu)$。Stirling 给
$$
       |G(z)|\le C(1+|z|)^{1/2},\qquad
       |G'(z)|\le C(1+|z|)^{1/2}\log(2+|z|).
$$
第二式也可直接用 Gamma 对数导数的收敛级数，在 $n\le 2(1+|z|)$ 用调和和，在尾部用 $C|z|/n^2$。Parseval 因而给
$$
       \sup_\mu\sum_j(1+j^2/N^2)|c_j(\mu)|^2
                            \le C R\log^2(2+R).
$$
另一因子是 Fourier 相位除以 $(1+j^2/N^2)^{1/2}$，其平方和为 $O(N)$。上节的乘子估计给 (3)，反向时在较小的 $\mu$ 变量展开。

把 $\eta$ 限到相应二幂带得 $\eta_N$。由 (2)、(3)，(1) 的左侧至多
$$
      {C\over \xi^2}
         \left(\sum_N \sqrt N\log(2+N)\|\eta_N\|\right)^2
                            \le {C_{\epsilon,C_0}\over\xi^2}.
$$
最后一步只需 $1+\epsilon$ 矩和几何级数。连续谱时在 $I$ 内将 $L$ 近似成有限值阶梯函数，保持谱值在 $I$ 内及同一矩上盖到固定因子。因 $a,b$ 有界连续，(1) 的左边按支配收敛传回。这证明 (1)，没有把 $D$ 的双谱表示当成有限总变差测度。
