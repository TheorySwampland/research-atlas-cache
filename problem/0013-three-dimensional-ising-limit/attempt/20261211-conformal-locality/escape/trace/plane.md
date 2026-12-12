# 平行面上的逆质量读数与最小方差

先取任一实际切线，采用[应力质量谱 (6)–(7)](../../choice/comparison/mass.md)、[半空间逆质量 (1)–(6)](../../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)、[外部初值](../../../20261211-ising-c4-03-even-channel/wave.md)和[单面传递](../../../20261211-tangent-uniqueness/fk/sharp.md)的候选输入。取单位向量 $e$，用 $x=y+te,\ y\perp e$，$A$ 为以 $e$ 为时间的非负生成元，$M^2=A^2-|P_\parallel|^2$。$\xi_t^e$ 为 $t$ 时整面记录，$\mathcal V_e$ 为这些单面读数的闭线性张成。下文 $\rho=\rho_0$，质量参数改记为 $\lambda$，$p$ 为平面动量，$E=(\lambda^2+|p|^2)^{1/2}$。

## 同一切线上的三维读数

对任意 $f\in C_c^\infty(\mathbb R^3)$ 有一个 $U_e(f)\in\mathcal V_e$，其协方差为
$$
       E_P|U_e(f)|^2
         =\int|\widehat f(q)|^2\left(\int_0^\infty
                       \frac{d\rho(\lambda)}{\lambda^2+|q|^2}\right)
                                       \frac{d^3q}{(2\pi)^3}.        \tag{1}
$$
这里 $P$ 表当前切线律。该公式不依赖 $e$，尚未证明作为随机读数也不依赖 $e$。

确实将半空间稿的 $M^{-2}\Theta$ 在面上的向量乘 $\mathbf1_{\epsilon< M <1/\epsilon}$，得 $\ell^\epsilon$。对平面测试 $g$，其二次范数平方正是对 $|\widehat g(p)|^2$ 积分的
$$
              \mathbf1_{\epsilon<\lambda<1/\epsilon}
                     \frac{d\rho(\lambda)}{2E}\frac{d^2p}{(2\pi)^2}.
$$
再取
$$
           U_e^\epsilon(f)=
                  \int_\mathbb R\ell^\epsilon(f(\cdot+te))(\xi_t^e)\,dt.
$$
同一方向的两面配对多出 $e^{-E|t-s|}$。沿时间作 Fourier 变换，即得 (1) 的质量截断。由 $\rho([0,R])\le CR$，括号内至多 $C'/|q|$，故撤去截断在二次空间收敛。若 $F$ 只读某张平面的一侧，而 $f$ 支在另一侧且有正余量，则 $E_P U_e(f)F$ 正是半空间稿定义的配对对 $f$ 积分。特别当两种不同方向都能作此分离时，两个值相同。

若短距有 $b_X(r)\le C r^{-2d}$，则对任意 $j\ge0$ 且 $j<5-2d$ 有
$$
         \int \lambda^j d\rho(\lambda)<\infty .
$$
这是因为
$$
          b_X(r)=\frac1{4\pi r}\int_0^\infty
                            e^{-\lambda r}\lambda^4 d\rho(\lambda)  \tag{2}
$$
由质量谱稿 (7) 得到。取 $r=1/L$ 可控制 $[L,2L]$ 上的质量为 $O(L^{2d-5})$。因此 $d<5/2$ 时 $\ell^\epsilon(g)$ 及 $A^{1/2}\ell^\epsilon(g)$ 均有二次极限，$d<2$ 时 $A\ell^\epsilon(g)$ 也有二次极限。小动量处的 $1/E$ 用 $1/|p|$ 即可。写 $\ell$ 表极限。

## 与球面同一常数的对偶式

以下用[最小方差 (1)](minimum.md)的低维前提，$d<3/2$，$m=\int b_X$，$c_X$ 用[大球稿](growth.md)的单位。按 (2) 积分，
$$
       m=\int\lambda^2d\rho(\lambda),\qquad
                 \frac{c_X}{4\pi}=\int d\rho(\lambda)=:q_* .
$$
对 $f\in C_c^\infty(\mathbb R^3)$ 定义
$$
           Z_e(f)=\Theta(f)-U_e(\Delta f),
               \qquad \Delta=\partial_1^2+\partial_2^2+\partial_3^2 .
$$
则
$$
  \boxed{\begin{aligned}
       Z_e(f)&\in\mathcal V_e,\qquad
       E_P[Z_e(f)\mid\xi_t^e]=2(A\ell)(f(\cdot+te))(\xi_t^e),\\
       E_P|Z_e(f)|^2&=m\|f\|_2^2+q_*\|\nabla f\|_2^2,\\
       E_P[Z_e(f)\Theta(k)]&=m\int f k,\qquad
       E_P[Z_e(f)U_e(k)]=q_*\int f k .
  \end{aligned}}                                                     \tag{3}
$$
最后一行取实测试。故它也是给出该项每张平面条件均值后唯一的最小方差解，第二行是[球面变分式 (2)](minimum.md)的平行面对应式。球面使用 $f(x)=h(\log|x|)$ 时，$q_*\|\nabla f\|_2^2=c_X\int e^s h'(s)^2 ds$。这正是以 $c_X$ 代替 $\Phi'$ 所得的数值。两份单面条件不同，不能直接认作同一个极小化问题。

为证 (3)，先把 $\ell^\epsilon$ 在谱中乘 $\lambda^2$，如 (1) 得到的三维读数恰在二次空间趋于 $\Theta(f)$。核对时，给出一张固定平面后，$\Theta(f)$ 的投影由[体场 (2)](volume.md)及正距平面传递给出。先舍去紧邻平面的薄带，其二次范数趋零。余下各时间层的投影在谱上正是 $\lambda^2 e^{-E|t-s|}$ 乘 $\ell$ 的对应测试，故与所构造的极限有相同的逐面投影。两者都在 $\mathcal V_e$ 内，对 $\Theta(f)$ 用[单面逼近](minimum.md#单面读数逼近)的平行带版本。由此在 (1) 的同一表示里，$\Theta$、$Z_e$ 分别对应乘子 $\lambda^2,\lambda^2+|q|^2$。代入即得各协方差。再给出时刻 $t$ 的真面，用
$$
         (E^2-\partial_s^2)e^{-E|t-s|}=2E\delta_t(s)
$$
即得 (3) 的投影公式，先作质量截断再撤去。最小性由正交性。

## 局部检验的边界

由 (3)，若 $f$ 支于开平行带 $I$ 内，则 $Z_e(f)$ 只读这个带，且给出带外任一单侧的全部资料后的均值为零。前一句由 $\Theta$ 的局部性和 $U_e$ 的单面构造。后一句对于一侧带外由零端面投影和 Markov 性成立，但**两侧同时给出**不由此推出。准确地，能够断言的是对任一只读左侧的 $F$ 或只读右侧的 $F$ 有 $E_P Z_e(f)F=0$。若 $F$ 是左右乘积，则需另作计算。特别未证明 $Z_e(f)$ 只读 $\operatorname{supp} f$ 附近资料，亦未证明它在球面上有最小方差稿所需的投影。
