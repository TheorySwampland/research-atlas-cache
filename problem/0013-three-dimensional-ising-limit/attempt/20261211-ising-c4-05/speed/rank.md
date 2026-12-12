# 两列在小长度的行列式

ising-05 · Lacia。采用[单一磁窗 (1)–(5)](inverse.md)、t16w [质量累计及长度支撑 (1)–(2)](../../20261211-conformal-locality/light/scalar.md)与相同的候选前件。固定 $q>0$，写 $\delta_+=\beta-1/2<1/4$。此处只检验 03 [额外磁可见点源](../../20261211-ising-c4-03-even-channel/rellich.md#两种损失)。即使排除这一项，正谱上的逆矩仍需控制。

## 正的二阶行列式

记 $u_i=J f^i$，$i=2,3$，$h=u_3-(F_3/F_2)u_2$。令
$$
    B(t)_{ij}=\langle u_i,e^{-t\Lambda^2}u_j\rangle,\qquad
    D(t)=\det B(t),\qquad Z(t)=\langle h,e^{-t\Lambda^2} h\rangle .
$$
每一矩阵元均可用[真面时钟 (3)](inverse.md#真面操作)极化求得。对 $t\ge1$ 有
$$
     \boxed{\quad 0\le D(t)\le F_4 Z(t),\qquad
       Z(t)\le C_q\big(t^{\delta_+}D(t)+t^{-2}\big) .\quad}          \tag{1}
$$
因而
$$
    \mathbf1_{\ker A_q}v_q\ne0
        \quad\Longrightarrow\quad
      \int_1^\infty t^{\delta_+}D(t)\,dt=\infty .                   \tag{2}
$$
反向，若 $\int_1^\infty D(t)\,dt=\infty$，则 $I=\infty$，但仍可能 $v_q\perp\ker A_q$。

证明用同一枚实偶 Schwartz 窗 $\phi$，$\phi(0)=1$，其 Fourier 支撑在 $[-1,1]$。令 $a_t=J[\phi(m/\sqrt t)]$。由磁质量累计和支撑，
$$
       a_t=\mathbf1_{\Lambda\le1/\sqrt t}a_t,\qquad
       \|a_t\|^2\le C t^{\delta_+}.
$$
因 $|1-\phi(y)|\le C y^2$ 且 $\int m^2 f^2d\rho<\infty$，
$$
              \langle a_t,u_2\rangle=F_2+O_q(t^{-1}),
                  \qquad \langle a_t,h\rangle=O_q(t^{-1}).
$$
注意第二式用了中心化。写 $T=e^{-t\Lambda^2/2}$， $z=T^{-1}a_t$，则 $\|z\|\le e^{1/2}\|a_t\|$。$D(t)$ 是 $T u_2,T h$ 的 Gram 行列式。以 $z$ 内乘这两向量的外积，得
$$
      |\langle a_t,u_2\rangle|\,\|Th\|
         \le \|z\|\sqrt{D(t)}+
                         |\langle a_t,h\rangle|\,\|Tu_2\| .
$$
对充分大 $t$ 平方即给 (1) 的上盖，其余有界区间可增大常数。下盖直接由行列式。按 $I=\int_0^\infty Z(t)dt$ 和[逆长度稿](inverse.md)得到 (2)。这里既未除以可能很小的 $B(t)_{22}$，也未把某一阶弱收敛当作上盖。

## 两份相同条件下的检验

同一论证把 $T$ 换为 $\mathbf1_{\Lambda\le r}$，令 $t=r^{-2}$。记 $D_r$ 为 $(\langle u_i,\mathbf1_{\Lambda\le r}u_j\rangle)_{i,j=2,3}$ 的行列式。则
$$
   \mathbf1_{\ker A_q}v_q\ne0
       \quad\Longrightarrow\quad
           \sum_{j\ge0} 2^{(2+2\delta_+)j}D_{2^{-j}}=\infty.       \tag{3}
$$
行列式也可在两份空间直接读取。写 $\Delta=u_2\otimes u_3-u_3\otimes u_2$，则
$$
        2D(t)=\|(e^{-t\Lambda^2/2}\otimes e^{-t\Lambda^2/2})\Delta\|^2.
$$
因而 (2) 等价于这枚双份波对 $\Lambda^2\otimes1+1\otimes\Lambda^2$ 的 $-(1+\delta_+)$ 阶谱矩无穷，作为 (2) 的右侧条件理解。还可在 (3) 的右侧将两份长度投影各自改成同一内部剖面概率 $\mu([-2r,2r])$ 的任意固定阶 $n$ 次幂，行列式取这两列在该权下的 Gram 行列式。确实 $E_r\le(4/3)^n\mu([-2r,2r])^n$，两份张量比较损失 $(4/3)^{2n}$，无需不同位置样本的无条件独立性。

## 可降的权

$t^{\delta_+}$ 的确切来源是 $\|a_t\|^2$。用二点 Laplace 公式及滑动幂，可在 (1)、(2) 将它换为
$$
                        t^{-1/2} K_X(t^{-1/2}).
$$
事实上 $\rho([0,R])\le C R^{-1}K_X(1/R)$，对 $R=2^j\sqrt t$ 的诸档用 $\phi$ 的快降和二点滑动幂求和即可。相同替换用于 (3)。未证这些行列式满足所需衰减。
