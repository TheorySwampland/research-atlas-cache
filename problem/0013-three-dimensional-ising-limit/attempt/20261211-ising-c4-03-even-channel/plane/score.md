# 双法向位移的面上密度与平面伸缩

背景为任一实际磁切线，$P$ 为水平真面，$\xi$ 为其磁迹。用 [分离双通量](pair.md)、[真空项的局部性](vacuum.md)、t13t [分离平移公式](../../20261211-conformal-locality/local/translation.md)、[共面逐边式 (1)–(4)](../../20261211-conformal-locality/choice/magnetic/planar.md) 与该稿引用的输入。逐对法向导数控制面上伸缩已经在逐边稿中。下面新增的是**给定同一张面时两枚法向通量的条件协方差，就是该导数的二次可积密度**。以下为条件证明。

## 混合导数

对实光滑紧支面权 $f,g$，$\operatorname{dist}(\operatorname{supp} f,\operatorname{supp} g)>0$，记
$$
        C(f,g)=C_{33}(f,g)
$$
为 [分离双通量 (1)](pair.md) 的二次极限。任取实光滑紧支面窗 $\phi_1,\ldots,\phi_n$，写 $P_{\boldsymbol\phi}=\prod_i\xi(\phi_i)$。令 $S_n$ 是磁场分离点矩，$D_{ij}S_n$ 为于共面构形处对第 $i,j$ 点各取一次同一法向的导数。则
$$
 \boxed{\quad
  2E[C(f,g)P_{\boldsymbol\phi}]
      =\int_{P^n}\sum_{i\ne j} f(x_i)g(x_j)
                    D_{ij}S_n(\mathbf x)\prod_k\phi_k(x_k)\,d\mathbf x .
        \quad}                                                     \tag{1}
$$
允许窗支撑相交，右侧取忽略对角的可积核。$E C(f,g)=0$。对 $n=2$ 有 $D_{12}S_2(x,y)=-K'(|x-y|)/|x-y|$，$K$ 是二点径向核。若 $f,g$ 都非负非零，选两枚分别支于其正区内的非负非零窗，(1) 给严格正值，故 $C(f,g)$ 非零。

对任意有限组互隔正距的面片，若 $f,g$ 分别在每片邻域为常数，以各常数为该片的两组法向速度。将每片同时移到高度 $t f+s g$，则所观测的联合面律在 $(t,s)=(0,0)$ 的混合导数，关于原面片律的密度为
$$
                 2 E[C(f,g)\mid\text{这些面片}].                    \tag{2}
$$
这里的声明对每枚给定的有界片读数作二阶导数。因 $f,g$ 支撑分离，没有同时受两组速度作用的片。与所有互隔片联合矩配对已足以确定整面二次读数，因为面上磁柱多项式稠密，碰撞带可由 Wick 上盖删去。

## 先移动互隔的片

将任一片的高度移动导数用平移 Ward 公式实现。取 $f$ 的速度为 $f(x)\rho(z/a)e_3$，其中 $z$ 是高度，$\rho$ 为偶光滑截断，在零附近为一，在 $[-1,1]$ 外为零。对另一组用 $g(x)\rho(z/b)e_3$。固定 $a,b>0$ 先做混合导数。两个应变支撑互隔，且各自与所观测的所有片保持正距。可先把第一份应变用落在第二组速度为零处的有限小壳代表，第二次求导时该读数不动，故混合导数就是两份应变与片读数 $B$ 的配对，不出交叉接触项。对任意片读数可先取有限个片乘积柱函数，固定移动范围内各片联合律与边际乘积双向常数可比，按 [分离面片移动式 (3)](../../20261211-ising-c4-05/energy/normal.md) 的同一逼近传递，两个固定的壳代表可同时取有界。对磁多项式也可直接由相同密度界及 Wick 高矩逼近。

每组应变有水平导数和高度导数两类。将它们与应力收缩后，前者是 $\partial_i f\,\rho(z/a)\,T_{i3}$，后者是 $f\,a^{-1}\rho'(z/a)T_{33}$，另一端同理。由 $\rho$ 的奇偶性及应力的镜像变换，合并正负高度后，**每一项**都使用正高度读数 $J$ 的差 $J-\theta J$。例如水平端是 $T_{i3}(x,z)+T_{i3}(x,-z)$，法向端是 $T_{33}(x,z)-T_{33}(x,-z)$。因此两端同时给出整面，任意面读数 $B$ 下恰有
$$
        E[B(J-\theta J)(K-\theta K)]
                          =2E[B\,\Gamma_\xi(J,K)] .
$$
先对任意正高度以小壳代表计算，保持两端正距；随后作高度积分。由 [双通量 (1)](pair.md)，包含 $3$ 指标的各项对固定水平光滑权在二次空间中有一致上界。因此含水平导数的一项费用至多 $C_{f,g}\|B\|_2(a+b+ab)$。两端都为法向时，$\int_0^\infty a^{-1}\rho'(z/a)dz=-1$，另端同理，故联合极限为 $2E[B C(f,g)]$。这证明 (2)。与面片相隔的应变起先按普通分离配对积分，去掉高度零集不改变其值。

## 撤去片的限制

先设全部磁窗支撑两两相隔。若 $f,g$ 在所用观测片邻域为常数，且窗均限于这些片的并，则 (2) 应用于磁窗乘积，直接微分分离核即得 (1)。

一般 $f$ 用宽度 $l$ 的平面格近似，每格沿边去掉 $l^{1+\delta}$ 的窄条，在余下片的邻域取中心值。将完整格上中心值的阶梯函数以半径 $l^{1+\delta}/2$ 光滑卷积，得 $f_l$，则
$$
       \|f_l-f\|_\infty\le C l,\qquad
       \|\nabla(f_l-f)\|_\infty\le C l^{-\delta}.
