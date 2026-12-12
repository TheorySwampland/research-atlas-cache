# 立方共同最大点对长停留的另一约束

本页只在 t13s [单立方定标 (1)](../../../20261211-tangent-uniqueness/field/cube.md) 的条件下使用。设 $Q$ 为该稿共同最大点，改用本端双窗单位，磁维数为 $\Delta$。由该稿 (2) 的共同立方容量幂，**任何**实际切线在任意倍率 $e^s$ 上的 $\rho_t(s)$ 都有共同正上下界。事实上先以容量定标，则 $e^{s\Delta}P_t(e^s\,\cdot)$ 仍在容量单位的紧族，双窗矩一致可比。这里不要求原格本身已经有纯幂振幅。

取[停留稿](residence.md)所用的任一非退化条件，令 $\nu=1/(p-1)$。若一条实际切线在正向或反向半轴上最终始终位于该稿的小邻域，则沿相应方向
$$
               c_Q\big(|t|^\nu z(t)\big)\longrightarrow0.          \tag{1}
$$
$z(t)$ 为[轮廓稿](profile.md)的坐标，$c_Q$ 为两磁系数。故例如 $M_Q$ 一维且该系数非零时，两侧可能的[返回轨道](return.md)都必须以 $o(|t|^{-\nu})$ 的速度在全部固定分离磁矩中趋近 $Q$。

为证，取 $T=|t|\to\infty$。以该实际切线的原格逼近，在包含 $t$ 的固定长度倍数的停留段上使用[内部幂及窗口估计](profile.md)。可先给定 $T$，再取格距使全部所用误差小于 $T^{-10}$。对 $|s|\le T/4$，取 $\delta=C T^{-\nu}$，窗口内有 $d\le C'\delta$。由[一步运动 (3)–(4)](residence.md)，$|A|\le C\delta$ 且一步变化至多 $C\delta^p$。因 $z=A+O(\delta^2)$，有
$$
       |z(t+j l)-z(t)|\le C(\delta^2+|j|\delta^p),
                \qquad l=\log2,\quad |jl|\le T/4 .
$$
同一估计逐个固定 $T$ 传到连续轨道，只在 $z$ 上读取。再由[一次展开](../drift/affine/taylor.md)及[倍率项](../drift/affine/virtual.md)，
$$
          \log\rho_{t+jl}(l)=4\pi l\, c_Q(z(t+jl))+O(\delta^2).
$$
若 (1) 失效，取一列在 $j=0$ 有 $|c_Q(z(t))|\ge c T^{-\nu}$。第一式使其在 $0\le j\le c' T$ 保持同号及一半下界。若 $\nu<1$，相加已违反共同振幅上盖。若 $\nu=1$，用更强的一点。原轨道在该端趋近 $Q$，因此容量定标和双窗定标之间的换算因子趋于同一个常数，由[容量连续性](../../../20261211-ising-kac-fold/extremal/dichotomy.md)。这使上述区间的 $\log\rho$ 之和趋零，同样矛盾。最后由固定磁矩的 Taylor 式得到所述小量。这个论证没有排除比该幂更快的单侧轨道。
