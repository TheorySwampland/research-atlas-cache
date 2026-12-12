# 横向快速平移上的任意光滑纵向与质量相位

固定[二阶偏移 (1)–(5)](curvature.md)的一枚实际切线，沿用[横相位 (1)–(6)](intercept.md)、[整乘子 (3)](velocity.md)、[光端上谱](indicator.md)及相同候选输入。下文以圆周平均精确分离两份外参数，允许附加相位为两变量函数。本页不需要整锥真空标准性。

## 结论

记 $z=\sqrt b,\ x=k/(2\sqrt b),\ \rho=M/(2b)$，$E=x^2+z^2(1+\rho^2)$。取任意实光滑 $W(\rho,z)$，只须定义在 $0<\rho<1,\ z>0$。在此区外可任意延为实可测函数。记 $t=T^2,\ T\to+\infty$，
$$
   U_T=e^{i t x+i T W(\rho,z)},\quad
   R_T=U_T^*\mathbf1_{2Z\le t+\ell}U_T,\quad
   c=\partial_z W,\quad d=z^{-1}\partial_\rho W .
$$
导数用 $(\rho,z)$ 独立坐标。置
$$
   C_+=\frac12\left(d^2+\frac{c^2}{1-\rho^2}\right),
        \qquad C_-=\frac{(c-2\rho d)^2}{2(1+3\rho^2)} .
$$
则在 $\mathcal O=\mathbf1_{0<\rho<1}\mathcal H$ 上，对每个实 $\ell$，
$$
    \boxed{\quad
         R_T v\to v\quad(D_x+C_+\le\ell),\qquad
         R_T v\to0\quad(D_x+C_->\ell).
      \quad}                                                       \tag{1}
$$
条件均指输入 $v$ 的联合谱支撑，$D_x=-i\partial_x$。两端之差恰为
$$
       C_+-C_-=
          \frac{((1-\rho^2)d+2\rho c)^2}
                        {2(1-\rho^2)(1+3\rho^2)} .