$$
$g_l$ 同理，所有小 $l$ 时两组支撑仍保持固定正距。取 $0<\delta<\kappa$。由 [双通量 (5)–(6)](pair.md) 对每端分别从高度 $t_0,s_0$ 积至零，得到
$$
 \begin{split}
   \|C(u,v)\|_2 &\le C
       \big(t_0^{\kappa-1}\|u\|_\infty+t_0^\kappa\|\nabla u\|_\infty\big)
       \big(s_0^{\kappa-1}\|v\|_\infty+s_0^\kappa\|\nabla v\|_\infty\big).
 \end{split}                                                        \tag{3}
$$
这里 $u,v$ 限于上述固定互隔区域，$t_0,s_0$ 可在充分小的固定常数以下任取。常数与权无关，因为该稿的水平分块对任意确定有界系数一致。将 $C(f_l,g_l)$ 双线性展开，差权的端点取 $t_0=l$ 或 $s_0=l$，原权的端点取固定小高度，得二次收敛 $C(f_l,g_l)\to C(f,g)$。各窗去掉片间窄条只损失趋零的平面面积，按面二点局部可积及 Wick 高矩，乘积仍在二次空间收敛。于是 (1) 对互隔窗成立。

最后将一般窗用越来越细的有限小格分割，舍去其中任两枚点相隔不到固定倍格宽的项。保留项只使用互隔窗，可先在格内作光滑逼近。左侧被舍去的乘积和在二次空间趋零，因为展开其平方后每个 Wick 配对核的乘积可积，碰撞集合为零测。右侧由 [逐边 (4)](../../20261211-conformal-locality/choice/magnetic/planar.md) 中
$$
              0\le D_{ij}S_n\le K_0(x_i,x_j)
                         S_{n-2}(\widehat{\mathbf x}_{ij}),\qquad
               K_0(x,y)=-K'(|x-y|)/|x-y|
$$
及 $f,g$ 分离得相同结论。奇数阶为零。此证明同时给 (1) 在有界紧支可测面窗上的版本。

## 对角外的核

由 (3)，在任何两端分离的矩形上，可以把 $C(f,g)$ 线性延拓至支在该矩形积的光滑权 $w(x,y)$，记为 $\mathscr C(w)$，约定 $\mathscr C(f\otimes g)=C(f,g)$。例如取稍大的固定周期方框作四维 Fourier 展开，每项在两端乘固定光滑截断，使两端仍分离；(3) 使此级数在二次空间绝对收敛。一般支撑避开 $x=y$ 的紧支光滑权用有限分割。与磁多项式的配对按 (1) 将 $f(x_i)g(x_j)$ 换成 $w(x_i,x_j)$，由稠密性知定义独立于选择。对 $n=0,1$ 结果为零，并有 $\mathscr C(w)=\mathscr C(w^\intercal)$。

例如对任一非负有界紧支面源 $\phi$，
$$
  \frac{2 E[\mathscr C(w)e^{\xi(\phi)}]}{E e^{\xi(\phi)}}
         =\iint w(x,y)\phi(x)\phi(y)K_{1,\phi}(x,y)\,d^2x\,d^2y ,   \tag{4}
$$
$K_{1,\phi}$ 取 [压强稿 (1)](../../20261211-conformal-locality/choice/magnetic/pressure.md) 的记号。将 (1) 对指数作绝对收敛求和，左右分别用 Wick 指数矩及上述逐边上盖即可。特别 $w\ge0$ 时有非负配对。这不表示 $\mathscr C(w)$ 非负，它的均值为零。

## 伸缩时的弱极限

令 $\chi$ 为紧支光滑面权，所用测试窗全支在 $\chi=1$ 的开区。$\rho$ 是光滑径向函数，在单位圆内为零、二倍圆外为一，介于零和一。置
$$
 \mathscr D_\varepsilon=\mathscr C\left(
       \chi(x)\chi(y)|x-y|^2\,\rho((x-y)/\varepsilon)\right).
$$
记 $\xi_\lambda(\phi)=\xi(\lambda^{-2}\phi(\cdot/\lambda))$。则
$$
 \boxed{\quad
  -\left.\frac{d}{d\log\lambda}\right|_{\lambda=1}
                E\prod_i\xi_\lambda(\phi_i)
    =\lim_{\varepsilon\downarrow0} E[\mathscr D_\varepsilon P_{\boldsymbol\phi}].
       \quad}                                                      \tag{5}
$$
确实 [共面逐边式 (2)](../../20261211-conformal-locality/choice/magnetic/planar.md) 给负导数为 $\sum_{i<j}|x_i-x_j|^2 D_{ij}S_n$。这恰好吸收 (1) 中的二。被去掉的近对角项绝对值至多 $C_{\boldsymbol\phi}\varepsilon^{2-2\beta}$，其中 $\beta<3/4$ 是二点滑动幂上端。用 $|x-y|^2K_0(x,y)\le C K(|x-y|)$ 以及逐边上盖即可，前者来自凸性和固定倍率比较。故微分可在积分内完成。任一光滑速度 $v$ 在测试窗邻域的运动也同样成立，把 $|x-y|^2$ 换成 $(v(x)-v(y))\cdot(x-y)$。

式 (5) 的极限是在固定磁多项式上的配对。它不主张 $\mathscr D_\varepsilon$ 在二次空间中有弱极限。若给磁场另乘 $\lambda^\Delta$，还须在右侧减去 $n\Delta E P_{\boldsymbol\phi}$。即使找到了某一枚切线的 $\Delta$ 并使每个归一导数为零，选择所有切线的律仍须另证。
