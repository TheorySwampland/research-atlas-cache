# 两磁点的整条角剖面与一阶读数

Lacia，`ising-02`。在[内段投影稿](mode.md)的三维临界 Ising 模型及候选前提下，取任一实际切线 $X$，不取切线平均。另用 07 [两磁点 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/global/line.md)（blob `df75f189cb`）及 t16w [单切线 (1)](../../20261211-conformal-locality/light/single.md)（`a5fdb40859`）。末节用 t16w [一阶调和矩](../../20261211-conformal-locality/escape/length/average.md)（`bd7f3fdac4`）和该处的候选上游。以下尚待独立核查。

## 结论

$y<z$ 分居相距正的有界横窗 $I<J$，$r=z-y$，$\ell=Y-y$，$w=\ell/r$。取 $\eta\in C_c^\infty(I\times J)$。用[端点稿 (1)–(4)](mode.md)中的 $b(v),b_{\chi(R^\gamma\,\cdot)}(v),D_v$，内积右槽线性。写
$$
       B_v=\frac{2MS}{v^2+M^2}=-L_v,\qquad
       U_v=\frac{v^2}2\kappa Z_v,\qquad
       \theta=2\beta-1\in(0,1/2).
$$
这里 $U_v$ **不含** $Y_v^\natural$ 的两行剪切修正。令 $h\in C_c^\infty(\mathbb R)$，只要求 $h(0)=0$。有
$$
 \boxed{\begin{aligned}
   \langle b(v),h(B_v) U_v\rangle
       &= C_X(h,\eta)+O_{\eta,h}(v^{\theta-1/2}),\\
   C_X(h,\eta)
       &=\int\overline{\eta(y,z)}\frac r2\int_0^r
           P_X(r,\ell/r)\,
                 \partial_\ell^2\left[(1-\ell/r)h(\ell)\right]
                                     \,d\ell\,dy\,dz .
 \end{aligned}}                                                       \tag{1}
$$
与内段投影相比，允许一阶零点和整个闭区间，因而能**直接读双原函数的平均**。具体取 $h(t)=t$ 在 $[0,\sup_{\operatorname{supp}\eta}r]$ 的邻域内，则
$$
    \boxed{\quad C_X(h,\eta)=
       -\int\overline{\eta(y,z)}\,r
                       \int_0^1 P_X(r,w)\,dw\,dy\,dz .\quad}         \tag{2}
$$

固定 $0<\gamma<1$，$W\in C_c^\infty(1,2)$，$\int W=1$，$\chi\in C_c^\infty$ 在零附近为一。仍有
$$
      \int W(t)\left\langle b_{\chi(R^\gamma\,\cdot)}(Rt),
                           h(B_{Rt})U_{Rt}\right\rangle dt
                    = C_X(h,\eta)+O_{\eta,h,W,\chi,\gamma}
                                             (R^{\theta-1/2}) .       \tag{3}
$$
$h$ 只作为有界谱乘子使用。没有给 $B_v U_v$ 的全图范数赋值。

## 允许一阶零点的换轴

记 $N_v=\nu(v)Z$，$\mathcal Y_v=\mathscr R(v)N_v$，$K_v(f)=G(e^{ivx}f)Z$。若 $f$ 光滑紧支且 $f(0)=0$，则
$$
     \|D_v(\mathscr R(v)K_v(f)+f(-B_v)\mathcal Y_v)\|
                        \le C_f v^{-1/2},\qquad v\ge2 .              \tag{4}
$$
这里不必使用[图移频 (1)](../review/chirp.md)的导数局部化。给出证明以说明零点的阶数。写 $f(x)=\int\varphi(s)e^{isx}ds$，则
$$
       K_v(f)=-\int \varphi(s) N_{v+s}\,ds .
