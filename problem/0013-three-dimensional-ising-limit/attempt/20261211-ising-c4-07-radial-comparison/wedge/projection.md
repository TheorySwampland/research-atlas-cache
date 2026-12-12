# 相反楔两磁点的刚体项与投影余项

ising-max-07，Lacia。处理[实时间边界 (2)–(5)](../ground/boundary.md)（`f35ab6fe`）的异槽符号。实际模型固定三维最近邻单位耦合、精确临界、零场、无限体积自由态，取任一实际切线 $X$，轴距一二点 $K_X(1)=1$。本文采用[真点 (1)–(7)](../ground/point.md)（`df2d69e0`）、t16x [正损失 (1)–(3)](../../20261211-ising-kac-fold/generator/loss.md)（`a27c80e2`）、t16w [磁质量 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)及[单条线段 (1)](../../20261211-conformal-locality/light/single.md)（均 `bb97a01b`）和各自候选前提。末节另算正质量自由场，无须 Ising 的假设。

## 边界的显式正项

固定 $t>0$，$z$ 在开右半面，$\lambda^2=z^2-1$。记
$$
 v_z=e^{-tz A+t\lambda P_1}\xi(0),\qquad
 F(z)=(Q-t^2 A)(v_{\bar z},v_z),\qquad
 \mu(y)=\Re F(0+iy).
$$
第一槽用 $\bar\lambda$。$A$ 为物理能量，$Q=D^*|Y|^2D$ 为真面二次位置型。令 $\Pi$ 为真面物理梯度 $D$ 的像的闭张成上的正交投影。取
$$
 Q_0[v]=\sum_{i=1}^2\|\Pi Y_iDv\|^2,\qquad
 W[v]=\sum_{i=1}^2\|(1-\Pi)Y_iDv\|^2 .
$$
把 $F$ 拆成 $F_0=(Q_0-t^2 A)(v_{\bar z},v_z)$ 与 $F_W=W(v_{\bar z},v_z)$，同样拆 $\mu=\mu_0+\mu_W$。$W$ 是非负型。$\mu$ 由整面真空势的双交换子给出，$\mu_W$ 没有另行假设为某个局部场的双交换子。

按 $K_X(r)=(2\pi/r)\int e^{-rm}\,d\rho_X(m)$ 记磁质量测度，令 $K_0(b)=\int_0^\infty e^{-b\cosh v}dv$ 为修正 Bessel 函数。则
$$
 \boxed{\quad
 \mu_0(y)=2\pi t^2 y^2\int_0^\infty
                m^2 K_0(2mt\sqrt{1+y^2})\,d\rho_X(m).
 \quad}                                                               \tag{1}
$$
这是一枚光滑偶函数，在 $y\ne0$ 处严格正。写 $g_i(u)=F_i(\sqrt u)/\sqrt u$，$i=0,W$，则
$$
 \boxed{\begin{aligned}
   g_0(0+)=g_W(0+)&=0,\\
   -g_0(+\infty)&=\pi t\int m e^{-2tm}\,d\rho_X(m)
                       =t K_X(2t)a_X(t),\\
     g_W(+\infty)&=8t\sqrt\pi\int_0^\infty l^{1/2} e^{-4t^2l}
                \|\Lambda J[e^{-m^2/(8l)}]\|^2\,dl>0 .
 \end{aligned}}                                                        \tag{2}
$$
其中 $a_X(t)=-tK_X'(2t)/K_X(2t)-1/2$，$J$ 是单磁嵌入，$\Lambda$ 为内部长度。最后的严格性另用 t16w [一枚指数尾磁波](../../20261211-conformal-locality/midpoint/mass.md#单个快速衰减磁向量)（`a14442a3`），无须在整个内部空间排除零长度。严格滑动幂排除原点磁质量，保证 (1) 和第一份无穷端常数严格正。

由 (2) 有
$$
         4tP_X(2t,1/2)=-g_0(+\infty)-g_W(+\infty).
                                                                    \tag{3}
$$
所以所缺的是投影余项至少达到刚体项的**全部**份额。对每条实际切线各有一份严格正的余项已由候选输入给出。[真空势的紧窗](window.md)给出余项在实时间边界上必有的反号以及跨切线的同一枚测试。

## 计算

写 $E=\sqrt{|p|^2+m^2}$。在单磁坐标中，$A=E$，真面一次位置为 $\pm i E\partial_{p_i}$，壳测度为 $d^2p\,d\rho_X(m)/E$。由 t16x 正损失 (2)，$Q_0$ 即对单磁幅度的两个水平一阶偏导取平方和，使用 $d^2p\,d\rho_X$。该式先对正实高度与实水平位置的磁点成立，取点可用 05 [磁波粗界 (3)](../../20261211-ising-c4-05/energy/packet.md)（`7e2569a3`）在物理锥内指数衰减的测试上逼近。于是对 $0<z<1$ 可直接计算，其余 $z$ 由全纯延拓。也可在实 $z>1$ 对 $e^{t\lambda p_1}$ 先截断水平动量，因 $z>|\lambda|$ 可在同一图中撤去。

两槽相乘并减去 $t^2 A$ 给
$$
 F_0(z)=t^2\iint
    \left(2\lambda^2-2z\lambda p_1/E-z^2m^2/E^2\right)
             e^{-2tzE+2t\lambda p_1}\,d^2p\,d\rho_X(m).
