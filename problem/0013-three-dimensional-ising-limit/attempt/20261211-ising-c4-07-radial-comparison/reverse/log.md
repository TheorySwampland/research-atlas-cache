# 三个迹的类时反交换与一个对数项

Lacia，ising-c4-07。取伸缩不变概率，按[零轴损失 (1)、(2)、(11)](../orbit/deficit.md)的单位令 $A>0$ 为迹谱常数，$K_*\in[0,\infty]$。用[两内点 (1)](pair.md)的三枚迹假设，亦即只对 $A(x)=\theta(x),B(y)=\theta(y)$ 要求该式。以下 $\Theta$ 是欧氏迹，$\theta$ 是洛伦兹迹。采用[三迹 (3)–(4)](../orbit/triple.md)、[导数分裂 (2)–(6)](../orbit/descendant.md)、[实际硬界](../metric/hard.md)、[双迹物理端点](../metric/trace.md)及其上游候选。**不假设整锥等号或正损失有限。**

## 结论

写 $u=|x-y|^2,v=|x-z|^2,w=|y-z|^2$。在三个欧氏互异点有
$$
 \boxed{\quad
    F=\int\langle\Theta(x)\Theta(y)\Theta(z)\rangle_X\,d\pi(X)
       =-\frac{C}{9}\Delta_x\Delta_y\Delta_z(uvw)^{-1/2}
                          +b_0(uvw)^{-3/2} ,
   \qquad b_0=-\frac{192 A}{\pi_{\rm c}^3}K_* .\quad}               \tag{1}
$$
特别 $K_*$ 必有限。再用[整锥等号排除](../global/equal.md)则 $K_*>0$，故 $b_0<0$。如果再把 (1) 的前提加到外波为单迹、内对为一迹一应力，则有矛盾。最后一项的说明见末节。

## 两份可能的标量形状