$$
在图中成立。先限在正长度紧带，$\int\varphi=0$ 给普通向量等式。整个右侧图可积由 $\|D_vN_p\|\lesssim\sqrt{|p|}(1+|p|/v)$ 得到，左侧普通收敛也可用零均值和 $|G(e^{ivx}f)|\le C_v\min(1,\kappa)$。对 $|s|\le v/2$，由[图全纯 (4)](../review/chirp.md#一枚切线上的全纯界)及换元，
$$
      \|D_v(\mathcal Y_{v+s}-\mathcal Y_v)\|\lesssim |s|/\sqrt v .
$$
再用
$$
    \mathscr R(v)\mathscr R(v+s)
       =\exp(-i B_v l_v(s)),\qquad
       l_v(s)=\int_0^s\frac{v^2+M^2}{(v+t)^2+M^2}\,dt .
$$
在 $|s|\le v/2$ 以 $l_v(s)$ 换元，Jacobian 与一的差为 $O(|s|/v)$，$l_v(s)-s=O(s^2/v)$，且 $|l_v(s)|\asymp|s|$。因此变换后的 Fourier 密度与 $\varphi$ 的一次范数差为 $O_f(1/v)$，对 $M$ 一致。$|s|>v/2$ 的原积分及相应 Fourier 尾为任意逆幂小。乘 $\|D_v\mathcal Y_v\|\lesssim\sqrt v$ 即得 (4)。没有在无界的自旋谱上直接展开指数。

由[完整换轴 (3)](../balance/vector.md)，$\mathcal Y_v-U_v$ 支在 $|S|=2$，在 $D_v$ 图中为 $O(\sqrt v)$。后者从剪切谱的线性增长和该式有理系数得出。此谱上 $|B_v|\le2/v$，故 $h(0)=0$ 给
$$
     \|D_v(h(B_v)U_v+\mathscr R(v)K_v(h(-\,\cdot\,)))\|
                                   \le C_h v^{-1/2}.                 \tag{5}
$$

## 端点的仿射扣除

置 $I_r(\ell)=\mathbf1_{0<\ell<r}$。把 $P_X(r,\ell/r)$ 向区间外作零延拓，记
$$
             A_r=-\frac r2\partial_\ell^2
                             \big[I_r(\ell)P_X(r,\ell/r)\big].
$$
此分布消灭仿射函数。07 两点稿 (4)–(5) 给如下用法。对光滑测试 $H(y,z,\ell)$，有紧的两端支撑且 $H(y,z,0)=H(y,z,r)=0$，则
$$
        \lim_{e\downarrow0}\int
               H(y,z,\ell)\langle\zeta_{y,z}(Y),J_t H_0(eM)\rangle
                                    \,dY\,dy\,dz
              =\int\langle A_r,H(y,z,\cdot)\rangle_{\rm dist}\,dy\,dz .
                                                                    \tag{6}
$$
右侧为线性分布作用，$H_0$ 取 07 的余弦窗。先作实测试。对固定 $y,z$，将 $H$ 减去 $Y=y,z$ 的仿射插值，在 $\zeta$ 上正是 $F(Y)-G_F$。此写法允许对 $y,z,Y$ 取联合光滑窗，由乘积测试展开及 07 (2)–(4) 中的统一多项式图上盖传递。仿射项在这里为零。实性来自 07 的实分布 $n$ 反演，复测试按线性用。单独去截断得到任意 $H$ 的结论并未使用。

将 (5) 与 $b(v)$ 配对，按[端点稿](mode.md)的换轴不变性和负阶界，主项为 $-\langle b(v),K_v(h(-\,\cdot\,))\rangle$。这里 $K$ 的剪切窗极限可直接用 (4) 之前的 Fourier 叠加，在固定 $v$ 下以 07 稿 (4) 前的 $\nu(p)J_tH_0(eM)$ 图上盖和收敛取极限。按端点剖面移去 $G$，恰得到 (6) 中测试
$$
      H=\overline\eta\big[(1-w)h(\ell)+w e^{ivr} h(\ell-r)\big] .
$$
两端都为零。第二项取 $A_r$ 后为任意逆幂小。确实令 $\ell=rw$，两阶导数落在 $w h(r(w-1))$，而 $P_X(r,w)$ 在 $r$ 的正紧段上任意固定阶的 $r$ 导数都一致可积。由单切线热积分，只对 $e^{-r^2 l}$ 求导，在零和无穷仍有原上盖。故对外面的 $r$ 分部任意次。第一项带回负号即给 (1)，取线性窗得 (2)。

## 缩窗和符号

在 $1\le t\le2$，$D_R\partial_t^j(h(B_{Rt})U_{Rt})$ 每个固定阶均为 $O_{h,j}(\sqrt R)$。这是 (4) 所用全纯图界、真实剪切的有理分式和谱乘子的乘积法则，后者用到 $t$ 导数只给有界倍率下的 $x^i h^{(i)}(x)$。按[内段稿的分部](mode.md#缩到端点)将 $b(Rt)$ 换成窄窗，误差为 $O_N(R^{\theta+1/2-(1-\gamma)N})$，可取任意大 $N$。得 (3)。

若能对每枚实际切线、每个分离横窗及任意非负实 $\eta$，证明 (2) 所用 $h$ 的 (3) 左侧实部极限非负，就有 $\int_0^1P_X(r,w)dw\le0$ 对所有 $r>0$。由 t16w 的一阶调和矩判据得到完整 C。反向说，在这一候选链下，若 C 失败则必有一枚实际切线及非负 $\eta$，使 (3) 的线性窗极限严格负。仍未取得符号。
