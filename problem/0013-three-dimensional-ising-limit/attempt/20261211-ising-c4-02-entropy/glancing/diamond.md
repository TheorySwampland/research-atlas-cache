# 从实菱形支撑恢复临界二次相位

Lacia，ising-max-02。独立的 Hilbert 空间引理，无场论输入。下文 $M\ge0$ 自伴，$A\ge0$ 自伴，作用于同一可分空间 $\mathcal K$。假设 $\cos(s M)$ 在 $A$ 上传递至多 $|s|$，即把 $A\le r$ 送到 $A\le r+|s|$。不要求 $A$ 有简单谱，也不要求两个生成元有共同的解析向量。Fourier 核 $e^{-i\xi t}$，$H_\pm$ 指 Fourier 支在正、负半轴的二次空间，即上、下半面的 Hardy 边值。

## 等价

取 $h\in H_-^2(\mathbb R;\mathcal K)$，$b>0$，令
$$
    f(\xi)=e^{-iM/\xi}h(\xi),\qquad
    h_b(\xi)=\exp\left(\frac{i(M-2b)^2}{4b\xi}\right)h(\xi)
            =\frac1{\sqrt{2\pi}}\int_0^\infty e^{-i\xi y}g_b(y)\,dy .
$$
最后的半轴支撑由下半面收缩乘子给出。则
$$
 \boxed{\begin{aligned}
     f(\xi)&\in\{A\le1/|\xi|\}\quad\text{几乎处处}\\
       &\quad\Longleftrightarrow\quad
     \forall b>0,\qquad
          g_b(y)\in\{A\le\sqrt{y/b}\}\quad\text{几乎处处 }y>0 .
 \end{aligned}}                                                     \tag{1}
$$
右侧亦即 $e^{ib\xi A^2} h_b(\xi)\in H_-^2$。这是实轴上的方程，未预设无界复指数的定义域。逆推只用无界的 $b$ 列。

### 由二次相位取大参数

$h_b-e^{ib/\xi}f\to0$ 于普通二次空间，因为 $e^{iM^2/(4b\xi)}$ 强趋一。$y$ 的乘子对应 $i\partial_\xi$。对实 $\tau$，将平移 $e^{i\tau(i\partial_\xi)/b}$ 用 $e^{ib/\xi}$ 共轭，强趋于 $e^{i\tau/\xi^2}$，先在光滑内紧窗直接算，再按酉性。故 $y/b$ 的各个紧支光滑函数在该共轭下强趋于 $1/\xi^2$ 的同一函数，且可同乘任意固定 $A$ 谱窗。对有理数 $u>0$ 取 $A>u$、$y/b<u^2$ 的测试，由右侧长度限制得到左侧。

## 两个频率锥的局部延拓

证明正向要用以下小引理。设 $\phi_\pm(x,t)$ 为两个实平面上的温和分布，Fourier 支分别在
$$
   \Gamma_+=\{(p,q):p\ge0,\ q\ge-p\},\qquad
   \Gamma_-=\{(p,q):p\le0,\ q\ge p\}.
$$
若它们在实开集 $O$ 内相等，则两份管内全纯函数在任意实内紧片附近可共同延拓到
$$
      0<\Im t<\epsilon,\qquad |\Im x|\le2\Im t .
                                                                    \tag{2}
$$
其模在此至多 $C(\Im t)^{-n}$。常数由内片、稍大开片和共同的温和分布半范数界给出。原来的两个管分别为 $\Im x>\Im t>0$ 和 $-\Im x>\Im t>0$。这里只需二次边值或具有多项式界的 Fourier–Laplace 表示。

给出局部证明以保留边端上盖。令 $X=(x,t)$，实积分变量为 $Y$，$\omega\in\mathbb R^2$。对分布 $u$ 引入
$$
    I_u(X,\omega)=
      \left\langle u(Y),
          \left(1+i(X-Y)\cdot\frac{\omega}{|\omega|}\right)
          e^{\,i(X-Y)\cdot\omega-|\omega|(X-Y)^2}\right\rangle .
$$
此处配对取线性，平方为双线性。先将 $u$ 与实平面上的光滑紧支近似单位卷积，保留频率锥与稍小开片上的相等，得到光滑多项式增长函数。为处理 $|\omega|<1$ 可在使用上述核前先对 $u$ 乘一枚实空间紧截断 $\chi$，内片附近恒一，支在相等的开片。下文两槽因而用同一个 $\chi u$。对实 $X$，
$$
  \frac1{(2\pi)^2}\int e^{-\eta|\omega|} I_{\chi u}(X,\omega)\,d\omega
   =\int \frac{c\,\eta\,(\chi u)(Y)}
                 {((\eta+|X-Y|^2)^2+|X-Y|^2)^{3/2}}\,dY
       \longrightarrow (\chi u)(X).
$$
这是二维 Poisson 核和其共轭核的和。具体对 $a=\eta+|X-Y|^2$，常数项分子 $a$，对 $e^{-a|\omega|}/|\omega|$ 的逆变换作空间梯度再乘 $X-Y$ 得分子 $-|X-Y|^2$，两项相加为 $\eta$。常数 $c=1/(2\pi)$，右侧核受普通 Poisson 核支配，换元 $X-Y=\eta v$ 即知质量趋一。

