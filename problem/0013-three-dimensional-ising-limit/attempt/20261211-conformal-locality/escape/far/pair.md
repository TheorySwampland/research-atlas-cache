# 快速分支的完整两预解磁压力

继续采用[参考修正 (1)–(5)](correction.md)和[七维压力 (1)–(4)](pressure.md)的候选前提，另用[全部调和矩 (1)–(3)](../length/descendant.md)及其[高自旋排除](../current.md)等上游。$X$ 的短距归一趋于有尺度律的 $Q$，$w(u)=O(u^a)$，$a>1$。以 $\Delta,\delta=\Delta-1/2$ 及 $A$ 表短距磁维数和振幅，$K_X(r)\sim A^2 r^{-2\Delta}$。令
$$
     \tau=\tfrac72-\delta,\qquad
     C=4B h_Q(1),\qquad B=\frac\pi6\int_0^\infty t^4 b_X(t)\,dt ,
      \qquad \beta(w)=\frac{[w(1-w)]^{3/2}}{\mathrm B(5/2,5/2)} .
$$
$h_Q$ 为[七维远尾密度](analytic.md)，$C>0$ 于非固定支。取 $R_z(m)=(m^2+z)^{-1}$，
$\mathfrak d_X(f,g)=\int\bar f'g'd\rho_X-\langle\Lambda J f,\Lambda J g\rangle$。则在 $z,y>0$ 的开象限，
$$
 \boxed{\qquad
     \frac{P^{2\tau}}{A^2}\mathfrak d_X(R_{P^2 z},R_{P^2 y})
        \longrightarrow
       C\int_0^1 \frac{\beta(w)\,dw}{(w z+(1-w)y)^\tau}
                          \qquad\text{局部 }C^\infty .
       \qquad}                                                       \tag{1}
$$
这也给出任意两枚固定正整数次预解幂，只需对 $z,y$ 分别求导并除回常数和 $P$ 的相应幂。未假定真实磁谱有密度，未使用整条切线的伸缩协变。这里的极限正型由全部对角导数确定，只用线段分布的多项式矩收敛。

## 对角导数的弱极限

取 $n\ge0$ 整数，$\lambda(w)=w(1-w)$，
$$
     M_n(r)=\int_0^1\lambda(w)^n P_X(r,w)\,dw,\qquad
     \beta_n=\int_0^1\lambda(w)^n\beta(w)\,dw .
