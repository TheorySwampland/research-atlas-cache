# 全部缩窄长度窗的极限

ising-c4-02，Lacia。采用 [单包判据](limit.md) 的上游输入，再设 $K_*<\infty$。依 [整锥谱律](residual.md)、[固定比频带](average.md) 和 [伸缩乘子](symbol.md)。以下内积第二分量线性。

## 结论

设 $\rho$ 是整锥模伸缩相对几何伸缩的剩余谱律，$m$ 是 $P_0L$ 的伸缩乘子。对 $\Im z,\Im w>0$，有
$$
 \boxed{\displaystyle
    \lim_{N\to\infty} \langle m(Nz),m(Nw)\rangle
       =\int_{\mathbb R}\overline{z^{ia}}w^{ia}\,\rho(da).}          \tag{1}
$$
幂用 $0\le\arg z,\arg w\le\pi$。两变量的边界核在 $L^\infty(\mathbb R^2)$ 上弱星收敛到同一式的边界值。特别地，
$$
 \boxed{\displaystyle
        \lim_{N\to\infty}\ell_N^2
         = 1-\int e^{-\pi a}\rho(da)
         = \frac12\int (1-e^{-\pi a})^2 \rho(da).}                    \tag{2}
$$
第二式用 $\rho(-da)=e^{-2\pi a}\rho(da)$。这是有限损失分支中对 [相邻投影](limit.md) 非紧性的定量加强。

更一般地，对 $g\in L^2(\mathbb R)$，将 $u_N(x)=\sqrt N\,g(Nx)$ 输入 [对数长度坐标](symbol.md)。把 $P_0Lu_N$ 重写为 $W_Ng(y)=N^{-1/2}(P_0Lu_N)(y/N)$。对任意有界 Borel 函数 $F$，有
$$
 \lim_{N\to\infty}\langle W_Ng,F(y)W_Ng\rangle
      =\int_{\mathbb R} \langle T_a g,F(y)T_a g\rangle\,\rho(da),
   \qquad
       \widehat{T_a g}(\xi)=(\xi+i0)^{ia}\widehat g(\xi).             \tag{3}
$$
特别是 $\|\mathbf1_{\{0\}}(\Lambda)Lu_N\|\to0$。这使 (2) 的损失可用任意小的固定相邻长度带测得。

## 识别正频 Gram 核

