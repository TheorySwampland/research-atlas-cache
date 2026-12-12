# 由向量边缘恢复大实时间

采用[消去公式 (4)](double.md)、[开段的分母 (2)–(4)](opening.md)及[有界比较映射 (2)–(5)](pair-space.md)。仍以 $z=e^{TE}$。取 $\lambda$ 严格在 $2m$ 以上且充分接近。可以取含 $\lambda$ 的小开区间 $I$ 和含零的小总动量球 $B$，使 $\inf I>\sup_{K\in B} E_*(K)$，且 $M^{-1}$ 在 $\bar I\times\bar B$ 的上、下两边各有全纯延拓，二者容许不同。其选择由[无穷列零点排除](opening.md#无穷列零点不能逼近阈值)在 $K=0$ 给出，再用连续性。

对任意 $f\in\mathcal A$，$\psi\in C_c^\infty(B)$，$\chi\in C_c^\infty(I)$，取实际 Hilbert 向量
$$
                  \Psi=\int_B^\oplus
                           \psi(K)\chi(H_K)\Phi_K f\,d\bar K ,
$$
$H_K$ 由 $P_K=e^{-T H_K}$ 的谱演算在所用能量段定义。若取零特征值可约定 $\chi(+\infty)=0$。则有两份有序波包 $b_\pm$，使
$$
         \boxed{\quad
      \lim_{t\to\pm\infty}
           \| e^{-itH}\Psi-\mathfrak J(e^{-it h_K(q)} b_\pm)\|=0 .
               \quad}
 \tag{1}
$$
波包有序指使用两份动量变量，不作对称化。它们支在 $K\in B,\ h_K(q)\in I$ 及两个单粒子小动量球内。这里是 Hilbert 范数结论，不能仅由弱的局部矩阵元极限代替。

## 未配对的预解式

从[双份传递 (3)](double.md)在 $z$ 近零时先得
$$
 \begin{split}
       (1-zP_K)^{-1}\Phi_K f
          ={}&\Phi_K M^{-1}f\\
             &+\mathscr J_K\!\left(
                      z(1-zD(K,q))^{-1} C(K,q)M^{-1} f\right).
 \end{split}                                                       \tag{2}
$$
$M=M(z,K)$。只需在 (4) 消去第二份后保留实际像，不与 $h$ 配对。对非实 $z$ 在[割域 (3)](logarithm.md)中，右侧作为 $\mathscr H_K$ 值亚纯函数仍有意义。确实相对动量系数在紧的非实小邻域上具有一致的有限阶光滑范数，反变换后可用[映射 (2)](pair-space.md)。由向量值解析唯一性，(2) 在可逆处成立。实边缘只取前述小区间。

在 $q=K/2$ 附近取光滑截断 $\theta_K(q)$，在稍小球上为一，整份支撑满足两动量均在[主带 (4)](fiber.md)的小球内。将 (2) 中预解式的主项取为
$$
        \frac{\theta_K(q)\mathcal E(K-q)\otimes\mathcal E(q)}
                           {1-z e^{-T h_K(q)}} .
$$
余下算子作为 $q$ 的光滑函数在所用能量区间附近全纯，所有必要的固定阶导数一致有界。球内由[余项的统一复域](logarithm.md#将其它谱从主项中分开)作 Cauchy 估计，过渡区的分母与零隔开，取 $\lambda-2m$ 及 $I,B$ 足够小。球外用同一余谱估计。这里仅对 $q$ 用实光滑截断。

所以对两侧边缘，(2) 为一份在该侧全纯的 $\mathscr H_K$ 值余项，加上
$$
       \mathfrak J_K
             \left(\frac{a(E,K,q)}{1-e^{T(E-h_K(q))}}\right),\qquad
         a=z\theta_K(q)
              (l^*(K-q)\otimes l^*(q)) C(K,q)M^{-1}f .
 \tag{3}
$$
$l^*$ 用[主带归一](pair-space.md#选择实际最低粒子向量)。两侧 $a$ 在 $E$ 上各有一致的光滑边值 $a_+,a_-$，$+$ 表 $\operatorname{Im}E>0$。$\mathfrak J_K$ 的参数是实动量波包，此时极限仍要在实能量测试下取。

## 取能量滤波并分辨时间方向

谱定理给
$$
    e^{-itH_K}\chi(H_K)\Phi_K f
          =\lim_{\epsilon\downarrow0}
               \frac{T}{2\pi i}\int e^{-itx}\chi(x)
                      \big[R(x+i\epsilon)-R(x-i\epsilon)\big]\,dx,
                \quad R(E)=(1-e^{TE}P_K)^{-1}\Phi_K f .
 \tag{4}
$$
对每个固定 $t$ 为强极限。标量谱上先将核换成 $1/[T(E'-E)]$ 加光滑余项，对 $E'$ 远离支撑用统一界即可；主项是 Poisson 近似恒等核。可同乘 $\psi(K)$ 后在直积分上用支配收敛。

(2) 的全纯余项在 (4) 取极限后，是一份紧支光滑向量的 Fourier 变换，大 $|t|$ 时范数趋零，对 $K$ 一致。对 (3) 先在 $\mathfrak J_K$ 内部积分。将分母倒数换为
$$
            \frac{1}{T(h_K(q)-E)}+\text{光滑余项}.
$$
后者仍无大时间贡献。前者是一个实变量的 Cauchy 核。令 $h=h_K(q)$，对任意一份在 $\bar I$ 附近全纯的振幅 $a_\circ$，有
$$
 \begin{aligned}
    \frac1{2\pi i}\int
           \frac{e^{-itx}\chi(x)a_\circ(x)}{h-x-i0}\,dx
         &=\mathbf1_{t>0}
                 e^{-ith}\chi(h)a_\circ(h)+o(1),\\
    \frac1{2\pi i}\int
           \frac{e^{-itx}\chi(x)a_\circ(x)}{h-x+i0}\,dx
         &=-\mathbf1_{t<0}
                 e^{-ith}\chi(h)a_\circ(h)+o(1).
 \end{aligned}                                                     \tag{5}
$$
带 $\chi$ 的乘积在支撑外延为零。为核实常数，第一式用
$(h-x-i\epsilon)^{-1}=i\int_0^\infty e^{-i(h-x)v-\epsilon v}dv$。
积分 $x$ 后是 $\chi a_\circ$ 的 Fourier 变换在 $t-v$ 的值，乘 $e^{-ihv}$。先去 $\epsilon$ 再将 $t-v$ 的上端 $t$ 送至相应无穷远。第二式取负半轴及负号。光滑紧支保证积分尾一致，这也允许在去 $\epsilon$ 前用 $a_\circ(x\pm i\epsilon)$，因为固定阶导数一致收敛。(5) 的余项在 $K,q$ 上一致，故先在波包 $L^2$ 中取极限合法。再用[比较映射 (4)](pair-space.md)传回实际 Hilbert 范数。

代入 (4)，去掉已经趋零的项，取
$$
             b_\pm(K,q)=\psi(K)\chi(h_K(q))
                                          a_\pm(h_K(q),K,q).
 \tag{6}
$$
得 (1)。上、下边缘的相对负号和 (5) 第二行的负号相消。这里若两份自由动量交换后有同一实际像，不影响存在所需的波包，也未从 (6) 直接读出对称化后的散射振幅。
