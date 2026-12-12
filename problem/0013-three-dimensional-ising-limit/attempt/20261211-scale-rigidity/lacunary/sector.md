# 点源在复长度与复强度上的共同延拓

沿用[变换后的能量 (1)–(4)](form.md)及其候选输入。固定实际磁切线 $X$，$a(t)=t g_X(t)$，固定面点 $x$，取真面 Hilbert 空间 $\mathcal H$。写 $P_z=e^{-zH}$。以下对复 $b$ 不预设有界实时间群。

## 正实部长度

[复强度点源](complex.md)的 $S_b(t)$ 有唯一的算子范数共同全纯延拓
$$
                  (b,z)\in\mathbb C\times\{\Re z>0\}
                             \ \longmapsto\ S_b(z).
$$
对实 $b$ 仍是 $e^{-zH_{x,b}}$。伴随为 $S_{\bar b}(\bar z)$，同一 $b$ 时保留复长度半群律。任取 $0<\epsilon<\pi/2$，在 $|\arg z|\le\pi/2-\epsilon$ 内有
$$
 \boxed{\begin{aligned}
   \|S_b(z)\|&\le C_\epsilon\exp(C_\epsilon |z|/r),
                 && b\ne0,\quad |b|a(r)=1,\\
   \|\partial_z^k\partial_b^j S_b(z)\|
        &\le C_{\epsilon,M,j,k} |z|^{-k} a(|z|)^j,
                 && |b| a(|z|)\le M,\quad j,k\ge0 .
 \end{aligned}}                                                     \tag{1}
$$
特别在第二行的范围，$\|S_b(z)-P_z\|\le C_{\epsilon,M}|b|a(|z|)$。故趋向零的任一闭内角上，$S_b(z)$ 强趋于恒等。这些结论适用于固定探针及距一二点单位，常数对 $X,x$ 一致。它们对任意多段的有号分片常数线源可按顺序作乘积，每一段的复长度与复强度均可独立取值。

## 对应的逆

取 $M_0>0$，在 $|b|\le M_0$ 上用[型稿](form.md)的 $R,D_b,L_b$，截断 $\rho$ 在更大的盘上可用。给定 $0<\delta<\pi/2$，再取 $\rho$ 充分小，保证
$$
                   \|D_b^2-I\|\le\tfrac14\sin(\delta/2).
$$
把 $H$ 视作从 $\mathcal H^{1/2}$ 到 $\mathcal H^{-1/2}$ 的无源能量型。存在一致的 $R_0\ge1$，使 $|\arg\zeta|\le\pi-\delta$、$|\zeta|\ge R_0$ 时有
$$
 \begin{aligned}
      M_b(\zeta)&= H+L_b+\zeta D_b^2
              :\mathcal H^{1/2}\longrightarrow\mathcal H^{-1/2}
                                      \quad\text{有有界逆},\\
      \mathcal R_b(\zeta)&=D_b M_b(\zeta)^{-1} D_b,
                   & \|\mathcal R_b(\zeta)\|_{\mathcal H\to\mathcal H}
                                        &\le C/|\zeta| .           \tag{2}
 \end{aligned}
$$
事实上设 $\theta=\arg\zeta$，则
$$
 \Re\big(e^{-i\theta/2}\langle v,M_b(\zeta)v\rangle\big)
       \ge c_\delta\big(\|H^{1/2}v\|^2+|\zeta|\|v\|^2\big).
$$
无源两项的系数至少为 $\sin(\delta/2)$。$\zeta(D_b^2-I)$ 用上面的范数比较，$L_b$ 用 $\|v\|_{\mathcal H^\gamma}^2\le \eta\|H^{1/2}v\|^2+C_\eta\|v\|^2$，先选小 $\eta$ 再取大 $R_0$。所需的有界逆可将型以 $\mathcal H^{1/2}$ 内积表示，算子及其伴随均有下盖，故像闭且稠密。将右端取在 $\mathcal H$ 上再用上式给出 (2) 的范数。各逆在强度盘及所用长度扇形内部全纯，用局部 Neumann 级数即可。

实 $b$ 时由[型稿 (1)](form.md)知 $\mathcal R_b(\zeta)=(H_{x,b}+\zeta)^{-1}$。对复 $b$，它也是 $S_b(t)$ 的 Laplace 变换在此区域的解析延拓。在正实 $\zeta$ 充分大时直接对实轴恒等式用强度延拓即可，因为[复短时稿 (2)](complex.md)在固定强度盘有一致指数上盖。这里 $D_b$ 左右同用一次，不能将其中一侧换成 $D_b^*$。

## 沿扇形反演

取 $\delta<\epsilon$。由辐角 $-(\pi-\delta)$ 的下射线从无穷至 $R\ge R_0$，沿半径 $R$ 的圆弧经正实轴，再沿辐角 $\pi-\delta$ 的上射线出至无穷，组成曲线 $\Gamma_R$。取
$$
           \mathcal S_b(z)=
             \frac1{2\pi i}\int_{\Gamma_R}
                           e^{z\zeta}\mathcal R_b(\zeta)\,d\zeta .
$$
两射线有 $\Re(z\zeta)\le-c_{\epsilon,\delta}|z\zeta|$，故积分按算子范数收敛且在内角上共同全纯。对实 $b$ 用谱定理，标量积分在负实谱处取留数，得 $e^{-zH_{x,b}}$。取正实 $z$ 后在 $b$ 上延拓，所得就是[复短时稿](complex.md)的算子。任意两个盘、内角、截断及路径的结果在重叠处一致，因而给出所称的共同延拓。伴随及半群律也从实轴延拓。选择 $R=\max(R_0,1/|z|)$，由 (2) 直接积分得到
$$
               \|S_b(z)\|\le C_{\epsilon,M_0}e^{C_{\epsilon,M_0}|z|}
                                       \quad (|b|\le M_0).
$$
前件的算子上盖在单位尺度、固定强度盘和固定正截断上均可对切线一致取，故此处也可一致。

## 换单位

令 $X_{[r]}(u)=X(ru)/g_X(r)$，平移先将 $x$ 移到原点。按面迹的换元，两张面律的二次空间有自然酉识别。该识别下
$$
                 S_b^X(z)=S_{b a(r)}^{X_{[r]}}(z/r).                 \tag{3}
$$
在实强度与正实长度上，以[真面点源](../line/transfer.md)的磁指数端面测试核对，轴向强度乘 $r g_X(r)$，自方差和 $\mathscr D$ 都按同一换元。再对两个变量延拓。取 $|b|a(r)=1$ 即得 (1) 首行。另取 $r=|z|$，在缩放后的长度紧集用略大的内角和强度盘作 Cauchy 估计，得 (1) 第二行。

这里的延拓不提供一条与 $\epsilon$ 无关的虚时间边界上盖。即使只取真空矩阵元，也未证明几何零点对两条切线的比较。