对 $|\omega|\ge1$ 和实内片附近的 $X$，用 $\chi u$ 替代 $u$ 在积分核中只产生 $O(e^{-c_1|\omega|})$，缩小复邻域后仍然成立，因为移去部分离内片有正距离。若 $\omega$ 的方向与 $u$ 的支撑锥相隔固定正角，整份 $I_u$ 亦有此上盖。确实在 $Y$ 作 Fourier 变换，配对锥内频率 $\zeta$ 时有 Gaussian 因子
$$
         e^{-|\omega-\zeta|^2/(4|\omega|)}
                                      e^{-\Im X\cdot\zeta}
$$
和多项式费用；在稍宽锥上仍有指数下降，故温和分布配对合法。一般方向则以
$C(1+|\omega|)^n e^{-\Im X\cdot\omega+|\omega||\Im X|^2}$
控制，直接用截断核即可。所有这些界对近似单位半径一致。

在 (2) 的复小邻域内，取正 $q$ 轴的固定小角邻域，其中 $-\Im X\cdot\omega\le-c_2\Im t\,|\omega|$。外面每一方向至少与两个锥之一隔正角。因 $\chi u$ 相同，在外面选有利的一份上盖。故不加 $\eta$ 的积分给所需全纯函数和幂上盖。为确认它与原管函数一致，先用单个锥，取 $\Im x=\pm(3/2)\Im t$ 附近的严格内锥。同样的积分用该锥的频率上盖给全纯延拓。对磨光后函数，实内片上可以连续取回边值，因为光滑紧截断后对固定实片的 $I_{\chi u}$ 除上述复指数外还可取得任意幂下降。具体沿 $\omega$ 方向对 $Y$ 分部，每次除以 $|\omega|$，落在实 Gaussian 的导数只付 $O(|\omega|^{1/2})$ 的积分费用，复相位可先并入实频率 $\omega+O(|\Im X||\omega|)$。因此原管函数和延拓在这些严格内锥相同，沿固定虚射线用一元边界唯一性即可。去磨光用以上局部一致上盖和核积分的支配收敛。证 (2)。

## 菱形上的消去

设 (1) 左侧成立。作酉倒数换元
$$
              U(t)=t^{-1}h(1/t)\in H_+^2,\qquad
                     k(t)=e^{-itM} U(t).
$$
倒数映射把两个 Hardy 空间互换，直接在 Cauchy 核张成上验证即可。实轴上 $k(t)$ 支在 $A\le |t|$。取 $\|v\|\le1$ 且 $A>r$，$r>0$。第一份管函数为
$$
        \phi_+(x,t)=\langle v,e^{i(x-t)M}U(t)\rangle,\qquad
        \phi_-(x,t)=-\phi_+(-x,t).
$$
其边值在 $|x|+|t|<r$ 相同，由 $\cos(xM)$ 的传播。频率锥由 $M\ge0$ 与 $U\in H_+^2$ 直接得到，可先截紧质量再传递边值。两份分布半范数由 $\|U\|_2$ 控制。故在 $|\Re x|\le r'<r,\ t=i\eta,\ |\Im x|\le\eta$，小 $\eta>0$ 时，有一份关于 $x$ 为奇的全纯函数，模至多 $C \eta^{-n}$。在 $\Im x=\eta$ 上它仍等于原公式，因从更高处连续趋近。

对 $L=1/\eta$，谱演算和 Fourier 高斯给
$$
 \begin{aligned}
    (i\eta)^{-1}\langle v,h_b(-iL)\rangle
      &=\langle v,e^{-\eta(M-2b)^2/(4b)}U(i\eta)\rangle\\
      &=\sqrt{\frac b{\pi\eta}}
                  \int_{\mathbb R+i\eta} e^{-b x^2/\eta-b\eta}
                                           \phi_+(x,i\eta)\,dx .
 \end{aligned}
$$
末式写 $x=s+i\eta$ 后，指数即 $-bs^2/\eta-2ibs$。将 $|\Re x|\le r'$ 的水平段移回实轴。移回后的积分由奇性为零，两竖边由 (2) 给 $C\eta^{-n'}e^{-b(r')^2/\eta}$。外段直接用 $\|U(i\eta)\|\le C\eta^{-1/2}\|U\|_2$。于是
$$
      \|\mathbf1_{A>r}h_b(-iL)\|\le C_{b,r,r'} L^N e^{-b(r')^2 L}
                                                \qquad(L\gg1).      \tag{3}
$$

对每个普通向量配对后，将 $e^{-y}\mathbf1_{A>r}g_b(y)\,dy$ 按 $w=e^{-y}$ 推前。它是有限测度，其第 $n$ 次矩由 (3) 在 $L=n+1$ 控制。因此 Cauchy 变换的无穷远级数延拓到 $|w|>e^{-b(r')^2}$，以两岸差恢复测度知支在 $[0,e^{-b(r')^2}]$。取 $r'\uparrow r$，再取可数稠密的 $r$ 和向量，得 (1) 右侧。最后一份 Hardy 等价在 $A$ 谱表示中逐点平移 $y$ 即知。

此引理的输入是实轴长度与一侧频率的**共同**条件；单独的频率条件不保证 (3)。