$$
括号内前两项乘指数是 $\lambda/t$ 倍的 $p_1$ 全导数。对余下的 $E^{-2}$ 写成 $E^{-1}\int_0^\infty e^{-sE}ds$，用质量壳的二点公式得
$$
 F_0(z)=-2\pi t^2 z^2\int m^2\,d\rho_X(m)
           \int_0^\infty\frac{e^{-mR}}R\,ds,
       \qquad R=\sqrt{s^2+4tzs+4t^2}.                               \tag{4}
$$
以上等式在 $0<z<1$ 时由绝对收敛换序。式 (4) 的 $R$ 取正实部支，在 $\Re z\ge0$ 有 $\Re R\ge\sqrt{s^2+4t^2}$。因 $m^2 K_0(2mt)$ 在零端为 $O_t(m^2(1+|\log m|))$，无穷端指数衰减，得到闭半面的 $O_t(|z|^2)$ 上盖。对 $z=iy$，令 $w=s+2ity$，则 $R=\sqrt{w^2+4t^2(1+y^2)}$。把水平路径移至正实轴，新增的虚轴线段上被积函数为实，积分纯虚。每个 $m>0$ 在无穷处由指数衰减撤去短竖段。实部即 $K_0(2mt\sqrt{1+y^2})$，证明 (1)，其微分在有限 $y$ 段由指数积分直接控制。

实 $z\ge1$ 时将 (4) 的内变量改成 $R$，
$$
 z\int_0^\infty \frac{e^{-mR}}R ds
       =\int_{2t}^\infty\frac{z e^{-mR}}{\sqrt{R^2+4t^2(z^2-1)}}dR
        \longrightarrow\frac{e^{-2tm}}{2tm}.
$$
极限值也是逐 $m$ 的上盖，代入即得 (2) 的刚体项。总项两端用边界稿 (2)，按 t16w 单条线段稿把质量导数和内部长度平方分开。质量导数的贡献为 $\pi t\int m e^{-2tm}d\rho_X(m)$，可用
$\int_0^\infty l^{-3/2} e^{-4t^2l-m^2/(4l)}dl=2\sqrt\pi e^{-2tm}/m$ 核对。这给出 (2)–(3) 的其余等式。若需要在 $y$ 轴直接核常数，(1) 给
$$
            \frac1\pi\int_{\mathbb R}\mu_0(y)\frac{dy}{y^2}
                                  =-g_0(+\infty).
$$
确实 $K_0(b\sqrt{1+y^2})=\int_0^\infty e^{-b\sqrt{1+y^2+x^2}}dx/\sqrt{1+y^2+x^2}$，按半平面的极坐标积分即可。对 $\mu_W$ 或 $\mu$ 尚未作同样的绝对可积断言。

## 正质量自由场的实边

沿用 05 的[自由场真面 (1)](../../20261211-ising-c4-05/boost/massive.md)（`642b4e1f`）及[改进应力、真空乘法 (1)](../../20261211-ising-c4-05/evolution/gaussian.md)（`a6ba58d1`）。质量取 $m>0$，$K(r)=e^{-mr}/(4\pi r)$，即 $d\rho=\delta_m/(8\pi^2)$。在一次空间梯度只取确定值且像稠密于全部确定性平方可积向量，故 $W=0$。此时
$$
  \boxed{\quad
     \mu(y)=\frac{m^2t^2 y^2}{4\pi}K_0(2mt\sqrt{1+y^2}),\qquad
     -g(+\infty)=\frac{tm}{8\pi}e^{-2tm}>0 .
   \quad}                                                            \tag{5}
$$
特别[边界稿 (4)](../ground/boundary.md)的每个正有理核在此例给严格**正**的读数。

也可在相反楔上直接核对 (5)。记 $s=t y$，$x=t\sqrt{1+y^2}$，两次一阶磁场放在 $(s,-x,0)$ 和 $(-s,x,0)$。面权是 $|Y|^2$，故整面势为 $-m^2{:}\langle\xi,E^{-2}\xi\rangle{:}/2$。与锐时场交换时，$\xi$ 给 $\pm i\sin(sE)/E$，两次交换的真空期望为
$$
          m^2\int e^{2ixp_1}\frac{\sin^2(sE)}{E^4}
                                      \frac{d^2p}{(2\pi)^2}.
$$
这里先对两枚场平滑，势按紧窗撤去的配对定义。自由方程使两枚场对零面磁迹的交换支撑各在因果底盘，可用固定光滑底面测试作上述配对。$\sin^2(sE)/E^4-s^2/E^2$ 的空间逆变换支在半径 $2|s|$ 的闭盘。确实其值及一次时间导数在零时为零，二次导数是 $-2\int_0^{2s}\sin(vE)/E\,dv$，由 Klein–Gordon 有限传播即得。故在 $x>|s|$ 只余 $m^2s^2 K_0(2mx)/(2\pi)$。这里 $E^{-2}$ 的面核由热核积分 $\int_0^\infty (4\pi r)^{-1}e^{-m^2r-|Y|^2/(4r)}dr$ 给出。所得恰为 (5) 的两倍，与边界稿 (3) 一致。

这个自由场的相反楔交换、正能量、真面局部梯度和应力的局域性均不妨碍上述相反号。它的红外有质量，短距磁维数为 $1/2$，且有 05 指出的改进接触，不能当成题定 Ising 的反例。即使在抽象单磁空间取 $d\rho=Cm^{2\delta-1}dm$、$0<\delta<1/4$，同样只用刚体项时，二点是严格幂，(1) 及 $-g_0(+\infty)>0$ 仍成立。这种多质量只作为单磁空间反测，未给出以混合磁迹本身分隔的真面或相应的局域应力。
