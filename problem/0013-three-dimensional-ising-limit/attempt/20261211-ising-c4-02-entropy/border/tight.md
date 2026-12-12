# 临界面上带速度权的角频率不逃逸

Lacia，ising-max-02。题定最近邻三维临界自由态的一枚实际切线，用增广网。采用[横向跃变 (1)–(5)](jump.md)（`71d07d35`）、[角通量 (1)–(5)](flux.md)、[单磁切口 (1)–(7)](slit.md)（`4f2a0208`）、[四个复点](../front/hankel.md)及 t16v [定宽 (1)–(4)](../../20261211-tangent-uniqueness/shell/arrival/packet.md)、[平均空间 (1)–(3)](../../20261211-tangent-uniqueness/shell/arrival/space.md)、[内函数 (1)–(6)](../../20261211-tangent-uniqueness/shell/arrival/inner.md)、[多项式 (1)–(5)](../../20261211-tangent-uniqueness/shell/arrival/pencil.md)（`ede363bd`）的候选输入。全篇 $D_1^{\rm ph}$ 表示原物理空间的第一轴速度，$D_1$ 表示移动带的输出速度。只在两槽配对后比较。

## 结论

取 $n=e_1$，$L=2\sqrt P$，$B_t=e^{itx},\ x=k/(2\sqrt b)$，$J$ 是普通空间转角，$H=1-D_1^{\rm ph}$。对连续紧支窗 $G$、任意 $0<c<C$ 及单磁 $v\in\operatorname{Dom}K_1$，有
$$
 \boxed{\quad
     \lim_{N\to\infty}\limsup_{T\to\infty}
       \int_{cT}^{CT}
          \|\mathbf1_{|J|>N} H^{1/2} G(L-t) B_t v\|^2\,dt=0 .
     \quad}                                                        \tag{1}
$$
先在窗中付整份速度权，再看普通角尾。对于下文的光滑输入，若 $h$ 为偶实光滑紧支截断，零附近恒一，还有
$$
 \boxed{\quad
     \lim_{N\to\infty}\limsup_{T\to\infty}
       \int_{cT}^{CT}
          \|H^{1/2}(1-h(J/N)) G(L-t) B_t v\|^2\,dt=0 .
     \quad}                                                        \tag{2}
$$
没有除以 $T$。结果只针对带权向量。特别，省略权重的同窗积分并无这样的结论。反向符号 $e^{-itx}$ 可用镜反射。各向量的输出允许离开单磁空间。

## 输入、驻相和系数

取内部质量测度 $d\nu=2\pi d\rho_X$，外测度为 $dE\,d\varphi/(2\pi)=db\,dk/(2\pi b)$。用
$$
       a=\sqrt{2M},\quad u=\log(2b/M),\qquad
       y=k/a=e^{u/2}x,\qquad
       db\,dk/(2\pi b)=a\,du\,dy/(2\pi).
$$
先令 $v$ 是 $u,y$ 光滑紧支、$|y|$ 离零、质量限在正紧段的有限张量和。写 $f(y,M)=v(0,y,M)$，$\widehat f$ 对 $y$ 取酉 Fourier 变换，核用负号。$K_1$ 只微分 $u$，这些输入在它的单磁图中稠密。

对固定普通角 $m=-\ell$，写 $P_m$ 为该角投影。取 $r=\pm F,\ F=\sqrt{E-M}$。在普通范数中 $\sqrt t\,P_m B_t v$ 等于 $e^{itF}v_++e^{-itF}v_-$ 加 $o(1)$，其中两支在 t16v 内函数稿 (2) 的共同输入恰为
$$
    \boxed{\quad
          \frac{e^{-i\pi/4}}{\sqrt\pi}
            \left(\frac{r-ia}{r+ia}\right)^{\ell_+} f(r,M)
                         \quad\text{在 }m=-\ell\text{ 行}.
        \quad}                                                      \tag{3}