记 $U_s(t)$ 为 [单包判据 (2)](limit.md#截锥模酉) 的物理酉，$U_s^0(t)$ 为其参考酉。取任意 $\tau>0$ 和 $t\in\mathbb R$，$\psi(\tau)=JF(i\tau e_0)$。先有
$$
 \lim_{s\to\infty}
    \frac{\langle J U_s^0(t)F(i\tau e_0),U_s(t)\psi(\tau)\rangle}
         {\|\psi(\tau)\|^2}
       =c(t):=\int e^{ita}\rho(da).                                  \tag{4}
$$
实际整锥因 $K_*<\infty$ 已为标准，截锥的第一图块强收敛到整锥的第一图块，极限在 $0,1$ 无原子。故对 $x\mapsto \exp((it/2\pi)\log(x/(1-x)))$ 先在端点附近截断，再由谱测度逼近得 $U_s(t)\to e^{itD_+}$ 强收敛。参考波的极限为 $e^{td}\psi(e^t\tau)=e^{itD_{\mathrm g}}\psi(\tau)$，与 [单包判据末节](limit.md#取极限不要求先有标准性) 相同。再用 $D_+$ 与 $D_{\mathrm g}$ 强对易及 [整锥谱律 (2)](residual.md#剩余生成元)，得 (4)。

另一方面，把 (4) 左侧按 [单包判据](limit.md) 纤维化，去掉共同的外酉。在固定 $b>0,k\in\mathbb R$ 上，令 $s=N$，$R=Nr$。右边输入为
$$
    G_N(r)=\alpha_N r^{d-1}
          e^{-e^t b\tau N^2 r^2/(\tau^2+N^2)}
          e^{iN e^t b N^2 r^2/(\tau^2+N^2)},\qquad
    \alpha_N=c_d e^{-e^t b\tau-z_N k^2}(N/(2z_N))^\delta,\quad
    z_N=(\tau+iN)/(4e^t b).
$$
纤维内积为
$$
 \left\langle L[e^{i(1-e^t)b N r^2}G_N],
                   e^{i(1-e^t)b N\Lambda^2}LG_N\right\rangle.        \tag{5}
$$
两个 $L$ 的输入都可丢掉公共常数相位，并把 $G_N$ 换为
$$
   |\alpha_\infty| r^{d-1}e^{-e^t b\tau r^2}e^{iN e^t b r^2},
   \qquad |\alpha_\infty|=\lim_N|\alpha_N|.
$$
这是 $L^2(dr)$ 的 $o(1)$ 误差，因为相位系数之差乘 $N$ 也趋零。由 [固定比频带估计](average.md) 满足 [伸缩乘子 (2)](symbol.md#由固定比频带控制光滑化代价)，故两个正相位 $b r^2,e^t b r^2$ 都可用 [伸缩乘子 (4)](symbol.md#快速二次相位)。乘子参数是相位对 $\log r$ 的导数。公共相位约掉后，(5) 等于
$$
   |\alpha_\infty|^2 \int_0^\infty r^{2d-2}e^{-2e^t b\tau r^2}
             \langle m_N(2b r^2),m_N(2e^t b r^2)\rangle\,dr+o(1).
$$
误差按 $dk\,db/b$ 可积支配，因为 (5) 和主项绝对值皆至多原输入纤维的范数平方，与 $N$ 无关。换 $x=2b r^2$ 后，主项除以该平方恰为 Gamma 概率平均，与 $b,k$ 已无关。由 (4) 得
$$
     \frac{(e^t\tau)^\delta}{\Gamma(\delta)}
          \int_0^\infty x^{\delta-1}e^{-e^t\tau x}
             \langle m_N(x),m_N(e^t x)\rangle dx
                      \longrightarrow c(t).                         \tag{6}
$$
对每个固定 $t$，令 $\tau$ 遍历所有正实，由 Laplace 唯一性及一致有界性，得 (6) 对 $x$ 的任意 $L^1$ 测试成立，极限即常数 $c(t)$ 乘积分。具体可取任一弱星聚点，减去 $c(t)$ 后乘 $x^{\delta-1}e^{-x}$ 成有限复测度，再用 Laplace 唯一性。最后以 $y=e^t x$ 变换，按 $dt$ 支配收敛，即得
$$
     \langle m_N(x),m_N(y)\rangle
                 \ \longrightarrow\ c(\log(y/x))
         \quad\text{弱星于 }L^\infty((0,\infty)^2).                 \tag{7}
$$

## 从正频延拓到全轴

取全轴边界核的任一弱星聚点 $H$。按 [伸缩乘子 (1)](symbol.md#构造)，分别取两变量的 Poisson 积分就给上半平面中的聚点核。它对第一变量反全纯、对第二变量全纯。这可先把一边变量配任意 $L^1$ 测试，再在另一变量用有界解析族的局部正规性。候选 (1) 右端也有这些性质。事实上 $\int e^{-2\pi a}\rho(da)=1$，故每个 $0\le\theta\le2\pi$ 都有 $\int e^{-\theta a}\rho(da)\le1$，而 $1+e^{-2\pi a}$ 支配被积函数。单个幂的 Poisson 表示来自有界调和函数的唯一性，积分后同样成立。

两边边界核在正象限相等，按 (7)。将其差先与第二变量正半轴上的任意 $L^1$ 测试配对，所得第一变量的边界函数在正半轴为零，Poisson 积分在该段连续取零值，故由反射及解析唯一性恒零。再将第一变量配任意全轴 $L^1$ 测试，第二变量同理。由此 $H$ 在全平面唯一，弱星及 (1) 得证。取 $z=w=i$ 给 (2)。

## 缩窄窗

此时 $\widehat{W_N g}(\xi)=m_N(\xi)\widehat g(\xi)$。先取 $\widehat g$ 紧支、$F$ 有界且紧支。Fourier 反演后配对核是 $L^1(\mathbb R^2)$ 测试，故由全轴弱星收敛得到 (3)。在极限侧
$$
       \int\|T_a g\|^2\rho(da)=\|g\|^2,
$$
因为正频因子的模长为一，负频因子的模长为 $e^{-\pi a}$。两边用收缩性作稠密延拓至任意 $g$。再取 $F=\mathbf1_{[-C,C]}$ 并送 $C\uparrow\infty$，得 $\|W_Ng\|\to\|g\|$ 及测度的紧性，从而 (3) 对任意有界 Borel $F$ 成立，零长度部分也趋零。以 $g(y)=\sqrt2\,\mathbf1_{y>0}e^{-y}$ 为例，(3) 的负半轴测度就是 (2) 的极限，且每个 $\epsilon\in(0,1)$ 都有
$$
    \lim_N\|\mathbf1_{[1-\epsilon,1]}(\Lambda)L v_N\|^2
       =\frac12\int (1-e^{-\pi a})^2\,\rho(da).
$$

## 适用范围

上述精确公式只用有限损失，未在实际 Ising 上得到 $\rho=\delta_0$。抽象网存在正值分支，见 [对数周期例](../periodic.md)。[单包判据](limit.md) 另给出无须先知有限损失的充分条件。
