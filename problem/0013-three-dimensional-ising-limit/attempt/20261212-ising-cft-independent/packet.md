# 用两个能量波包取到实际散射边缘

沿用[能量域](channel.md)、[预解式 (1)](resolvent.md)、[注入 (5)](injection.md)。令 $I$ 是 $(2m,2m+r)$ 内充分近阈值的相对紧开区间，$K$ 的支撑足够小，保证
$\min_{k} h_k=2\omega(K/2)<\inf I$。用两个不平行的相对动量小角区，使四个外动量片两两不交。实际用时先取 $I$ 内一点，再局部选各个开支撑。输入输出测试 $g,f_*$ 取光滑紧支，$\chi\in C_c^\infty(I)$。设 $e,e'\in S^1$，
$$
 h_{r_K(x,e)e}=x,\quad r_K(x,e)>0,\qquad
 k_x=r_K(x,e)e,\quad k'_x=r_K(x,e')e',\qquad
 J_K(x,e)=\frac{r_K(x,e)}{(2\pi)^2\partial_r h_{re}|_{r=r_K(x,e)}}.
$$
此处 $\omega$ 严格凸，$h_{re}$ 为偶函数且正半轴严格增。$J_K$ 是 $d\bar k$ 换成能量与角度的密度。选支撑使 $k_x,k'_x$ 及波包所在动量都在前文小域内。

**边缘公式。** 下式的 $A$ 取自[能量域 (2)](channel.md)，按负四阶约定。$d e,d e'$ 为圆周弧长。
$$
 \boxed{\begin{aligned}
  &\int dx\, d\bar K\,d e'\,d e\
    \chi(x)e^{-2\tau x}J_K(x,e')J_K(x,e)
      \overline{f_*(K,k_x')} g(K,k_x)\,
               A(x+i0;K,k_x',k_x)\\
  &\qquad=\frac{i}{2\pi}
     \left\langle\mathcal W_+ f_*,
                      \chi(H)e^{-2\tau H}\mathcal W_- g\right\rangle .
 \end{aligned}}
 \tag{1}
$$
左侧是单变量预解式的分布边缘配对，未对带能量守恒的分布逐点取值。右侧采用 (4) 的原传递滤波器，保留各自的单粒子振幅。只在四个动量片分离时使用本式，不讨论前向的恒等项。

## 非实总能量

取非负非零 $\gamma\in C_c^\infty((1,2))$，
$$
    k_0(w)=\int\gamma(s)e^{isw}\,ds,\quad
    \rho(w)=\frac{k_0(w)}{w-i},\quad
    c_\gamma=\int\gamma(s)e^{-s}ds,\qquad
    \int_\mathbb R\rho(w)\,dw=2\pi i c_\gamma .
$$
最后式可用 $(w-i)^{-1}=i\int_0^\infty e^{-u} e^{-iuw}\,du$。$\rho$ 为 Schwartz 函数，允许复值。令 $E=x+i\epsilon$，$w_k=(h_k-x)/\epsilon$，$w_{k'}$ 同理。考察
$$
 I_\epsilon=\int dx\,\chi(x)e^{-2\tau E}
      [A(E)]\big(\epsilon^{-1}\overline{\rho(w_{k'})} f_*,
                              \epsilon^{-1}\rho(w_k)g\big).
 \tag{2}
$$
注意第一槽反线性。两侧实际上都出现相同的核 $\rho$，不是一对模平方。

从[能量域边缘](channel.md#分布边缘)看，将两边 $d\bar k$ 分别改为 $h_k=x+\epsilon w$、$h_{k'}=x+\epsilon w'$。则 (2) 的极限是 $(2\pi i c_\gamma)^2$ 乘 (1) 左侧。细节为，在 $I$ 稍大区间内，各半径、Jacobian 及其固定阶导数光滑一致。两能量离开该区间的尾由 Schwartz 快速下降支付，允许预解式的 $1/\epsilon$ 上界与固定次测试导数。其余把半径和测试中的 $x+\epsilon w$ 换回 $x$，连同有限阶 $K$ 导数，误差 $O(\epsilon(1+|w|+|w'|)^C)$。对 (6) 型预解式先把误差上界取出，再作 $x$ 的绝对积分只花 $C(1+|\log\epsilon|)$。对 $w,w'$ 积分后误差为零极限。故 (1) 的边缘按倾斜曲面取值确有定义，且可将 $k_x$ 换为沿相同支的 $k_{x+i\epsilon}$ 再取边缘。

## 预解式留下的唯一项

按[预解式 (1)](resolvent.md)，$d_k=\epsilon(w_k-i)$，故 $d_k\epsilon^{-1}\rho(w_k)=k_0(w_k)$。平滑核项以两个动量的 $L^1$ 估计，积分 $O(\epsilon^2)$。在主项中，乘 $k_0(w_k)$ 的波包 $L^2$ 范数为 $O(\sqrt\epsilon)$，乘 $d_k k_0(w_k)$ 后为 $O(\epsilon^{3/2})$。预解式范数至多 $1/\epsilon$，故含 $R(E)$ 的项都趋零。剩下
$$
      -\frac14\int dx\,\chi(x)
       \left\langle J[\overline{k_0(w_{k'})}f_*],
           (H-E)^{-1}J[k_0(w_k)g]\right\rangle .
 \tag{3}
$$
可将 $J$ 都换成 $J_*=\lambda(H)J$，取[注入稿](injection.md)中光滑截断在 $\operatorname{supp}\chi$ 的邻域为一，差项由余部预解式一致有界及上述二范数为 $O(\epsilon)$。

## 时间方向

用
$$
          (H-E)^{-1}=i\int_0^\infty e^{-i(H-x)v-\epsilon v}\,dv .
$$
展开两个 $k_0$，设输入与输出时间参数分别为 $s,s'$，令 $u=v-(s+s')/\epsilon$，先积分 $x$。记 $\widetilde\chi(u)=\int \chi(x)e^{ixu}\,dx$，得到 (3) 等于
$$
  -\frac i4\int \gamma(s)\gamma(s')\,ds\,ds'
   \int_{u\ge-(s+s')/\epsilon}\widetilde\chi(u)
       e^{-\epsilon u-s-s'}\,
     \left\langle
       e^{iHs'/\epsilon}J_* e^{-ihs'/\epsilon} f_*,
       e^{-iHu}e^{-iHs/\epsilon}J_* e^{ihs/\epsilon}g
     \right\rangle du .
 \tag{4}
$$
这一步解释了为何两侧都需 $\rho$。两个自由时间方向相反，得到一出一入两种极限。因 $e^{-\epsilon u-s-s'}\le1$，$\widetilde\chi$ 可积，$J_*$ 有界，由[注入 (5)](injection.md)和支配收敛，(4) 趋于
$$
      -2\pi i\,c_\gamma^2
         \langle\mathcal W_+ f_*,
                         \chi(H)e^{-2\tau H}\mathcal W_-g\rangle.
$$
这里 $\lambda=1$ 在 $\chi$ 支撑，两个次序各自给因子二。除以 $(2\pi i c_\gamma)^2$ 即得 (1)。本推导使用波包和有界投影，未将单个实动量上的广义态代入无界场算子。