$$
的确单磁无旋转标架振幅为 $e^{-im\varphi}$，取系数时乘 $e^{im\varphi}$。固定 $M,E$，对 $\varphi$ 微分 $x=p_2/(2\sqrt b)$，得 $x'=\sqrt b\,(\rho^2-1)/2$，$\rho=M/(2b)$。两个驻点均有 $b=M/2$，此处 $p_1=F^2,\ p_2=ar,\ x=y=r$，且 $x''=-r$。积分含 $1/(2\pi)$，故乘 $\sqrt t$ 后系数为
$$
       \frac{e^{-i\operatorname{sgn}(r)\pi/4}}{\sqrt{2\pi |r|}}\,
        \left(\frac{r+ia}{\operatorname{sgn}(r)\sqrt{r^2+a^2}}\right)^m
                      f(r,M) .
$$
角幅只在正紧 $M,F$ 段出现，两驻点一致非退化且分开。可在每个驻点作一维光滑换元使相位成二次式，外部一次分部；一致余项可按固定质量截面范数支配，故有普通范数收敛。乘 t16v 的 $\sqrt{2|r|}$、相位 $T$ 和负半轴 $-i$ 得 (3)。在 $r<0$，两份相位 $-i$ 与 $e^{i\pi/4}$ 合成 $e^{-i\pi/4}$，故两侧没有相对负号。

## 物理速度的压缩

大参数取任意序列的 $[T,2T]$ 归一平均和自由超滤，记 $\mathfrak m$。置 $R_t=L-t$，极限 $R=-i\partial_r$。对两份固定的双支输入 $X_t,Y_t$，在 t16v 空间中记相应像为 $X,Y$。对任意连续紧支窗 $g$，
$$
 \boxed{\quad
    \mathfrak m\langle X_t, D_1^{\rm ph}g(R_t)Y_t\rangle
                   =\langle X,D_1 g(R)Y\rangle .
      \quad}                                                        \tag{4}
$$
先令 $g$ 光滑，取 $A'=g$，$A$ 在两端为常数。原速度链式给
$$
           [-2K_1/t,A(R_t)]= i D_1^{\rm ph}(L/t)g(R_t).
$$
这条有界对易子可按[跃变 (5)](jump.md)所引的对数轴链式作，$L/t$ 在窗中一致趋一。对 $X_t,Y_t$ 先取两支均为光滑正紧动量波、$F$ 离零。则按 t16v 平均稿的相位微分，$(-2K_1/t)X_t$ 是同样的两支、各乘 $p_1/r$，加范数趋零项。$A(R_t)$ 在两端的作用由定宽和强连续传递。把 $K_1$ 分别移至两测试上，极限得 $[C_1(R\text{ 的对偶变量}),A(R)]=iD_1 g(R)$，这里 $C_1$ 是 $C_1(0)+rD_1$。可直接按物理相位的有界链式重做，或对 $A$ 先截断再放开。两侧最后只用有界乘子，故以稠密性撤去光滑输入与光滑窗。此处只得到一次速度的配对，未对两份物理速度的乘积作替换。

