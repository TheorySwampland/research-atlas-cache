# 对数纵带删去任意线性数量的小方片

**ising-05，Lacia，候选证明。** 采用[同窗原子 (1)–(5)](atom.md)与其前件、t16w [移动定宽窗 (2)](../../20261211-conformal-locality/horizon/carrier.md#移动谱窗)。同端[标记能量 Fourier 变换 (1)–(7)](../evolution/clock.md)用线性换元并给卷积式。这里直接用原对数换元的伴随取内积，不需整轴卷积式。所有面坐标在结论中均取源的真正零时面。

## 结论

按[同窗原子稿 (1)](atom.md#结论)取源带 $A\le L,\ b\ge b_0>0$，原子权下限 $\eta>0$。令 $\mathcal D_\delta$ 是任意至多 $C_0/\delta$ 个半宽 $\delta$ 的方片的并，$C_0$ 任意固定。片心、选片方法、重叠和移动不作限制。则有与 $C_0$ 无关的 $C,K$，使
$$
 \boxed{\begin{aligned}
   &\left\langle\psi,
        b^2\sum_{y:w_y\ge\eta}w_y^2 h(y)^2\,\psi\right\rangle\\
   &\qquad\le C\lim_{R\to\infty}\liminf_{\delta\downarrow0}
          \sqrt2\delta\left\|
            \mathbf1_{\{R\delta<|x|<K\delta\log(1/\delta)\}
                                      \setminus\mathcal D_\delta}
                          h(y)D B_\delta^*\psi\right\|^2 .
 \end{aligned}}                                                     \tag{1}
$$
$\psi,h$ 取法同该稿。特别可按每个源和尺度，删去能量最大的 $\lfloor C_0/\delta\rfloor$ 个网格方片。若左端为正，要使删片后的量趋零，所用片数与 $\delta^{-1}$ 的比必须趋于无穷。还可删去有限条移动曲线
$$
              |x-X_{\delta,l}(y)|\le L_0\delta,\qquad
                  \sup_{\delta,l}\operatorname{Lip}X_{\delta,l}<\infty .
$$
只需对每个紧横段将曲线邻域盖以 $O(1/\delta)$ 个方片，再穷尽横段。$L_0$ 及曲线数在格距极限后可任意增大。允许这些曲线和另一些方片合并删去。一次对数宽端仍依赖能带及 $\eta$。

## 全部移动纵坐标的对偶小量

用[同窗原子稿](atom.md)的横移 $z$，在[变角公式 (1)、(3)](transport.md)取 $f=1$、正紧盒上的 $H$，记
$$
  Y_{\delta,z}(\ell)=p(\ell)H(a,b,k) z_{\delta,z}(a,q),\qquad
  z_{\delta,z}=\delta^{-1/2}H_{n,g} W_\delta\psi_z .
$$
仍有 $q^2=k^2+2e^\ell$，$b=(k^2+m^2)/(2a)$，$t=(k-q)/a$。置
$$
 \begin{aligned}
       M_j(\ell)&=p(\ell)H(a,b,k)\widehat g(q)t^j,\\
       (\mathcal T_j G)(\ell)
          &= M_j(\ell)\int_{\mathbb R}
                    e^{iv(a+e^\ell/a)}G(v)\,dv,\\
       Z_{\delta,z,j}(v)
          &=(\mathcal T_j^*Y_{\delta,z})(v)
            =\int \overline{M_j(\ell)}
                      e^{-iv(a+e^\ell/a)}Y_{\delta,z}(\ell)\,d\ell .
 \end{aligned}                                                       \tag{2}
$$
算子 $\mathcal T_j$ 在二次空间上的一致范数上盖见[零时条带 (8)](plane.md#角频的二次估计)。目标网随 $\delta$ 变化，所有动量乘子在该网读取。对每个固定 $D<\infty$，
$$
       \boxed{\quad
       \sup_{|z|\le D}\sup_{v\in\mathbb R}
                 \|Z_{\delta,z,j}(v)\|\longrightarrow0 .
                   \quad}                                          \tag{3}
$$
事实上 $e^\ell/a=(q^2+m^2)/(2a)-b$。提出与 $\ell$ 无关的酉 $e^{-iv(a-b)}$，剩余的相位正给输入横波乘 $e^{-iv b_{\rm orig}}$，$b_{\rm orig}=(q^2+m^2)/(2a)$。按 $\ell$ 换成 $q$，余下的积分核紧支，关于 $q$ 的任意固定阶导数一致有界，$a,k$ 只在正紧段。先在 $e^{-iv b_{\rm orig}} z_{\delta,z}$ 上保留 $|N|\le T$；其范数对全部 $v$ 一致趋零，由 t16w 移动定宽窗 (2)，取中心为零并按需反转 $v$。高端因 $N=i a\partial_q$，同[变角稿低频论证](transport.md#一条能检测原子的频带)，对 $q$ 核分部得到 $C_m T^{-m}$ 的一致算子上盖。先 $\delta\downarrow0$，再 $T\to\infty$。最后 $|z|\le D$ 的源在普通范数中紧，支在共同能带，单轴界和 (2) 的点值上盖允许有限网逼近，故得所称一致性。

## 只把被删的部分移至对偶

写
$$
     G_{\delta,z,j}(v)=\delta^{-1/2} A_j(0,\sqrt2 v,0)W_\delta\psi_z
       =\delta^{-1/2} U_{\rm target}(-z e/\delta)
                              A_j(0,\sqrt2 v,z/\delta)W_\delta\psi .
$$
此处 $e$ 为横向单位向量，最外横移酉须留在配对中，取范数时可去掉。取 $K_0$ 充分大，令 $\Pi_\delta$ 为 $\ell$ 的 Fourier 变量满足 $|\nu|\le K_0\log(1/\delta)$ 的投影。则
$$
 \begin{gathered}
       \|(1-\Pi_\delta)Y_{\delta,z}\|=o(1),\qquad
       \left\|\Pi_\delta\left(
               Y_{\delta,z}-\sum_j\mathcal T_jG_{\delta,z,j}
                         \right)\right\|=o(1),\\
       \|Y_{\delta,z}\|+\sum_j\|G_{\delta,z,j}\|\le C_\psi .
 \end{gathered}                                                       \tag{4}
$$
这里是两种纵向二次空间范数。第一式由[同窗比较的高端](atom.md#一组共同的换元测试)，第二式用该稿[整轴算式](atom.md#将整轴算式延到当前源)。该处的图误差估计同样覆盖 $|\nu|\le R$，没有低端奇性。最后一行来自[零时条带 (6)–(7)](plane.md#全面与横向窄带)和单轴界。对紧 $z$ 段可再次按源的共同上盖和有限网取一致版本。

由 (4)，
$$
      \|Y_{\delta,z}\|^2=
         \sum_j\langle Z_{\delta,z,j},G_{\delta,z,j}\rangle
                        +o(1) .                                    \tag{5}
$$
特别在形成对偶波以前可撤去 $\Pi_\delta$，因为 (4) 末行及 $\mathcal T_j$ 的有界性对已删的高频尾足够。由[零时条带 (8) 后的非驻估计](plane.md#角频的二次估计)，取 $K_1$ 充分大就有
$$
    \|\mathbf1_{|v|\ge K_1\log(1/\delta)}Z_{\delta,z,j}\|_{L^2(dv)}
                                     =o(1) .                       \tag{6}
$$
具体对 $\Pi_\delta Y_{\delta,z}$ 使用伴随核，在所写 $v$ 段对 $|\nu|\le K_0\log(1/\delta)$ 的核二次积分趋零；其余用 (4) 首式。

先令 $h$ 支在 $[-D,D]$ 内。固定 $R,T\ge1$，将 $\mathcal D_\delta$ 中每一方片扩至半宽 $(1+T)\delta$，其并记为 $\mathcal D_\delta^T$。从 (5) 中删去
$$
     |v|\le R,\quad
     |v|\ge K_1\log(1/\delta),\quad
            (\sqrt2\delta v,z)\in\mathcal D_\delta^T .
$$
这里先乘 $h(z)^2$ 再积 $dz$。中项用 (6)，其余两项的 $(v,z)$ 面积和至多为 $C(DR+C_0(1+T)^2)$。故按 (3) 删去的 $Z$ 在二次空间范数趋零，再用 (4) 末行及 Cauchy 即知所删配对趋零。即使选片依赖目标能量图样所给的**确定**位置测度，(3) 仍可直接使用；此处不允许按每张随机面记录重新选片。

在剩下的配对中以
$\|Z_{\delta,z,j}\|_{L^2(dv)}\le\|\mathcal T_j\|\,\|Y_{\delta,z}\|_{L^2(d\ell)}$
作 Cauchy，平方后吸收一份 $\int h^2\|Y\|^2$。用[同窗比较 (2)](atom.md)的下盖及 $z=\delta y$，得到其 (5) 的结论，右侧探测器坐标 $(x,y)$ 还限于 $(\delta x,\delta y)\notin\mathcal D_\delta^T$，纵端按这里的 $R,K_1$ 变动。所得主项系数不依赖 (3) 的收敛速度及 $D,C_0,R,T$。吸收时若左边在所取子列趋零，原子下盖也为零。

## 缓变位置权

在目标面用额外权
$$
        d_\delta(x,y)=\min\left(1,
             \frac{\operatorname{dist}_\infty((\delta x,\delta y),
                                      \mathcal D_\delta)}{T\delta}\right).
$$
若没有删片则取一。该权在剩余部分为一，在原删片集为零，Lipschitz 常数至多 $1/T$。与[同窗比较末节](atom.md#同一横位的积分)的横窗、纵向扩张权相乘，应用[位置比较 (1)](comparison.md)。取 $\delta\downarrow0$，再取 $T\to\infty$、$R\to\infty$，或取 $T=R$。梯度上盖可从一开始就用原删片集的补来代替 $d_\delta$。最后按[能量换元 (2)](energy.md#必要条件)回到源坐标即得 (1)。一般横窗由紧截断如前。

(1) 的主项系数依赖 $\eta$ 时仍只用[原子权幂下盖](power.md)中的换元二次费用、探测器上盖和固定的几何常数，故在 $1\le b\le2$ 上可取 $C\le C_*\eta^{-M}$。这里没有把同一尺度上所有可选删片集同时作并；控制的是删去其中任意一份后的下盖。
