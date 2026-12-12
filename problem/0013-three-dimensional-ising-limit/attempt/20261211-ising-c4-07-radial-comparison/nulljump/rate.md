# 对数修正给全部内角相关核的收敛速度

Lacia，ising-c4-07。沿用[截锥正核 (1)–(2)](pick.md)及其候选前提，取有限 $K_*$，任意 $0<\int B\,d\pi<\infty$。$m$ 是单位单迹列的长度乘子，$h(z)=z^{iL}v$。本页只额外要求下面的实轴大频率式，允许用三迹反交换取得。$\pi_{\rm c}$ 是圆周率。其余式子的 $N\to\infty$ 都取普通实数参数。

## 结论

令 $c=64K_*$。假设
$$
    D(\xi)=1-\|m(\xi+i)\|^2
          =\frac{2c}{|\xi|}
             -\beta\frac{\log|\xi|}{\xi^2}+O(\xi^{-2}).
       \tag{1}
$$
在[三迹形状 (3)](form.md#从全轴反演)下由[二阶式 (11)](reverse.md#代入三迹分支)，$\beta=384K_*/\pi_{\rm c}$。定义上半平面上的标量核
$$
       G_N(z,w)=\frac{N}{\log N}
          \frac{\langle m(Nz),m(Nw)\rangle-\langle h(z),h(w)\rangle}
                 {-i(w-\bar z)}  \qquad(N>1).
$$
则 $\beta\ge0$，$G_N$ 在开上半平面的两变量紧片上一致有界，任一局部一致子列极限 $G$ 满足
$$
   \boxed{\quad G\text{ 为正定核},\qquad
                      |z|^2 G(z,z)\le\beta/2 .\quad}                \tag{2}
$$
特别有
$$
   \boxed{\quad
      0\le\liminf_{N\to\infty}\frac N{\log N}
               \big(\|m(iN)\|^2-\|e^{-\pi_{\rm c}L/2}v\|^2\big)
       \le\limsup_{N\to\infty}\frac N{\log N}
               \big(\|m(iN)\|^2-\|e^{-\pi_{\rm c}L/2}v\|^2\big)
       \le\beta .
    \quad}                                                         \tag{3}
$$
更强的下盖是原括号在任意固定内角 $z$ 处换成 $\|m(Nz)\|^2-\|h(z)\|^2$ 后至少为 $-O_z(N^{-1})$，不需要 (1)，见末节。这里的上半平面结论涉及同一列的全部复频率比，不依赖剪切平均的平方可积性。

## 实边界的小差

在[正核稿 (2)](pick.md#结论)取 $f\in C_c^\infty(0,\infty)$，令 $T=N|t|$。对 $T\ge2$ 有
$$
    t^2\langle f,K_N(t,t)f\rangle
       =\frac{\beta}{4N}\log T\,\|r^{-1}f\|^2+O_f(1/N).
       \tag{4}
$$
这里是实边界导数，正负两侧同号。核对定相精度。令 $u=\log r$，$\varphi(u)=\pm e^{2u}$，$a(u)=e^{3u/2}f(e^u)$。在 $\pm$ 所指的半轴内取一枚离零紧支光滑窗，在 $\varphi'(\operatorname{supp}a)$ 邻域为一。在该窗外，按 $\xi$ 读的振荡波 Fourier 变换由分部估计为任意阶 $O_{j,f}((T+|\xi|)^{-j})$，可付 $D\le1$。窗内对任意固定光滑符号 $q$ 有
$$
 \int q(\xi/T)\left|\mathcal F(e^{iT\varphi}a)(\xi)\right|^2d\xi
        = \int q(\varphi'(u))\,|a(u)|^2 du +O_{f,q}(T^{-1}).
$$
按 $q$ 的 Fourier 反演将两枚波相距 $\eta/T$，在 $|\eta|\le T$ 截断后使用相位 Taylor 误差 $O(\eta^2/T)$ 及振幅差 $O(|\eta|/T)$，大 $\eta$ 用快降。分别用窗乘 $|x|^{-1},x^{-2}$。因 $|\varphi'|=2r^2$，得到
$$
 \int D(\xi)\left|\mathscr F[r e^{iNt r^2}f](\xi)\right|^2 d\xi
     =\frac{c}{T}\|f\|^2
            -\frac{\beta\log T}{4T^2}\|r^{-1}f\|^2+O_f(T^{-2}).
$$
与正核稿的首项相消即得 (4)。各误差仅用固定紧支及有限阶半范数。由 $K_N(t,t)\ge0$ 知 $\beta\ge0$。$T\le2$ 时将所减的一项丢掉，仍有 $t^2\langle f,K_N(t,t)f\rangle\le C_f/N$。由正核稿 (2) 和 Poisson 积分，得
$$
       |z|^2\langle f,K_N(z,z)f\rangle
          \le\frac{\beta\log N}{4N}\|r^{-1}f\|^2+O_{f,z}(1/N).
       \tag{5}
$$
确实可在全部 $t$ 的上盖把 $\log T$ 换成 $\log N+\log(1+|t|)$，后者余项对 $P_z$ 积分在开半平面紧片上一致有界。用正性及 Cauchy 估计可同时控制异点、异波的配对。

## 在开半平面恢复内部标签

在 $z$ 的任一开半平面紧片上有
$$
    \mathbf1_{\Lambda>0}A_N(z)f
                     =m(2Nzr^2)f(r)+O_f(N^{-1})
                 \quad\text{于 }L^2(dr;\mathcal N).
       \tag{6}
$$
右侧 $r$ 为真长度的谱变量。零长度处的输出指数小。证明由[长度振荡 (8)](../metric/front.md#两次去掉二次相位)直接得到，说明所需的变化。对 $d\ge0$ 取 $h_z(d)=e^{izd}$，在负半轴以固定截断延成 Schwartz 窗，保留零点一个小邻域。该窗及其各阶半范数在所用紧片一致有界。$A_N$ 是以 $h_z(N(r_{\rm in}^2-\Lambda^2))$ 作用于 $V$ 的双谱积分，因 $V$ 的单向支撑。固定紧长度段上用对数变量及 $t=N(\log r_{\rm in}-\log\Lambda)$，将
$$
      h_z(N\Lambda^2(e^{2t/N}-1))g(\log\Lambda+t/N)
                    \quad\text{换成}\quad
      h_z(2\Lambda^2 t)g(\log\Lambda),
$$
其中 $g(y)=e^{y/2}f(e^y)$。差及二阶导数的一次范数为 $O_f(N^{-1})$，按所引证明得到对卷积核的配对误差同阶。换后的核配对给 $m(2N\Lambda^2 z)$，可在 $t\ge0$ 用卷积核的支撑，或先用二次 Fourier 窗逼近。离开输入紧带时相位差离零，双谱窗乘相应截断的 Fourier 一次范数任意阶小。这里在零长度处只能用最初的 $V e^{iNzr^2}f$，由 $r$ 支撑离零直接有指数衰减。所有费用只需有限个波半范数，在同紧支有界的光滑族上一致。

$T_N(z)$ 中自由群与单位的差在 $f$ 上为 $O_{f,z}(N^{-1})$，由 $H_2 f$ 的范数直接估计。又 $\langle h(z),h(w)\rangle=\langle h(a z),h(a w)\rangle$ 对 $a>0$ 成立。因此
$$
 \frac{N}{\log N}\langle f,K_N(z,w)g\rangle
       =\int_0^\infty 2r^2 \overline{f(r)}g(r)
                           G_N(2r^2z,2r^2w)\,dr
            +O_{f,g,z,w}(1/\log N).
       \tag{7}
$$
先证明 $G_N$ 的逐点局部一致有界性，才能把右侧取内点极限再缩窗。固定 $f$ 使 $\int2r^2|f|^2dr=1$，给定 $z_0,w_0$ 在开上半平面紧片中，取一条固定的内部正向闭轮廓 $\Gamma$，严格包住 $z_0/(2r^2),w_0/(2r^2)$ 的所有可能值，$r\in\operatorname{supp}f$。在 (7) 两边分别把波换为
$$
          f_z(r)=\frac{f(r)}{z-z_0/(2r^2)},\qquad
          g_w(r)=\frac{f(r)}{w-w_0/(2r^2)} ,
$$
沿 $\Gamma\times\Gamma$ 积分，测度取 $\overline{dz/(2\pi_{\rm c} i)}\,dw/(2\pi_{\rm c} i)$。因各分母在公共支撑上离零，这是一族同支撑有界的光滑测试。右侧按 Cauchy 正好给 $G_N(z_0,w_0)+O(1/\log N)$。左侧用 (5) 及正性得到一致上盖，证明所需局部有界。没有把一枚积分平均未经检验换成逐点读数。

现取任一局部一致收敛子列，由反全纯、全纯性及 Montel 这已穷尽聚点。在 (7) 对任一有限组内点先取极限。同一枚波 $f$ 的矩阵半正定，右侧逐点带正权积分。缩 $f$ 到 $2r^2=1$ 处，得到 $G$ 正定。同样用 (5)、(7) 并缩到该点得到 $|z|^2G(z,z)\le\beta/2$。取 $z=i$ 给 (3)。

## 不用大频率展开的内点下盖

若只要求 $0<\int B\,d\pi<\infty$，令 $h(z)=z^{iL}Ev$，使用[正核稿 (5)](pick.md#不要求有限损失时的内点版本)。对上面轮廓法，去掉 (7) 的 $N/\log N$ 归一，误差直接为 $O(N^{-1})$，不再用 (1)。轮廓积分的左侧仍为正核的读数，即正核实现向量沿轮廓积分后的 Gram 矩阵。因此对任意固定有限点集 $z_j$ 有
$$
  \boxed{\quad
    \left[
       \frac{\langle m(Nz_i),m(Nz_j)\rangle-
                     \langle h(z_i),h(z_j)\rangle}
                      {-i(z_j-\bar z_i)}
    \right]_{i,j}\ \ge -\frac{C}{N} I .
     \quad}                                                         \tag{8}
$$
常数可依赖点数及共同内紧片，允许 $K_*=\infty$。此式并未给无穷损失分支的反向上盖。

最后，将 (3) 用于[实幂角能量 (2)](../conecenter/drift.md#结论)。沿用该页的 $a(t)=m(i(t-1))$ 和角算子 $A$，得到
$$
        \limsup_{T\to\infty}\frac{T}{\log T}
                   \int_T^\infty \|\sqrt A\,a(t)\|^2\frac{dt}{t^2}
                    \le\beta .
      \tag{9}
$$
这个提升使用 (1)。在同式没有对数项，即 $\beta=0$ 时，可直接用 (4)–(7) 去掉所有 $\log N$ 归一，得到未归一误差为 $O(1/N)$ 和 (9) 中的尾积分为 $O(1/T)$。本页未把三迹分支强行归入后一情形。