[两内点 (1)–(2)](pair.md)给出三迹真空矩中每个外点的两侧端点交换。迹限制在 $P$ 内不改变真空矩，故可以在原网按[三迹稿](../orbit/triple.md#齐次性与标量余量)先做到
$$
    F=(uvw)^{-5/2}
       \left[ C\left(\sum_i u_i^3-\sum_{i\ne j}u_i^2 u_j\right)
                  +b uvw\right],\qquad (u_1,u_2,u_3)=(u,v,w).
$$
这里用到三组 Euler 方程、置换对称和严格偶混合 $o(|x-y|^{-5})$。此段只需三迹端点交换。尚无混合 $T\Theta\Theta$ 的端点交换，不能使用该稿消去对数项的步骤。按[分离点恒等式 (2)](../orbit/descendant.md)取 $b_0=b+2C/3$ 即得 (1) 的形式。下文从实际整锥读数定出 $b_0$。

## 体积分裂

沿用[导数分裂](../orbit/descendant.md)的号。取严格未来类时输出 $p$，$M^2=p^2$，两内腿动量 $k,l$ 满足 $k+l=p$，$X=-k^2,\ Z=-l^2$。$X$ 在本节表示虚度。令
$$
             I_p=\{a:0\prec a\prec p\}.
$$
按[每条边的 Fourier 密度 (4)](../orbit/nested.md)，指数 $3/2$ 的边是 $\mathbf1_{V_+}(a)/(2\pi_{\rm c})$，合成用 $e^{-ia\cdot x}d^3a$。在输出按 $d^3p$ 读取、内两腿相对变量作实际 Fourier 变换时，$b_0$ 项的交换子为
$$
      b_0\int_{I_p}
       \big[\mathbf1_{V_+}(a-k)-\mathbf1_{V_+}(k-a)\big]\,d^3a .
$$
第一序三条边为 $a,p-a,a-k$，反序作 $a\leftrightarrow p-a$。内腿的 Fourier 因子 $(2\pi_{\rm c})^3$ 正好消去三条边的常数。两枚内迹从欧氏到洛伦兹的负号相消，外腿用欧氏迹，和导数分裂同一约定。交换子的一组因果分裂为
$$
    R_b^\pm(p,k)=
          \frac{b_0}{2\pi_{\rm c} i}\int_{I_p}
                   \log\frac{-(a-k)^2}{M^2}\,d^3a ,
                       \qquad \pm\Im k\in V_+ .                    \tag{2}
$$
用主支。从上管逼近时，在 $a-k$ 严格未来处对数的虚部为 $+\pi_{\rm c}$，严格过去处相反。因此上减下给上述交换子。对数的实部只在二次零锥有局部可积奇性，取纯虚时间趋零时可将 $a-k$ 的两个时间线性因子分开，各自的绝对对数局部一致可积。分裂的因果支撑也可由
$$
          \log(w/M^2)=\int_0^\infty
                    [(t+M^2)^{-1}-(t+w)^{-1}]\,dt
$$
直接核验。每个有限上限的被积式是接触及质量平方 $t$ 的波算子因果预解，乘 $a$ 的平移相位不改支撑。上限 $R\to\infty$ 后余项是 $\log[(R+w)/(R+M^2)]$，在有界实动量片趋零。对 Schwartz 尾用时间双因子分开，沿每个因子的单位邻域绝对对数积分有统一界，零集随 $R$ 至少移到 $|a^0-k^0|\ge\sqrt R$。在 $|a-k|_{\rm E}\le\sqrt R/2$ 上余项由 $C(1+|a-k|_{\rm E}^2)/R$ 上盖，外部去掉上述两个单位邻域后只付 $O(\log(2+R+|a-k|_{\rm E}))$。故有温和边界分布收敛。这里 $p$ 可在任意严格类时紧片上测试。

在 $X,Z>0$，$a-k$ 不可能为闭未来向量，否则 $p-k=(p-a)+(a-k)$ 为未来。亦不可能为闭过去向量，否则 $k=a+(k-a)$ 为未来。因此 (2) 的共同值只读正实对数。由[归一与全部多项式](../orbit/descendant.md#归一与全部多项式)，从 $R_b$ 到 $J_\ell^*\mathcal U$ 乘 $8\pi_{\rm c}^2/(4i M)$，故该项贡献
$$
             U_b(p,k)=-\frac{\pi_{\rm c} b_0}{M}
                  \int_{I_p}\log\frac{-(a-k)^2}{M^2}\,d^3a .        \tag{3}
$$
交换 $k,l$ 后令 $a\mapsto p-a$，(3) 不变。在严格类空大动量开集中 (3) 为 $O(\log Q)$，因为 $a$ 一致有界且 $-k^2\asymp Q^2$。于是[导数分裂 (6) 后](../orbit/descendant.md#归一与全部多项式)的同一多项式排除仍给
$$
       J_\ell^*\mathcal U_{\theta,\theta}(X,Z)
            =\frac{2\pi_{\rm c}^2 C}{9}(\sqrt X-\sqrt Z)^2
                       +U_b(p,k)+U_0(M).                            \tag{4}
$$
实际分裂与手工分裂之差仅为相对动量多项式，硬界排除二次及更高次，槽交换排除一次。$U_0$ 先按壳分布读。

## 一条零轴

令 $X\downarrow0,\ Z=r^2>0$，在静止标架上可令 $k\to (h,h,0)$，$2Mh=M^2+r^2$。由 (2) 后的对数一致可积性，(3) 连续到该值。记
$$
     \alpha=a^0-a^1,\quad \beta=a^0+a^1,\quad y=a^2_{\rm coord},
       \qquad x=1-\frac{a\cdot a}{M\alpha}.
$$
其中 $y$ 是第二个空间坐标。由 $\beta=M(1-x)+y^2/\alpha$，菱形 $I_p$ 等价于
$$
            0<\alpha<M,\quad 0<x<1,\quad y^2<\alpha(M-\alpha)x .
$$
体积元成为 $M\,d\alpha\,dx\,dy/2$，其 $x$ 边际为 $\pi_{\rm c} M^3\sqrt{x}\,dx/8$，总量 $\pi_{\rm c}M^3/12$。另外
$$
               -(a-k)^2/M^2=(\alpha/M)(x+r^2/M^2).
$$
单独 $\log(\alpha/M)$ 的积分除以 $M^3$ 是常数。由[物理端点 (1)](../metric/trace.md)与[损失的齐次性 (5)](../orbit/deficit.md)，$U_0(M)$ 只能为 $M^2$ 乘常数。置 $z=r/M$，吸收常数后便得到
$$
   \boxed{\quad
       \frac{W(M,r)}{M^2}
          =u_0+\frac{2\pi_{\rm c}^2 C}{9} z^2
                 -\frac{\pi_{\rm c}^2 b_0}{8}
                              \int_0^1\!\sqrt{x}\log(x+z^2)\,dx .
      \quad}                                                        \tag{5}
$$
$u_0$ 为实数，由 $W$ 在正实轴实值得到。等式先在 $z>0$ 成立，再全纯延至 $\Re z>0$。当 $z=e^{-i\pi_{\rm c}/2+i\epsilon}$ 且 $\epsilon\downarrow0$ 时，对数的虚部有界，在 $0<x<1$ 趋于 $-\pi_{\rm c}$。因此
$$
          16 A K_*=-\lim\frac{\Im W(M,r)}{M^2}
                                  =-\frac{\pi_{\rm c}^3}{12} b_0 ,
$$
证明 (1) 且 $K_*<\infty$。不需要先控制物理两腿同时趋零或零转移的对角分布。

## 混合对的用途

取 $|z-y|=1$，将[三应力稿](../orbit/triple.md#齐次性与标量余量)的球通量记作
$$
       \Phi(s)=s^3\int_{S^2}
                   n_i n_j\langle T_{ij}(y+sn)\Theta(y)\Theta(z)\rangle
                                                                \,dn ,
$$
其中三点取不变平均，$dn$ 是面积元。由分离守恒及 (1)，有
$$
          \Phi(s)=4\pi_{\rm c} b_0\log s+O(1)\quad(s\downarrow0).
                                                                    \tag{6}
$$
确实分离积分的径向导数为 $s^2\int F\,dn$，(1) 的第一项球平均中 $s^{-3}$ 的系数正比于 $8\int[(n\cdot(z-y))^2-1/3]dn=0$，更高负幂项已由多项式消去。第二项在球上为 $b_0 s^{-3}(1+O(s))$。故正损失在此条件分支迫使通量朝正无穷对数增长。

若[两点稿 (1)](pair.md)对 $A(x)=\theta(x)$ 和任意实压缩应力分量 $B(y)$ 都成立，则取迹先得上述条件。再用[两点稿 (2)](pair.md)，原始 $T\Theta\Theta$ 的两个迹端都有惠更斯交换。此处用 $\Theta$ 约化 $P$，在任何顺序下仅一枚 $T$ 可以把 $PTP$ 换回 $T$。于是[三应力稿 (5)–(6)](../orbit/triple.md)给球通量为 Laurent 展开，强制 $b_0=0$。无需求解完整张量，也无须第二个内点对的次序另作前提。由 (1) 这与[整锥等号排除](../global/equal.md)矛盾。

所以 $A>0$ 的伸缩不变概率必有**一枚类时配对**
$$
      \langle\psi,\{\theta(x),S_{ij}(y)\}\Omega\rangle\ne0
                  \quad(y\prec x)
$$
按严格有序紧支测试理解。若 $K_*=\infty$，单取 $S_{ij}$ 的迹已能检出。尚未证明有限正损失时单用三枚迹仍能检出，也未排除此种非零类时反交换。此处没有把不变概率上的三点公式无条件扩张到无穷平均。
