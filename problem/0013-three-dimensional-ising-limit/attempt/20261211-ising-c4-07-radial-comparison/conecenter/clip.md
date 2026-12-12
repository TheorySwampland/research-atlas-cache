# 最速弱边际是截断的 Haar 一次绝对矩测度的混合

Lacia，ising-c4-07。采用[锥内缺量 (1)–(4)](interior.md)的候选条件，沿任一 $D(Nx)\to0$ 弱星的子列取其共同形状边际 $\rho=\bar p$。$D$ 为归一化迹列的实频损失，$\rho$ 由[固定正高度极限 (1)、(7)](linear.md)给出，横反射使它为偶概率。记 $\Delta=1-\rho(y^2)$。**不要求 $\Delta=0$**，也不取任何整锥模期望上盖。

## 结论

对 $0\le r<\infty$ 定义偶概率
$$
     \rho_r(dy)=
       \frac{\displaystyle
             r\,\mathbf1_{|y|<r}\frac{dy}{(1+y^2)^2}
                    +\frac{\delta_r+\delta_{-r}}{2(1+r^2)}}
                     {1+r\arctan r},\qquad
            \rho_\infty(dy)=\frac{2\,dy}{\pi_{\rm c}(1+y^2)^2}.
$$
存在唯一的 $[0,\infty]$ 上概率 $\sigma$ 使
$$
 \boxed{\begin{aligned}
       \rho &=\int\rho_r\,d\sigma(r),\\
       \Delta&=\int\frac{1}{1+r\arctan r}\,d\sigma(r),\\
       \rho(|y|)&=\int\frac{r}{1+r\arctan r}\,d\sigma(r).
 \end{aligned}}                                                     \tag{1}
$$
最末两式在 $\infty$ 取连续延拓。于是有绝对常数 $c>0$ 使
$$
 \boxed{\qquad
       c\Delta^3\le \frac2{\pi_{\rm c}}-\rho(|y|)
                               \le\frac2{\pi_{\rm c}}\Delta .
       \qquad}                                                       \tag{2}
$$
特别地，无逃逸可以只检验一次绝对矩的下盖。它在所有二阶矩至多一的概率上关于弱拓扑连续，无须再交换无界二阶矩。亦可取任意非零的非负连续函数 $g$ 于 $[0,\infty)$，$g$ 非减，$\rho_\infty(|y|g(|y|))<\infty$，有
$$
      \rho(|y|g(|y|))\le\rho_\infty(|y|g(|y|))
$$
且取等当且仅当 $\Delta=0$。这些结论只针对 $\rho$ 及从同一类极限得到的弱边际，不是对每个有限 $N$ 或每个形状谱点的上盖。

## 锥内正测量

沿用[锥内纵向矩 (1)–(3)](cone.md)。取任一有紧严格类时动量支撑的单位单迹波 $\psi$ 及一份未来宏观极限 $S$，本页只在未来使用，所以省去 $+$ 下标。令 $n$ 为空间轴，$u=u_n,\ v=v_n$，$Y=n^\perp\cdot\mathbf x$，置
$$
             z=Y/(\sqrt2\,u),\qquad
             B=\int\langle b_n\rangle_\psi\,dn
                             =\langle P^0\rangle_\psi/\sqrt2 .