$$
由[全部调和矩 (3)](../length/descendant.md#结论)，
$$
       \lim_{r\downarrow0}\frac{M_n(r)}{A^2 r^{-2\delta}}
                    =\frac{\Delta\mathcal B_X}{8 C_{T,Q}}\,\beta_n
                    =B H_Q(1)\,\beta_n .                           \tag{2}
$$
末个常数用 $H_Q(1)=-c(Q)=3\Delta/(4\pi C_{T,Q})$。确实在固定点，[原短距首项](../length/shear.md#结论)与[全切线系数](../../../20261212-ising-trace-ward/shear.md#应力系数)的系数相等，可用单位间距的应力配对校准。$\mathcal B_X=6B/\pi$。

设 $f_t(m)=e^{-tm^2}$。由[单条线段变换](../../light/single.md#结论)作 $t=1/(4l)$ 的代换，
$$
 \begin{aligned}
   P_X(r,w)&=\frac{\sqrt\pi}4\int_0^\infty t^{-5/2}e^{-r^2/(4t)}
                \mathfrak d_X(f_{wt},f_{(1-w)t})\,dt,\\
 \frac1{32\pi^4}\mathcal F_7 M_n(\sqrt z)
      &=\int_{u,v>0} e^{-z(u+v)}
              \left(\frac{uv}{(u+v)^2}\right)^n
                        \mathfrak d_X(f_u,f_v)\,du\,dv .
 \end{aligned}
$$
第二式是径向 Fourier 密度在频率模 $\sqrt z$ 处的值。换序由[压力稿 (1)](pressure.md#核验变换)同一可积支配。因而
$$
   \partial_z^{2n}\!\left[\frac{\mathcal F_7 M_n(\sqrt z)}{32\pi^4}\right]
       =\left.\partial_z^n\partial_y^n
                   \mathfrak d_X(R_z,R_y)\right|_{y=z}.             \tag{3}
$$
用 (2) 在实空间伸缩并作七维变换，
$$
         \frac{P^{2\tau}}{32\pi^4 A^2}
            \mathcal F_7 M_n(P\sqrt z)
                  \longrightarrow C\beta_n z^{-\tau}
                           \quad\text{于 }\mathcal D'(0,\infty).
$$
确实 $P^{-2\delta}M_n(r/P)$ 在 $r\le P$ 由 $C_n r^{-2\delta}$ 支配，在更远处用上述热积分共同幂界。极限为 $A^2 B\beta_n H_Q(r)$，其 Fourier 变换用 $h_Q(p)=h_Q(1)p^{-2\tau}$。径向环带上换成 $z$ 可吸收非零 Jacobian。这里不须 (2) 的收敛速度。

## 正型控制全部导数

写
$$
       V_P(z)=P^\tau W_{P^2 z}/A,\qquad
                      G_P(z,y)=\langle V_P(z),V_P(y)\rangle ,
$$
其中 $W$ 为[参考修正稿](correction.md)的预解窗。对每个固定 $P$，图积分在正实参数局部可逐次微分，由[两槽正型 (3)](../length/average.md#正型的平均)的热上盖。$G_P$ 是实对称核。由该修正稿 (1)，(1) 左端与 $G_P$ 之差连同任意固定阶导数为 $O(P^{1-\nu})$，其中 $\nu>1$。结合 (3) 的缩放版本得
$$
 \boxed{\quad
       \|V_P^{(n)}(z)\|^2
                  \longrightarrow C\beta_n(\tau)_{2n} z^{-\tau-2n}
                               \quad\text{于 }\mathcal D'(0,\infty).
       \quad}                                                       \tag{4}
$$
利用非负性，在正紧段取稍大的非负测试给每一阶的局部二次积分一致界。再用下一阶及一维 Sobolev 不等式，得 $V_P^{(n)}$ 的局部一致范数界。因此 $G_P$ 有局部光滑紧性。任何极限 $G$ 都是实对称正半定核，且
$$
     \left.\partial_z^n\partial_y^n G(z,y)\right|_{y=z}
                          = C\beta_n(\tau)_{2n}z^{-\tau-2n}.
$$
在 (4) 使用的正性来自参考长度截断。若只知未修正的对角压力正负有界，不能用上述积分紧性。

## 由全部对角恢复交叉项

对任意 $j,k\ge0$，在极限前对 $V_P$ 的导数使用 Cauchy，再取收敛子列，得
$$
     |\partial_z^j\partial_y^k G(z,y)|
       \le C\sqrt{\beta_j(\tau)_{2j}\,\beta_k(\tau)_{2k}}\,
                       z^{-\tau/2-j} y^{-\tau/2-k} .
$$
由 $\beta_j\le4^{-j}$ 及 Gamma 上盖，这是各紧段上的阶乘上盖，故 $G$ 实解析。记 $G_{jk}(z)=\partial_z^j\partial_y^kG(z,y)|_{y=z}$。对角 $G_{nn}$ 已知，$G_{jk}=G_{kj}$，$G_{jk}'=G_{j+1,k}+G_{j,k+1}$。先有 $G_{n,n+1}=G_{nn}'/2$，再按 $|j-k|$ 递增用等式得到全部 $G_{jk}$。式 (1) 右侧为实解析的对称核，逐次微分的对角值恰满足 (4)，故是唯一可能的 $G$。这证明整列收敛。

可将该极限核写成双 Laplace 积分，
$$
       \frac{C}{\mathrm B(5/2,5/2)\Gamma(\tau)}
         \int_{u,v>0}
            e^{-zu-yv}\frac{(uv)^{3/2}}{(u+v)^{3/2+\delta}}\,du\,dv .
$$
这是对已得核的恒等改写。未从正实预解参数的局部收敛直接交换 Laplace 反演，也未据此得到原线段双原函数的逐点极限。
