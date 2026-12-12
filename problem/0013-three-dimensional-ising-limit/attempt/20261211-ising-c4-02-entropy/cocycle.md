# 从条件互信息到全模群等式

ising-c4-02，Lacia。本页给出有限矩阵估计和一个极限准则。后者只要求在差额消失的同时，四个方向各自的模图逼近确实成立。它没有假设分割缝两边的量子互信息本身有界。

## 有限矩阵

取三个有限矩阵因子 $X,B,Y$ 的张量积上忠实态 $\rho$，用下标表示边际，幂运算后平凡延拓到全空间。$\Omega$ 为该态的任一向量实现。写
$$
 U(t)=\rho_{XB}^{it}\rho^{-it},\qquad
 V(t)=\rho_B^{it}\rho_{BY}^{-it}.
$$
则
$$
 \boxed{\displaystyle
 \int_{\mathbb R} \frac{\pi\,\|(U(t)-V(t))\Omega\|^2}{2\sinh^2(\pi t)}\,dt
       \le I(X:Y\mid B)
       = S(XB)+S(BY)-S(B)-S(XBY) .}                               \tag{1}
$$
这里用自然对数。下证只用相对模算子的压缩和 Fourier 等距式，不需最小特征值下界。

令 $\sigma=\rho_{XB}\otimes\rho_Y$，在矩阵 Hilbert–Schmidt 空间上取
$A Z=\sigma Z\rho^{-1}$。在较小的 $BY$ 空间上取
$A_0 Z=\sigma_{BY} Z\rho_{BY}^{-1}$。由
$$
 T(b\rho_{BY}^{1/2})=b\rho^{1/2}\quad(b\in BY)
$$
得到等距嵌入。对 $b\rho_{BY}^{1/2}$ 测试二次型可得 $A_0=T^*AT$。令 $\xi=\rho^{1/2}=T\xi_0$，$R_\lambda=(\lambda+A)^{-1}$，$R_{\lambda,0}=(\lambda+A_0)^{-1}$，$d_\lambda=R_\lambda\xi-TR_{\lambda,0}\xi_0$。则

$$
 \langle\xi,R_\lambda\xi\rangle-\langle\xi_0,R_{\lambda,0}\xi_0\rangle
      =\langle d_\lambda,(\lambda+A)d_\lambda\rangle .
$$

左边对 $\lambda>0$ 积分为 $D(\rho\|\sigma)-D(\rho_{BY}\|\sigma_{BY})=I(X:Y\mid B)$。右边积分支配
$\int_0^\infty\lambda\|d_\lambda\|^2d\lambda$。
现在对 $u\mapsto e^u d_{e^u}$ 用 Fourier 等距式。其不带常数、相位为 $e^{itu}$ 的变换为
$$
  \int_0^\infty \lambda^{it}d_\lambda\,d\lambda
    =\frac{\pi}{\sin(\pi(1+it))}
        \left(A^{it}\xi-TA_0^{it}\xi_0\right).
$$
可先在 $-1<\Re z<0$ 用 $\lambda^z$ 的 Beta 积分，再由差在无穷远为 $O(\lambda^{-2})$ 延拓到 $z=it$，零频按极限。括号为 $\rho_Y^{it}(U(t)-V(t))\rho^{1/2}$，所得正是 (1)。

## 把四个角同时取极限

固定 Hilbert 空间和单位向量 $\Omega$。每个 $n$ 给出四个嵌套的矩阵因子
$$
 M_{00,n}=B_n,\quad M_{10,n}=X_n B_n,\quad
 M_{01,n}=B_n Y_n,\quad M_{11,n}=X_n B_n Y_n
$$
如上按张量积表示，向量态在最大因子上忠实。假设有四个以 $\Omega$ 为循环分离向量的代数 $M_{ij}$，最小者循环，最大者分离，且满足如下逼近。

* $M_{ij,n}\subset M_{ij}$，$M_{00}\subset M_{ij}\subset M_{11}$。
* $B_n$ 的有界元能以强星拓扑逐项逼近每个 $B\in M_{00}$，意为可取一致有界的 $b_n\in B_n$ 使 $b_n\to B$ 强星。其它三个角也有此性质。不限于单调递增的逼近。
* $I(X_n:Y_n\mid B_n)\to0$，允许四个熵分别趋于无穷。

则全模算子（不除去补代数部分）满足

$$
         \boxed{\displaystyle
         \Delta_{11}^{-it}\Delta_{01}^{it}=
                     \Delta_{10}^{-it}\Delta_{00}^{it}\quad(t\in\mathbb R).}
                                                                     \tag{2}
$$

证明如下。对每个角，先在 $M_{ij,n}\Omega$ 的闭包上作模理论。Tomita 图投影强收敛到目标图投影，因为各图包含在目标图内，且目标图的稠密部分逐向量可逼近。于是 $(1+\Delta_{ij,n})^{-1}$ 在该闭包外补零后强收敛到相应的极限，参见 [模图](domain.md#嵌套与收敛)。极限在零、一端点没有原子，故对每个固定 $t$ 模酉在闭包外补零后也强收敛，由连续截断即可。特别若 $a_n\in B_n$ 一致有界且强星趋于 $a$，有
$$
   \sigma^t_{ij,n}(a_n)\Omega
         \longrightarrow\Delta_{ij}^{it}a\Omega ,
 \qquad \sigma^t_{ij,n}(a_n)=\rho_{ij,n}^{it}a_n\rho_{ij,n}^{-it}.
$$

根据 (1) 可取子列使几乎处处的 $t$ 有 $(U_n(t)-V_n(t))\Omega\to0$。固定这些 $t$。因 $U_n,V_n\in M_{11}$ 且 $M_{11}'\Omega$ 稠密，两酉之差强趋零，作用在任一强收敛向量列上亦如此。故对 $a_n,b_n\in B_n$ 如上，省略 $n,t$，有
$$
\begin{aligned}
 \langle \sigma_{11}(b)\Omega,\sigma_{01}(a)\Omega\rangle
  &=\langle U\sigma_{11}(b)\Omega,V\sigma_{01}(a)\Omega\rangle+o(1)\\
  &=\langle \sigma_{10}(b)U\Omega,\sigma_{00}(a)V\Omega\rangle+o(1)\\
  &=\langle \sigma_{10}(b)U\Omega,\sigma_{00}(a)U\Omega\rangle+o(1)\\
  &=\langle \sigma_{10}(b)\Omega,\sigma_{00}(a)\Omega\rangle+o(1).
\end{aligned}
$$
最后一步因为 $U\Omega$ 在 $M_{10,n}$ 上仍为原边际，先用 $\rho_{11}^{-it}$ 的不变性，再用 $\rho_{10}^{it}$ 的不变性。没有把酉之差的强收敛换成伴随之差的强收敛。以 $a,b$ 的极限向量稠密性和强连续性即得 (2)。

因此对公共算子域上的向量，微分一次有
$$
                    K_{11}+K_{00}=K_{10}+K_{01}.                  \tag{3}
$$
证明不在极限中分别赋值给四个区域的绝对熵，也不先假设存在局部模哈密顿量密度。

## 有限项以外的版本

上面的包含可放宽。只要四个角的模群向量和最小角强星测试如上收敛，且有一个与全部充分晚的 $M_{11,n}$ 对易的共同代数，其真空向量循环，同一证明成立。可用一枚固定的外部类空菱形作此共同代数。若只掌握局部读数的矩收敛，须另证模图收敛。带间隙的互信息有界本身也推不出 (1) 右边趋零。