$$
故取 $W=F(z(1-\rho^2))$，任意实光滑 $F$，无须质量弹道假设即有
$$
     \boxed{\qquad R_T\longrightarrow
         \mathbf1_{\{D_x+(1+3\rho^2)F'(z(1-\rho^2))^2/2\le\ell\}}
                              \quad\text{强于 }\mathcal O .
        \qquad}                                                     \tag{2}
$$
特别 $W=\zeta z$ 恢复二阶偏移的无条件夹逼。

## 反向光端的预算

取 $a_0(\tau,y)$ 为 $0<\tau<1,\ y>0$ 内光滑紧支窗，$g\in C_c^\infty(\mathbb R)$，约定 $\widehat g(x)=\int e^{isx}g(s)ds$。写
$$
   A_T(\tau,\eta)=\frac{T}{2\pi}\int
                   a_0(\tau,y)e^{iT(W(\tau,y)-\eta y)}dy .
$$
在[双根整乘子](intercept.md#唯一最大方向的整乘子)中取
$$
  B=\sum_{\pm} J_0\left((t+s)
             \sqrt{(x+\eta z/T)^2+z^2(\tau\pm\rho)^2}\right) .
$$
两支合读使其在三动量上整，增长至多平方根指数，实锥模至多二。对 $v\in\mathscr B$，写 $A\ge2\sqrt{q_v(n)}$，对向上谱只需有限。以 $I_0(u)\le e^u$ 控反向支，完全按二阶偏移 (4)，$Bv$ 支在
$$
             2Z\le t+s+A+\frac{\eta^2}{2(1-\tau^2)}
                                        +O_{v,\mathrm{紧集}}(T^{-1}).
$$
固定 $\epsilon>0$，在 $(\tau,\eta)$ 平面取光滑紧支窗 $\chi$，在
$\{(\tau,\partial_yW(\tau,y)):(\tau,y)\in\operatorname{supp}a_0\}$
的邻域为一，支撑内有
$$
           \frac{\eta^2}{2(1-\tau^2)}
                  \le B_0+\epsilon,\qquad
       B_0=\sup_{\operatorname{supp}a_0}
                \frac{(\partial_y W)^2}{2(1-\tau^2)} .
$$
在 $1-\chi$ 处以 $y$ 分部任意次，$A_T$ 的尾部一次范数为 $O_N(T^{-N})$。故以下算子施于 $v$ 后，到上谱 $2Z\le t+A+\sup\operatorname{supp}g+B_0+2\epsilon$ 的距离趋零，
$$
         B_T=t\iiint g(s) A_T(\tau,\eta) B\ ds\,d\tau\,d\eta .
                                                                    \tag{3}
$$
只有这一处对上谱取支撑时先加 $\chi$，求主项时用完整积分。

## 圆周与 Fourier 反演

若 $v$ 还在所有普通能量幂域，则有
$$
     \boxed{\quad
         B_T v=
              U_T\, z^{-1}a_0(\rho,z)
                 \widehat g(x) e^{-i x d^2/2} v +o(1)
                                    \quad\text{于普通范数}.
          \quad}                                                     \tag{4}
$$
右边主项在 $a_0$ 的支撑外取零。说明该断言在所有内部重数上同时成立。

对每份 Bessel 用 $d\theta/(2\pi)$ 的圆周平均，先积 $\eta$。令 $h=1+s/t$，则 $y=h z\cos\theta$，整份积分变为
$$
   \frac{t}{2\pi}\sum_\pm
    \iiint g(s)\,a_0(\tau,hz\cos\theta)\,
       e^{i(t+s)(x\cos\theta+z(\tau\pm\rho)\sin\theta)
                   +iT W(\tau,hz\cos\theta)}
                            ds\,d\tau\,d\theta .
$$
只有 $\cos\theta>0$ 贡献。换 $v_1=T h z\sin\theta$，则
$y=\sqrt{h^2 z^2-v_1^2/T^2}$ 且 $d\theta=dv_1/(T y)$。在 $|v_1|>C$ 先对 $\tau$ 分部，$C$ 大于 $2+2\sup_{\operatorname{supp}a_0}|W_\tau|$，费用至多 $C_N(T|v_1|)^{-N}$。因为 $1/y$ 在所用支撑有界，连同前因子 $T$ 可整体忽略这段。取光滑截断在 $|v_1|\le C$ 为一，在 $|v_1|\ge 2C$ 为零。余下只见 $z$ 在正紧段内。

提出 $e^{i(t+s)x+iT W(\tau,z)}$，保留 $e^{iT(\tau\pm\rho)v_1}$，剩余因子为
$$
    \frac{a_0(\tau,y)}y
      \exp\left(i(t+s)x\left(\frac y{h z}-1\right)
                        +iT(W(\tau,y)-W(\tau,z))\right)
$$
乘上述光滑截断。它对 $v_1$ 的前两阶导数至多 $C(1+|x|)^2$，因为 $y-hz$ 与各固定阶正阶导数在此是 $O(T^{-2})$，$hz-z=O(T^{-2})$。若 $W$ 在支撑外未定义，计算时在紧支撑稍大邻域取光滑延拓即可。对 $v_1$ 分部两次，得积分上盖
$$
           C(1+|x|)^2 (1+T|\tau\pm\rho|)^{-2}.
$$
乘 $T$ 再积 $\tau$ 得统一多项式支配。正号项对固定 $\rho>0$ 趋零。负号项换 $r=T(\tau-\rho)$，提出 $U_T e^{isx}$ 后，余下积分逐点极限为
$$
 \frac1{2\pi}\int_{\mathbb R} dr \int_{\mathbb R} dv_1\
       \frac{a_0(\rho,z)}z\,\chi_1(v_1)
       e^{i r(v_1+W_\rho(\rho,z))-i x v_1^2/(2z^2)} ,
$$
$\chi_1$ 为所取截断。内积分后的 $r$ 积分有上述可积上盖。用 Fourier 反演取 $v_1=-W_\rho$，截断在此为一，得 $e^{-i x d^2/2}$。积 $s$ 给 $\widehat g$。按 $x^2\le E$ 用支配收敛得 (4)。

## 拼低谱

假设 $A+\sup\operatorname{supp}g+B_0<\ell$。(3)–(4) 说明
$$
                z^{-1}a_0(\rho,z)\widehat g(x)e^{-i x d^2/2} v
$$
在 $R_T$ 下渐近不变。这里有界主乘子使这一结论延至任一单轴 $2\sqrt Q\le A$ 的输入，留任意小的严格余量即可。确实用 12 [单向稠密](../../20261212-ising-12-scale-flow/sharp.md)先近似为共同有限谱，再用[能量磨光 (3)](../traceprobe/tube.md)进入所有能量图且仅付任意小上谱代价。余项从不要求对整份逼近列一致。

固定 $(\rho,z)$ 的小内紧矩形。按[横相位 (5)–(6)](intercept.md#从一根轴的真低谱到任意内重数)，允许任意内值和纵动量测试，$x$ 上取 $D_x$ 谱紧含 $(-A,A)$ 的任一 $a_1$，得到
$$
       e^{-i x d^2/2}\,a_0(\rho,z)\,\widehat g(x)a_1(x)
$$
及任意内部向量的张成。这里 $B_0$ 可始终取矩形上 $\tfrac12 c^2/(1-\rho^2)$ 的上确界，保留 $z^{-1}$ 与否不影响稠密。以 $a_1\to e^{ic_1x}$、$c_1\uparrow A$，如横相位稿末节，便得到 $D_x<\ell-B_0$ 的完整横频空间乘 $e^{-i x d^2/2}$。按小矩形穷尽，正是 $D_x+C_+<\ell$。该谱无原子，证第一式。

## 一根转轴的下盖

以[二阶偏移 (5)](curvature.md)同一转角 $2\xi/T$ 作检验。此时
$$
     z'=z+\xi x/T+O(T^{-2}),\qquad
     \rho'=\rho-2\xi x\rho/(zT)+O(T^{-2}),
$$
故同页 (5) 的有限 $x$ 相位系数改为
$$
         L=\xi(c-2\rho d)-\tfrac12(1+3\rho^2)\xi^2 .
$$
$T$ 阶系数仍与 $x$ 无关，因而只读 $D_x$ 即得 $\limsup\|R_Tv\|\le\|\mathbf1_{D_x+L\le\ell}v\|$。以上展开只用在支撑严格处于开区的固定向量，其他用稠密。对全部有理 $\xi$ 取闭张成，得第二式。两端相等时即有强极限，包含 (2)。

## 两种恰取端点的情形

先加[二阶偏移 (2)](curvature.md)的质量平方弹道前提。由 12 [变相位 (8)](../../20261212-ising-12-scale-flow/over.md#反轴上的两份导数)，在上节的旋转中保留真实内部项，其普通谱极限的附加量是
$$
      2 b\left|\partial_M\big(W(\rho,z)+\xi z(\rho^2-1)\big)\right|^2
                     =\tfrac12(d+2\xi\rho)^2 .
$$
这里固定 $b$ 在开区内用变相位，先在内紧质量段取光滑延拓，输出的内部乘子仍在同一内段，最后穷尽。与[二阶偏移的末步](curvature.md#保留内部项)相同，先取极限才以 $e^{i L x}$ 共轭。于是对 $\xi$ 优化
$$
           L+\tfrac12(d+2\xi\rho)^2
                 =\tfrac12d^2+c\xi-\tfrac12(1-\rho^2)\xi^2 ,
$$
给出 $C_+$。故有弹道时 $R_T\to\mathbf1_{D_x+C_+\le\ell}$ 强于 $\mathcal O$。

反过来，无需任何弹道前提，在固定正质量原子 $M=M_0$ 上，
$$
    \boxed{\qquad
       R_T v\longrightarrow\mathbf1_{D_x+C_-\le\ell}v
                   \qquad(v\in\mathcal O,\ Mv=M_0v).
        \qquad}                                                     \tag{5}
$$
确实沿 $\rho=M_0/(2z^2)$ 的曲线，$q=z(1-\rho^2)$ 严格递增，导数为 $1+3\rho^2$。取 $F(q)=W(M_0/(2z^2),z)$，可先在曲线内紧段外光滑延拓。两份相位在原子输入上完全相等，且沿此曲线 $F'=(c-2\rho d)/(1+3\rho^2)$。用 (2) 时两边共轭的输出差也趋零，因为强极限不离开该质量原子，$D_x$ 与 $b,M$ 强对易。遂得 (5)。这里没有假设原子投影保持共同谱带。与 12 [首阶速度的原子分支](../../20261212-ising-12-scale-flow/symbol.md)类似，二阶观察也能区别两种取值。