$$
由[固定窗极限 (3)](interior.md#固定窗的联合极限)，$S^{uu}$ 在 $(u,z)$ 的投影于 $u>0$ 为 $du\,d\alpha_n(z)$，其中
$$
       \alpha_n(g)=\int b_n\,\rho\!\left(g\left(
                       \frac{k+M y}{\sqrt2 b_n}\right)\right)d\omega_\psi.
$$
取非负 $\varphi\in C_c^\infty(0,\infty)$、$\int\varphi=1$，定义
$$
   \rho_\psi=B^{-1}\int \alpha_n\,dn,\qquad
   \lambda_\psi(g)=
       \frac1B\int\!\!\int\varphi(u)g(z)
                    \frac{2uv-Y^2}{2u^2}\,dS^{uu}\,dn .
$$
后者非负且总量为 $\Delta\langle M\rangle_\psi/\langle P^0\rangle_\psi$，由[锥内缺量 (2)](interior.md#结论)。将证明
$$
      \boxed{\qquad
       \int\big((1+z^2)g'(z)-2z g(z)\big)\,d\rho_\psi
                        =\int g'(z)d\lambda_\psi ,
             \qquad g\in C_c^\infty(\mathbb R).
            \qquad}                                                 \tag{3}
$$

## 横向通量及其尾

先说明 $S^{uY}$ 沿整条 $v$ 的有号积分及角度微分。对 $u$ 的任一固定正紧段 $I$，$L\gg1$，
$$
 \begin{aligned}
   \int\!\!\int_{\{u\in I,\ L\le v\le2L\}}d|S|\,dn
          &\le C_{\psi,I} L^{1/2},\\
   \int\!\!\int_{\{u\in I,\ L\le v\le2L\}}dS^{uu}\,dn
          &\le C_{\psi,I} L^{-3/2}.
 \end{aligned}                                                       \tag{4}
$$
首式由锥内角宽 $O(L^{-1/2})$ 和 $|t|\le C L$ 的总变差直接得到。次式用[锥内矩 (3)](cone.md#去掉锥顶)后的 $v$ 一次矩及其 $O(L^{-1/2})$ 截断误差，再除以 $L$。可在 $I$ 上盖一枚固定非负测试。

点态上对 $S$ 相对于总变差取矩阵密度 $T$。因所有零向平方非负，测试
$du+l\,dY+(l^2/2)\,dv$，$|l|\le1$ 的正负两号，得
$$
               |T^{uY}|\le C\sqrt{T^{uu}} .
$$
确实 $T$ 的所有分量有绝对上盖，故 $2|l T^{uY}|\le T^{uu}+C l^2$，再优化。由 (4) 和 Cauchy 得到同一长环内 $\int |S^{uY}|\,dn=O(L^{-1/2})$。因而该分量在任意 $I$ 上可按角平均在全体 $v,Y$ 绝对积分。

令 $J_n$ 为 $S^{Yu}$ 在 $(u,Y)$ 上的推前，$P_n$ 为 $S^{uu}$ 在同两变量上的推前。取带 $v/L$ 截断的紧支测试，按 $u$ 分量守恒，再去截断。纵向导数误差由 (4) 首行除以 $L$ 趋零，故对几乎每个 $n$ 有
$$
                   \partial_u P_n+\partial_Y J_n=0
                                  \quad(u>0).
$$
$P_n$ 由 $du\,d\alpha_n$ 经 $Y=\sqrt2 u z$ 推前，直接有
$\partial_u P_n+\partial_Y((Y/u)P_n)=0$。两份横向通量均在 $I$ 上有有限变差，后一份因 $\alpha_n$ 有二阶矩。故其差不能有 $Y$ 上的常值部分，得
$$
                        J_n=(Y/u)P_n.                              \tag{5}
$$

## 对轴作一次微分

以 $n$ 的正向角为变量，记导数为点号，则
$$
 \dot u=-u z,\qquad \dot v=u z,\qquad
 \dot Y=(u-v)/\sqrt2,\qquad
 \dot z=\frac{1+z^2}2-\frac{2uv-Y^2}{4u^2},\qquad
                     \dot S^{uu}=-\sqrt2 S^{uY}.
$$
固定时空点求导。对 $\varphi(u)g(z)\chi(v/L)S^{uu}$ 先微分再对全角积分为零，其中 $\chi$ 是光滑紧截断，在零附近恒一。$\chi'$ 项由紧 $z$ 窗和总量上盖为 $O(1/L)$。其余各项由 (4)、整线一次纵矩和 $S^{uY}$ 的绝对上盖传至全线。由 $-\int u\varphi'(u)du=1$，$\varphi$ 项贡献 $\int z g(z)d\rho_\psi$，张量导数项按 (5) 贡献 $-2\int z g(z)d\rho_\psi$，均已除过 $B$。余项来自 $\dot z$，合并乘二即得 (3)。

取一列单迹波，支撑缩向静止质量一的动量点，则 $\rho_\psi$ 弱趋 $\rho$。由紧 $\mathbf P$ 邻域内 $b_n$ 一致离零，直接代入 $\alpha_n$ 即得。不要求事先存在固定动量点上的应力。对 $\lambda_\psi$ 取模糊收敛子列，得到总量至多 $\Delta$ 的有限非负测度 $\lambda$，满足
$$
                    ((1+z^2)\rho-\lambda)'=-2z\rho .                \tag{6}
$$
因此 $\lambda$ 唯一，由反射也为偶。下一步说明其总量没有在取模糊极限时再损失。

## 解一阶式

令 $a(z)=2\int_{(z,\infty)} y\,d\rho(y)$。这是非负偶函数（忽略跳点代表），在正半轴非增，且
$$
         \int_{\mathbb R}a(z)dz=2\rho(y^2),\qquad
                        a(0)=\rho(|y|).
$$
由 (6)，两份有限测度的分布导数相同，故
$$
        (1+z^2)\rho(dz)=a(z)\,dz+\lambda(dz).
$$
取总量即知 $\|\lambda\|=1-\rho(y^2)=\Delta$。再写 $b(z)=(1+z^2)a(z)$，按分布微分
$$
                        db=-2z\,d\lambda .
$$
故 $b$ 在正轴非增，取 $b_\infty=\lim_{z\to+\infty}b(z)\ge0$。令 $m=(|\cdot|)_*\lambda$。于 $z>0$ 有
$$
                b(z)=b_\infty+\int_{(z,\infty)}r\,dm(r).
$$
特别 $\int r\,dm(r)\le\rho(|y|)\le1$。因此
$$
   \rho(dy)=b_\infty\frac{dy}{(1+y^2)^2}
      +\int_{[0,\infty)}
          \left(\frac{r\mathbf1_{|y|<r}}{(1+y^2)^2}dy
                +\frac{\delta_r+\delta_{-r}}{2(1+r^2)}\right)dm(r).
                                                                    \tag{7}
$$
括号中的总量是 $1+r\arctan r$，绝对一次矩为 $r$。在无穷点给质量 $\pi_{\rm c} b_\infty/2$，在有限部分给测度 $(1+r\arctan r)dm(r)$，就得到 (1) 的概率 $\sigma$。反向看每个有限 $r$ 的括号代入 (6)，相应的 $\lambda$ 就是 $(\delta_r+\delta_{-r})/2$，无穷点给零。因此 $\lambda$ 的唯一性给出混合的唯一性。

由 (7)，
$$
 \frac2{\pi_{\rm c}}-\rho(|y|)
     =\frac2{\pi_{\rm c}}\int_{[0,\infty)}
                         (1-r\arctan(1/r))\,dm(r).
$$
括号在零点取一，等于 $\int_0^1 s^2/(r^2+s^2)ds$，在 $[1/2,1]$ 上积分得其下盖 $c/(1+r^2)$。若 $\Delta>0$，$m([0,2/\Delta])\ge\Delta/2$，故得 (2)。一般 $g$ 的比较可直接把每个有限 $r$ 的括号乘 $|y|g(|y|)$ 并积分。所得等于
$$
               r\,\mathbf E[g(\min(Z,r))],\qquad
       \Pr(Z\in dz)=\frac{2z\,dz}{(1+z^2)^2},\quad z>0 .
$$
无穷点的相应归一测量为 $(2/\pi_{\rm c})\mathbf E[g(Z)]$。由非减性和 (2) 即得上盖及其严格性。这也解释了为何本页对一次绝对矩的加权分布使用截断，而不是直接截断 $\rho_\infty$ 本身。

## 一个单频读法

若沿该子列存在任意固定 $x_0>0$、$y_0>0$，使
$$
           \limsup_N
       \langle m(Nx_0+i y_0),\nu(|y|)m(Nx_0+i y_0)\rangle
                                      \ge 2/\pi_{\rm c},
$$
则 $\Delta=0$。因为 $p\mapsto p(|y|)$ 在二阶矩至多一的弱紧集连续且有界，[有限高度 (1)、(7)](linear.md)给左边实际极限为 $\rho(|y|)$。此时可用[多轴乘积 (1)](word.md)。这里没有从有限频率的调和方向或单次泄漏读数推出该下盖。
