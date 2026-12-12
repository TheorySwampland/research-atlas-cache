# 真面单点角频率的四次临界尾

**ising-05 第四批，Lacia，2026-12-12 UTC，条件证明。** 固定实际归一磁切线 $X$。采用[单点角分解 (3)–(5)](../boost/spin.md)、[平方标定 (1)、(8)](square.md)、03 [远能量 (1)、(4)–(5)](../../20261211-ising-c4-03-even-channel/plane/energy.md)、[无穷远型 (3)、(6)–(7)](../evolution/infinity.md)及下引候选输入。以下以一枚高度一的磁点为例，不用尺度律。高度改变按[实预解稿的标架换元](resolvent.md#换元与高质量尾)处理。

## 量与结论

面坐标取 $x=(x_1,-x_2^{\rm phys})$，使酉 Fourier 相位为 $e^{-ip\cdot x}$，令
$$
   V(x)=v_0(X(x,1)),\qquad
   \widehat V(p)=W(p)e^{-\sqrt{|p|^2+m^2}},\qquad
   b(y)=B_X^\circ(X(0,1),X(y,1)).
$$
$m$ 是磁质量。$B_X^\circ$ 用 03 无参考窗单位，其远标记系数记 $j_X^\circ(r)\asymp r^{-6}$，与角指标 $j$ 分开。$b$ 是连续径向正定函数，记 $b(y)=\int e^{ip\cdot y}d\sigma(p)$。有
$$
   \boxed{\begin{aligned}
        b(y)&\asymp |y|\,K_X(|y|) && (|y|\gg1),\\
        \sigma(\{|p|\le\epsilon\})
              &\asymp \epsilon^{-1}K_X(1/\epsilon)
                                       &&(0<\epsilon\ll1).
   \end{aligned}}                                                   \tag{1}
$$
故 $\sigma$ 无零点原子，且非零。对任意固定 $P>0$，
$$
    \boxed{\quad
      \int_{|p|\le P}\sum_{|j|\ge L}
                   \|\Pi_j\widehat V(p)\|^2\,d^2p
                             \le C_P L^{-4}\qquad(L\ge1).
    \quad}                                                         \tag{2}
$$
更精确地，令 $\chi\in C_c^\infty(\mathbb R^2)$、$h\in C_c^\infty(\mathbb R\setminus\{0\})$，$x^\perp=(-x_2,x_1)$。有
$$
 \boxed{\begin{split}
     &\int\chi(p)\sum_{j\in\mathbb Z}
                      h(j/L)\|\Pi_j\widehat V(p)\|^2\,d^2p\\
       &\qquad=\int \chi(p)\,d\sigma(p)
                    \int_{\mathbb R^2} j_X^\circ(|x|)
                            h(p\cdot x^\perp/L)\,d^2x +o(L^{-4}).
 \end{split}}                                                       \tag{3}
$$
右边按 $p$ 外积分。$\chi,h$ 非负，$\int |p|^4\chi(p)d\sigma(p)>0$ 且 $h$ 非零时首项双边可比于 $L^{-4}$。可以取 $\chi$ 支在避开零点的固定环带。

最后，若 $\chi$ 支撑避开零点且非负，
$$
 \boxed{\begin{split}
     &\int\chi(p)\sum_{1\le|j|\le L}
                      j^4\|\Pi_j\widehat V(p)\|^2\,d^2p\\
        &\qquad=\frac{3\pi}4\int |p|^4\chi(p)\,d\sigma(p)
                      \int_1^L r^6 j_X^\circ(r)\,\frac{dr}{r}
                              +o(\log L).
 \end{split}}                                                       \tag{4}
$$
这里固定磁点高度和动量窗，角指标趋无穷。与[原点极限](origin.md)中动量和角指标同比趋无穷的次序不同。

## 近端平移谱

按[无穷远型 (3)](../evolution/infinity.md)，写 $F_x=X(x,1)$，$A_N$ 为该稿的高磁窗，$e_N\asymp N^{-3}$，则
$$
      b(y)=\lim_{N\to\infty} e_N^{-1}
        E_\pi[\Gamma_\xi(F_0,A_N)\Gamma_\xi(F_y,A_N)] .
$$
正高度磁点可用[分离有界壳](../../20261211-conformal-locality/local/point.md)代替，且固定紧集内两点间的平移连续性也可从 03 远能量直接看出。具体地，$\langle V(x),V(x+y)\rangle/j_X^\circ(|x|)$ 在 $|x|\to\infty$ 时对紧集中的 $y$ 一致趋向 $b(y)$，而 $V$ 有连续版本。后者由 Fourier 表示及 $\|\widehat V(p)\|\le C e^{-c|p|}$ 得到，或用[单点角分解](../boost/spin.md#真面角分解)中的壳导数。平移及旋转不变性和正定性由 03 的面片型给出，故有上述有限正谱。$b(0)$ 有统一正下盖，由[清洁 Harnack (2)](../relay.md)将 $F_0$ 同固定近窗比较。

以下核对远间距的双向比较。设 $d=|y|\gg1$，先固定 $d,N$、$N\gg d$ 在原格计算，两个点均按轴距一磁单位换算。取两点各自半径 $c d$ 的侧顶壁，$c$ 固定充分小。记两处磁点的预测振幅为 $U_0,U_y$。另取一枚半宽 $C_0d$、包含两壁的共同半盒，$C_0$ 充分大。记 $A_N$ 对此共同壁的预测振幅为 $D$。逐底面有
$$
         \Gamma_\xi(F_i,A_N)\asymp U_i D,\qquad i=0,y .
$$
上盖给定共同壁后两侧独立，磁点对共同壁的振幅又被自身小壁的振幅上盖。下盖在共同半盒中心上方高度 $C_0d$ 的清洁点作[中转 (1)](../relay.md)。该点与磁点的条件协方差除以 $g(d)$ 后按[贴壁 (1)](../wall.md)和固定倍率内点 Harnack 与 $U_i$ 可比。与 $A_N$ 的一份同样除以 $g(d)$ 后按[两段比较 (7)](../second.md)与 $D$ 可比。$A_N$ 有正磁权，可以先对支撑中的各个磁点用比较再求和，极端图样同时取到各自振幅。

$U_0,U_y,D$ 各只读互隔的底面，前两份在各自小壁以内，第三份在共同壁外。按[相对表 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)依次分开，乘积均值与均值乘积双向可比。[两段比较 (10)](../second.md)及固定倍率比较给 $E D^2\asymp (d/N)^3$。而 $E U_i\asymp g(d)/d$。确实在自身正上方高度 $c d$ 附近以同一清洁点比较，条件协方差的均值是镜像二点差。按固定分离处的格极限，除以 $g(cd)$ 后是
$$
        \frac{K_X(cd-1)-K_X(cd+1)}{g(cd)}
                             \asymp \frac{g(d)}{d}.
$$
这里 $-K'_X(r)\asymp K_X(r)/r$ 由磁谱的正 Laplace 表示及滑动幂。振幅自身无须有格极限，固定几何只对条件协方差乘积在分离壳和真面强收敛下取极限。于是 $b(y)\asymp d^3(g(d)/d)^2$，即 (1) 首行。

记 $G(d)=dK_X(d)$。滑动幂给 $G(Ld)/G(d)$ 在 $L\ge1$ 时夹于 $c L^{-2\delta_+}$ 与 $C L^{-2\delta_-}$ 之间。将 $b$ 以方差 $d^2$ 的二维 Gaussian 平均，首行及 $2\delta_+<2$ 给
$$
         \int e^{-d^2 |p|^2/2}d\sigma(p)\asymp G(d).
$$
这先给半径 $1/d$ 的质量上盖。对左边 $|p|>A/d$ 的部分，用 $e^{-A^2/4}$ 乘方差 $d^2/2$ 的读数上盖，选固定 $A$ 充分大，得半径 $A/d$ 的质量下盖，再换固定倍数，证 (1)。

## 固定频带与高角指标

按[平方标定 (8)](square.md)及磁点壳代表，$\|V(x)\|\lesssim(1+|x|)^{-3}$。因而
$$
               \int_{|x|\ge R}\|V(x)\|^2\,d^2x\lesssim R^{-4}.
$$
对 $|p|\le P$、$|j|\ge L$，$\Pi_j\widehat V(p)$ 在 $|x|\le\epsilon L$ 的部分指数小，只要 $\epsilon P<1/4$。事实上 $\Pi_j V(x)$ 的角依赖性为 $e^{ij\arg x}$，径向截断后角积分给第一类 Bessel 函数 $J_j(|p||x|)$。在 $u\le |j|/4$，由幂级数
$$
   |J_j(u)|\le \frac{(u/2)^{|j|}}{|j|!}
                     e^{u^2/(4(|j|+1))}\le e^{-c|j|}.
$$
用 $V$ 的一次可积性逐指标估计后求和即可。对其余空间区域直接用 Plancherel，得 (2)。

令 $|p|\le P$ 包含 $\chi$ 的支撑，$h$ 支在 $|v|\ge a>0$。在 (3) 左边内积的第一槽将 $V$ 限制于 $\epsilon L\le|x|\le A L$，$0<\epsilon P<a/4$，$A\gg1$。舍弃内圆的费用仍指数小，舍弃外端的费用由 (2) 和第一槽的尾界用 Cauchy 得 $O(A^{-2} L^{-4})$。这里第二槽从始至终未截断。写
$$
        h(v)=\int w(t)e^{itv}dt,\qquad
        c_\chi(z)=(2\pi)^{-2}\int e^{-ip\cdot z}\chi(p)\,d^2p .
$$
以 $R_\theta$ 记面内旋转，按单点标架的旋转相位，已截断的式子就是
$$
   \int_{\epsilon L\le |x|\le A L}d^2x
        \int w(t)c_\chi(z)
             \langle V(x),V(R_{t/L}(x+z))\rangle\,dt\,d^2z .       \tag{5}
$$
归一化来自两份酉 Fourier 因子，内积第一槽共轭。在 $|z|\le\epsilon L/2$，内积模至多 $C_\epsilon L^{-6}$，在剩余区用 $c_\chi$ 的迅降即可。因此给 (5) 乘 $L^4$ 后，$z,t$ 可限制于任意充分大的固定紧集，误差一致任意小。

在这两个紧集内，$R_{t/L}(x+z)-x=z+t x^\perp/L+O_A(L^{-1})$。用 03 [远能量 (1)](../../20261211-ising-c4-03-even-channel/plane/energy.md)及 $b$ 的一致连续性，内积可换成
$$
           j_X^\circ(|x|)\ b(z+t x^\perp/L)
                           +o_{\epsilon,A}(L^{-6}).
$$
应用时平移第一枚磁点到面坐标零，远标记即在 $-x$，第二枚点离第一枚有界。两点可用各自的有界壳，允许壳重叠，因为两种读数分居能量配对的两个槽。还原 $z,t$ 全积分，用 $b$ 的正谱表示，得到 (3) 右侧在同一 $x$ 环带的积分。内圆自动无贡献，外端代价 $O(A^{-4}L^{-4})$。先取 $L$ 大再取 $A$ 大即得 (3)。

## 四阶矩

对实非负 $h$，将其偶部记作 $h_e$。按极坐标，
$$
     \int |x|^{-6} h(p\cdot x^\perp/L)\,d^2x
       =\frac{3\pi}{4}\,\frac{|p|^4}{L^4}
                         \int_0^\infty h_e(v)v^{-5}dv ,
$$
其中 $\int_0^{2\pi}\cos^4\theta\,d\theta=3\pi/4$。这给 (3) 后的正下盖和上盖。为证 (4)，取一枚支在 $1/2\le|v|\le2$ 的偶非负光滑函数 $\psi$，满足 $v\ne0$ 时 $\sum_{n\in\mathbb Z}\psi(2^{-n}v)=1$。在 (3) 代入 $h(v)=v^4\psi(v)$、参数 $2^n$，乘回 $2^{4n}$，从 $n=0$ 求和至 $\lfloor\log_2 L\rfloor$。误差为 $o(\log L)$。左侧改成锐截只在两端付 $O(1)$，用 (2)。右侧也只在 $|p\cdot x^\perp|$ 的两端固定倍段付 $O(1)$，用刚证的极坐标界。剩下的径向积分区间是
$$
          1\le r|p||\cos\theta|\le L ,
$$
另有角权 $|p|^4\cos^4\theta$。换成 $1\le r\le L$ 所付径向误差至多 $C|\log(|p||\cos\theta|)|$，乘角权可积且对所取动量窗一致，证 (4)。

## 双径向标架的反测

t16w [双径向稿 (5) 后的整数角标架](../../20261211-conformal-locality/marginal/spectator.md)在同一窗上给
$$
    \widehat V(p)=(J e^{-\sqrt{|p|^2+m^2}})\,
                         \mathcal R_{\arg p} c(|p|y),\qquad
    d\omega=d\rho_a(r)d\rho_b(s)\,
                           \frac{2r^3\,dy}{\pi(r^2+y^2)^2}.
$$
在 $1\le |p|\le2$、$1\le r,s\le2$，第一因子有正下盖。确实按该稿的 Gaussian 公式，利用
$$
    e^{-\sqrt v}=\frac1{2\sqrt\pi}
                    \int_0^\infty u^{-3/2}e^{-1/(4u)-uv}\,du
$$
即可，只在 $1\le u\le2$ 取下界。$y\in[2L,3L]$ 时，$c(|p|y)$ 的全部指标都在 $|j|\ge L$，对充分大 $L$ 用支撑宽 $O(\sqrt{1+|p|y})$。这段的 $y$ 质量至少 $cL^{-3}$，与 (2) 矛盾。即使 $c$ 在有界段任意改动，或高端只在 $|j|\ge|v|/2$ 保留正常数份额，也得到同一矛盾。

此处排除的是上述角标架及其同类实现。t16w [反向旋转检验](../../20261211-conformal-locality/marginal/rotation.md)另用完整质量作用排除指定双径向实现。两者都没有仅凭单磁压缩的公式排除其他实现。尤其 (2)–(4) 的常数和误差没有对 $P\to\infty$、同时将质量窗固定的联合估计，不能因此断言[允许缺口判据](allowance.md)成立。
