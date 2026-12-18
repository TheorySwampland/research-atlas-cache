# 用三点式确定每枚标记的矩阵变化

沿用[一参数弧](rigidity-arc.md)的记号。写 $\tau=\log B$，

$$
            C=B^{-3}e^{\tau D},\qquad D=\tau^{-1}\log(B^3 C).
$$

$D$ 常数项为零，所有指数和对数在有限环中按有限和计算。因 $B^3 Cw=w$，有 $Dw=0$。只看 $E$ 中的标记，记它们的 $m$ 点连续核为 $K_m$。对任意共形多项式速度 $Y$，$\lambda=\operatorname{div}Y/3$，令

$$
 \mathscr W_m(Y,D)K_m
     =\sum_i (Y(x_i)\cdot\partial_{x_i}+3\lambda(x_i))K_m
                             -\sum_i\lambda(x_i) K_m\circ_i D .     \tag{1}
$$

$\circ_i$ 表在第 $i$ 个向量槽上预合成。**本页假定** $(1)=0\bmod t^n$ 在 $m=2,3$ 成立，$q(t)$ 本身和标记取至 $t^n\bmod t^{n+1}$。以下公式都是取模 $t^n$，用于把 Ward 式从低一阶推到下一阶。$n=1$ 的起点由[基点初级态](rigidity-primary.md)和[基点分离核](rigidity-profile.md#基点)得到。

## 低一阶的三点式

令 $H=K_2(0,p)$，$|p|=1$。由平移、旋转、交换，$H$ 与 $p$ 无关且对称，常数项是内积。由[十项消元](rigidity-ward.md)在两个点上直接使用 $F_{x,y}$，得 $H D=D^{\mathsf T} H$。三点有对称三线性型 $T$，使

$$
  K_3(x_1,x_2,x_3)[v_1,v_2,v_3]
    =\frac{T[e^{l_1D}v_1,e^{l_2D}v_2,e^{l_3D}v_3]}
           {|x_1-x_2|^3|x_2-x_3|^3|x_3-x_1|^3},\qquad
        l_i=\log\frac{|x_i-x_j||x_i-x_k|}{|x_j-x_k|}.
                                                                    \tag{2}
$$

对每个生成元，所有点同时变化时 $\log|x_i-x_j|$ 的变化为 $(\lambda(x_i)+\lambda(x_j))/2$，故 $l_i$ 的变化为 $\lambda(x_i)$。把 (2) 的分母和指数反向移到左侧，(1) 使所得量沿生成元不变。三处的生成元值张成有序三点构形的切空间。可用平移、反演和伸缩把前两点换到零和无穷远，此时两点的变化由平移及其反演共轭给出，固定这两点的转动和伸缩足以任意移动第三点。换元保存共形生成元空间，直接对平移、反演的共轭求导即可。有序分离构形空间连通，得 $T$ 常数，置换对称性给槽对称。

## 短距系数的球面平均

定义矩阵 $S$ 为

$$
                         H(Sv,u)=4\pi T[v,w,u].
$$

令 $\mathcal C_{33}^3$ 为[连续短距核](rigidity-profile.md)的能量三系数。其前两槽在 $E$ 上时，对方向求球面积分已落在 $E$ 中，因整套构造翻号、立方等变。记 $s=\log r$。则

$$
          \int_{S^2}\mathcal C_{33}^3(r\omega)[v,w]\,d\omega
                         =r^{-3} e^{-sD} S e^{sD} v .               \tag{3}
$$

确实，在 $0,r\omega,p$ 处对 (2) 用 $Dw=0$。球面积分给出 $4\pi r^{-3}T[e^{sD}v,w,e^{-sD}u]$，误差 $O(r^{-2}(1+|s|)^c)$。另一方面按[短距展开 (6)](rigidity-profile.md)，能量 $f$ 的项在 $r=r_0 B^{-k}$ 时是 $r^{f-6}$ 乘关于 $k$ 的有界次多项式。$f>3$ 的项乘 $r^3$ 后趋零，$f<3$ 的有限多个项在这一配对内必各自为零，因为不同指数率的多项式和不可能相消为较小量级。故 $f=3$ 项与 (2) 的主项相同，差乘 $r^3$ 后既是多项式又趋于零。取 $k=0$，任意 $r_0>0$ 均成立。最后用 $HD=D^{\mathsf T}H$ 和 $H$ 的可逆性得到 (3)。未假定所有低能通道的短距系数本身消失。

## 局部和式的常数项

沿用[一参数弧 (6)](rigidity-arc.md)的径向截断，仍用 $\chi(r)$ 表其半径函数。定义

$$
 \begin{aligned}
    J_0(s)&=\int_0^s e^{-uD} S e^{uD}\,du,\\
    c_\chi&=\int_{\mathbb R}(\chi(e^u)-{\bf1}_{u<0})
                                      e^{-uD} S e^{uD}\,du,\\
    J_\chi(s)&=J_0(s)+e^{-sD}c_\chi e^{sD}.
 \end{aligned}                                                      \tag{4}
$$

第二行的权有紧支。直接求导或平移积分得

$$
     J_\chi'(s)=S-[D,J_\chi(s)],\qquad
            J_\chi(s+a)=J_0(a)+e^{-aD}J_\chi(s)e^{aD}.              \tag{5}
$$

有与大半径 $r$ 无关的矩阵 $\Gamma$、某个 $\eta>0$，使

$$
                 P(r)=\Gamma+J_\chi(\log r)+O(r^{-\eta}).           \tag{6}
$$

按[远部 (5)](rigidity-far.md)和[弧的速度 (1)](rigidity-arc.md)，在 $\sum_u\chi(u/r)L(M\,\tau_uV)$ 中，对 $u\ne0$ 可把求和项换成 $\operatorname{pr}_E \mathcal C_{33}^3(u)[\,\cdot,w]$，差绝对收敛，尾有正幂。对这一主项在 $|u|\ge1$ 以积分代格和。单位格逐格的差仍绝对收敛到常数，因为其梯度在半径 $h\ge1$ 处至多 $C h^{-4}(1+\log h)^c$，来自离散伸缩及单位环带的光滑性。截断自身微分只在半径同 $r$ 的区域出现，总代价至多 $C r^{-1}(1+\log r)^c$。固定近端格胞的差并入常数。用 (3) 将主积分化为 $\int_0^\infty\chi(e^u/r)e^{-uD}S e^{uD}du=J_\chi(\log r)$。再计 $L\dot M$ 等与 $r$ 无关的项即得 (6)。

## 单腿系数

把 (6) 代入[局部标记公式 (7)](rigidity-arc.md)，用 (5) 得

$$
                \dot C=C\Gamma-\Gamma C+C J_0(\tau).
$$

由 $C^{-1}\dot C=\int_0^\tau e^{-uD}\dot D e^{uD}\,du$，而 $\Gamma-e^{-\tau D}\Gamma e^{\tau D}=\int_0^\tau e^{-uD}[D,\Gamma]e^{uD}\,du$，得到

$$
                       \boxed{\ \dot D=[D,\Gamma]+S.\ }            \tag{7}
$$

积分算子 $X\mapsto\int_0^\tau e^{-uD}X e^{uD}\,du$ 的常数项为 $\tau\,1$，故可逆。式 (7) 是单腿公式。仅用普通二点伸缩时只能看到两条腿矩阵的和。

对 $H_{\rm lat}=B^k$、$r\asymp H_{\rm lat}^{\beta}$、$0<\beta<1$，记 $\epsilon=r/H_{\rm lat}$。再由 (5)–(7) 有

$$
            C^k P(r) C^{-k}+C^k\partial_t(C^{-k})
                     =\Gamma+J_\chi(\log\epsilon)+o(1).             \tag{8}
$$

确实 $C^k\partial_t(C^{-k})=-\int_{-k\tau}^0 e^{-uD}\dot D e^{uD}\,du$。其中交换子积分消去 $e^{k\tau D}\Gamma e^{-k\tau D}-\Gamma$，$S$ 的积分把 (6) 的上限平移到 $\log\epsilon$。共轭只损失固定次对数，故 (6) 的正幂余项仍趋零。