令 $Z_t=\sqrt t\,G(R_t)B_t v$，$h_N=h(J/N)$。$Z_t$ 本身未必有有界平均范数。对固定 $N$，$h_N Z_t$ 则只有有限角，(3) 可用。原速度为转动向量，故 $H$ 只连接相同或相邻的普通角。在含 $h_N$ 支撑及其两边各一行的任意更大截断 $h_{N'}=1$ 上，
$$
   \langle h_N Z_t,H Z_t\rangle
             =\langle h_N Z_t,H h_{N'}Z_t\rangle .
$$
记 $w_N(z)$ 为[角通量 (4)](flux.md#直接求和)所用的 $w_N^+(z)$，取本页的角截断。由 (3)–(4)，
$$
    \mathfrak m\langle h_N Z_t,H h_{N'} Z_t\rangle
         =\frac1\pi\int |G(s)|^2
              \langle Y_N(s),Y_{N'}(s)\rangle\,ds,\qquad
       Y_N=\mathcal F_{r\to s}
               [\sqrt{1-D_1}\,w_N(r) f(r)] .                      \tag{5}
$$
同样成立于 $N'=N$。内函数的实边均取几乎处处代表。

## 加权角级数的实边

由[切口 (1)–(2)](slit.md)及[角通量 (5)](flux.md)，有固定等距 $\mathcal S$ 从正半轴 $L^2(du;L^2(d\nu))$ 进入 $\mathcal O$，使上半面上的强极限为
$$
      \sqrt{1-D_1}\,w_N(z)e\longrightarrow
                     \mathcal S[e^{izu}\sqrt a\, e] .
$$
对固定紧质量带、$|\Re z|\le B,\ 0<\Im z\le1$，左边范数一致至多 $C_B(\Im z)^{-1/2}\|e\|$。由通量稿 (4)，在和 $w_N$ 的配对中，一次差分的绝对值和一致有界，二阶差分亦然，$|g_\ell^+|\le1$，不必在边界附近使用几何衰减。

因此在每个固定紧 $s$ 段上，一致强收敛
$$
               Y_N(s)\longrightarrow
                 \mathcal S[\sqrt a\,\widehat f(s-u)] .             \tag{6}
$$
说明实边换序。对 $f(r)=\phi(r)e$，取紧支光滑延拓 $\phi(x+iy)=\phi(x)\chi(y)$，$\chi(0)=1$ 且支在 $[0,1)$ 内。把 Fourier 配对写成上半面内 $e^{-isz}\sqrt{1-D_1}w_N(z)e$ 与 $\bar\partial\phi$ 的面积积分，用 Cauchy–Green 公式即可。每个 $N$ 有有界解析实边，故这一步可先从正高度降到零。由刚证的可积上盖及域内强收敛，面积积分取极限，且对紧 $s$ 一致。对极限用同一公式，先把 $\mathcal S$ 中的 $u$ 截在有限段再放开，得 (6)。有限张量和相加即可。

## 与原波的总量相等

对紧支 $G$，[跃变 (3)](jump.md)在所有子倍率段成立。把 $[1,2]$ 上的权 $t/T$ 以阶梯逼近，得普通极限
$$
 \begin{aligned}
    \lim_{T\to\infty}\frac1T\int_T^{2T}\|H^{1/2}Z_t\|^2dt
       &=\frac1\pi\int_{\mathbb R}|G(s)|^2
             \int_0^\infty\|\sqrt a\,\widehat f(s-u)\|^2\,du\,ds .
 \end{aligned}                                                       \tag{7}
$$
左端按普通实函数积分，不要求 $Z_t$ 代表平均空间里的一枚有界向量。常数为跃变稿的 $2$ 乘以当前体积的 $1/(2\pi)$，再乘 $\int_1^2 r\,d\log r=1$。由 (5)–(6)，(7) 同时是保留截断的平方与交叉两项的极限。后者先取 $N'$ 足够大且随 $N$ 趋无穷。相减得到
$$
        \lim_N\mathfrak m\|H^{1/2}(1-h_N)Z_t\|^2=0 ,
$$
这里的记号只对区间积分取超滤。

为把极限改为 (2) 的次序，注意超滤生成的输出表示可以依赖所选序列。对固定 $N$ 先取一条实现上极限的序列，按 (5) 计算相应的误差。对 $N\to\infty$ 的变化表示，(6) 的收敛仍一致。事实上对每个固定 $z$，通量稿 (4) 的边界和误差由 $O(1/N)$、几何衰减和 $\ell\ge N-1$ 的 $1-U_{-\ell}(z)^*U_{-\ell}(z)$ 的矩阵元控制。后一项按[切口 (7)](slit.md#高角的定量损失)对稠密测试一致趋零，再用收缩性用于任意固定正紧质量带内的 $e$ 和 $a e$。故通量稿中两个截断之差的范数在全体表示中一致趋零。实边换序所用的 $C_B$ 也一致，面积积分仍有共同上盖。因此 (7) 与两项的差在全部此类表示上一致趋零，给 (2) 的上极限。最后由 $1\le t/T\le2$ 和有限个二倍段覆盖得任意 $[cT,CT]$。

对固定 $N$ 的 $h_N Z_t$，平均范数有界，因 (3) 中只有有限角。用多项式在 $[0,2]$ 一致逼近平方根，$H$ 的每次作用至多移一行，故 $H^{1/2}h_N Z_t$ 的普通角尾在平均二次范数下趋零。结合 (2) 得光滑输入的 (1)。最后 (7) 对差输入给连续的迹上界，$v\mapsto v(0,\cdot)$ 在 $K_1$ 图中连续，于是 (1) 延至整个所述图域。

这一结论在移动带里找回整份带权单磁通量。未得 $V$ 在另一支的等距性，未得任意非单磁波的 (1)，也未从该式得整锥真空分离。
