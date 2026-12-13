# 平膜二点确定频率及角动量上的正测度

采用[固定标量 (1)–(5)](light.md)及其上游。时间变量 $\omega$ 可正可负，下文将正测度记为 $\mu$，热平均写为 $\operatorname{tr}(\rho\cdot)$ 以免混淆。令 $\{a\}$ 为 $D$ 的正交归一能量基，能量 $E_a$，$\lambda_a=e^{-tE_a}/Z(t)$。取 $S^2$ 面积测度下正交归一的球谐 $Y_{\ell m}$。定义
$$
 \begin{split}
   o_{ba}(n)&=\langle b,O(n)a\rangle,\qquad
   W_{ba,\ell}=\frac{1}{4\pi}\sum_{m=-\ell}^{\ell}
                    \left|\int\overline{Y_{\ell m}(n)}\,o_{ba}(n)\,dn\right|^2,\\
   \mu_t&=t^{2d}\sum_{a,b,\ell}\lambda_a W_{ba,\ell}\,
               \delta_{(t(E_b-E_a),\ t\sqrt{\ell(\ell+1)})}.
 \end{split}
$$
$\ell$ 先指**转移的空间角谐波**。一般热初态时它不必等于末态自旋。每枚 $W$ 都非负，且 $W_{ba,\ell}=W_{ab,\ell}$。该定义也可用具有实值的球谐基。则有唯一正测度 $\mu_O$ 在 $\mathbb R\times[0,\infty)$，使
$$
 \boxed{\quad
        G_O(a,x)=
           \int e^{-a\omega} J_0(k|x|)
                                    \,d\mu_O(\omega,k),
                         \qquad 0<a<1,\quad x\in\mathbb R^2 .
                 \quad}
 \tag{1}
$$
上式 $a$ 用作热时间分数，$J_0$ 是零阶 Bessel 函数。$\mu_t$ 依模糊拓扑趋于 $\mu_O$，且乘任意 $e^{-a\omega},\ 0<a<1$ 后是有限测度的弱收敛。另有
$$
 \begin{aligned}
           d\mu_O(-\omega,k)&=e^{-\omega}d\mu_O(\omega,k),\\
            \mu_O|_{k=0}&= b_O^2\,\delta_{(0,0)} .
 \end{aligned}
 \tag{2}
$$
在 $k>0$，第 (1) 式中每个 $e^{-a\omega}$ 加权后的 $k$ 边际相对于 $k\,dk$ 有实解析密度。这里没有断言 $\omega$ 条件谱绝对连续。

## 从单位球的矩阵元到 Bessel 变换

任取一对夹角为 $\theta$ 的单位方向 $n_0,n_1$，以旋转群概率 Haar 测度同时移动，按球谐加法公式有
$$
          \int_{SO(3)}\overline{o_{ba}(g n_0)}\,o_{ba}(g n_1)\,dg
                   =\sum_\ell W_{ba,\ell}P_\ell(\cos\theta).
 \tag{3}
$$
例如每个 $\ell$ 块的旋转平均是球谐系数的平方范数除以 $2\ell+1$ 乘单位矩阵，代回求和即得。$P_\ell$ 是 Legendre 多项式。将 $\theta=t |x|$，对能量基按权求和，右端乘 $e^{-a\omega}$ 后即给[热二点 (2)](light.md)左端，其中 $J_0$ 暂换为 $P_\ell(\cos(t|x|))$。在 $\theta=0$ 先有正和有限，由两个正时间因子。其它角度用 Cauchy 或 $|P_\ell|\le1$。

在 $0<a<1$ 的各紧子段，$\mu_t$ 的 $e^{-a\omega}$ 加权质量、$\omega$ 的邻近双侧指数矩均一致有界，分别用 (2) 的热二点式在 $x=0$ 及邻近 $a$ 处。另有 $\int k^2 e^{-a\omega}\,d\mu_t\le C_a$，因 $t^2\ell(\ell+1)$ 对应在单位球面上两次空间微分乘 $t^2$，再用[轻场 (3) 型点界](state.md)在两点相隔 $a t$ 时作估计。亦可用两个梯度的平方和，先在有限能带由 Parseval，后按正和取极限。因此存在共同子列极限。若 $t\sqrt{\ell(\ell+1)}\to k$，有
$$
     P_\ell(\cos(t r))\longrightarrow J_0(k r).
$$
从
$P_\ell(\cos z)=\pi^{-1}\int_0^\pi
                    (\cos z+i\sin z\cos v)^\ell\,dv$
即可得出，在有界 $k,r$ 上一致。故每份极限满足 (1)。

给定 (1)，先在每个 $a$ 上把 $k$ 的边际均匀铺到平面半径 $k$ 的圆上。它的二维 Fourier 变换恰为 $G_O(a,x)$，由唯一性确定所需边际。再配 $k$ 的有界测试，在 $a=1/2$ 附近取一段，双侧 Laplace 唯一性给出完整测度。因而整列收敛。交换 $a,b$ 两能量基指标给出 (2) 第一式，先对紧支测试，后用测度等式。

## 空间零动量的贡献

由[平膜二点 (2)](light.md)及其指数尾，固定 $a\in(0,1)$ 时 $G_O(a,x)-b_O^2$ 横向指数衰减，在原点也光滑。因此其 Fourier 变换实解析，以 Fourier 反演得到 $e^{-a\omega}$ 加权的空间动量边际除去原点的解析密度。常数项恰是原点质量 $b_O^2$，对每个 $a$ 都相同，双侧 Laplace 唯一性即得 (2) 第二式。由[短距奇性 (3)](light.md)，这一二点不可能恒定，故 $k>0$ 的部分非零。事实上谱必须包含 $\omega>0$ 的贡献，否则 (2) 的对称性使其只在零频且 $G_O(a,0)$ 不随 $a$ 变化。上述论证也给出正、负频率都有贡献。
