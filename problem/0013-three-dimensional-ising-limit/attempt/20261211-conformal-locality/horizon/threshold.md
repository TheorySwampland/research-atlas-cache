# 反向零旋转的对数尺度

采用[对数上界 (1)](logarithm.md)、[相位校正稿的换轴](carrier.md#移动谱窗)及所列候选输入。下文在固定能带和固定横频片有**一次对数**的上盖。所用常数不随光滑切线源的局域逼近精度增长。自变量为 $\delta\downarrow0$，置 $L_\delta=\log(1/\delta)$。

## 结论

取 $a=P\cdot d$ 及[零旋转参数](carrier.md) $t$，令 $U_t=e^{itN}$。用 $b=b_0$。设
$$
              w_\delta=\delta^{-1/2}H_{0,g}W_\delta\psi ,
$$
其中 $\psi$ 是固定紧能带源，$g$ 是 Schwartz 测试。若 $\operatorname{supp}\widehat g$ 在离零的固定紧集 $J$ 内，则任一固定 $A<\infty$ 有常数 $K=K(A,J)$ 使
$$
   \boxed{\quad
       \|\mathbf1_{|N|\ge K L_\delta}
                   \mathbf1_{a\le A} w_\delta\|\longrightarrow0 .
         \quad}                                                     \tag{1}
$$
$N$ 与 $a$ 强交换。不限横频也不截断 $a$ 时有
$$
   \boxed{\quad
      \lim_{K\to\infty}\limsup_{\delta\downarrow0}
            \|\mathbf1_{|N|\ge K L_\delta}w_\delta\|=0 .
        \quad}                                                      \tag{2}
$$
不要求候选的普通角消去来证明上盖。若还使用[相位校正 (2)](carrier.md)，每个定宽移动谱窗的质量都趋零；这允许 $N/L_\delta$ 的极限仍集中在零点，因为未对增长中的谱窗给出反向速率。

## 固定角片

固定一枚非零 $\eta\in C_c^\infty((-1,1))$。由[相位校正稿的换轴](carrier.md#移动谱窗)，
$$
        \delta^{-1/2}\eta(t) H_{t,g}W_\delta\psi
                    =\eta(t)e^{itN}w_\delta+o(1)
                                      \qquad\text{于 }L^2(dt).
$$
在一般紧能带上先对源取 $b$ 离零的截断，用[对数稿 (2)](logarithm.md#固定形状的近似)控制余量。去掉真空后，单根固定非零零射线上无谱，故截断可解除。在 $\mathbf1_{a\le A}$ 之后将左端的 $\eta H_{t,g}$ 换成
$$
             T_t=\eta(t)\int h(u)\,
                       e^{iua} H_{t,g} e^{-iua}\,du .
$$
取 $\widehat h$ 光滑紧支，在 $[-A-1,A+1]$ 上恒一。源的目标法向动量只有 $O_\psi(\delta^2)$，故充分小 $\delta$ 时是准确替换。使用物理平移的谱差即可。

由[对数稿 (1)](logarithm.md#结论)在圆周坐标中的结果，上面左端在 $|\ell|\ge L_\delta^2$ 的 $t$ 角频尾范数趋零。这里给出换元细节。标准角与 $t$ 在固定加宽角片光滑互换，轴的正倍率及横轴中附加的光向分量只改变固定角权和横坐标朝向。在标准角上取指数 $3/2$ 的上盖，余下向量的角导数二次范数为 $O(L_\delta^{3/2})$。再乘内片的固定光滑角权并换元，导数仍有相同上盖。故 $|\ell|\ge L_\delta^2$ 的角频二次范数为 $O(L_\delta^{-1/2})$ 加原截尾误差。投到 $a\le A$ 不增大误差。

## 有限阶光滑窗

以下只需估计 $K_0L_\delta\le|\ell|\le L_\delta^2$。$\widehat g$ 先取一种符号。对每个二幂 $R$ 取单侧固定乘子 $\chi(-i\partial_t/R)$，$\chi$ 光滑紧支于正轴或负轴，分别在 $[1,2]$ 或 $[-2,-1]$ 上恒一。

在本带将 $\eta,\widehat h,\widehat g$ 各自与 $n$ 份相同的光滑概率密度卷积，密度由一枚固定偶紧支光滑概率密度缩到 $[-d_1/n,d_1/n]$。其中 $d_1>0$ 固定充分小，使三枚窗仍在共同紧集内，横频保持同号且离零。记卷积窗成的算子为 $T_{t,n}$。以下取 $n=\lfloor c_* R\rfloor$，$c_*>0$ 稍后确定。对任何一枚原窗 $p$ 和变换后的 $p_n$，
$$
    \|p_n-p\|_{C^j}\le C_{p,j}n^{-1/2}\quad (j\text{ 固定}),\qquad
    \|\partial^m p_n\|_\infty\le\|p\|_\infty (C n)^m
                                      \quad(0\le m\le n).            \tag{3}
$$
前者用卷积核的二次矩 $O(1/n)$，后者把每一次微分放到不同的单份核上。$C$ 只依赖核及 $d_1$。由固定二阶导数差还得到 $h_n-h$ 的一次范数为 $O(n^{-1/2})$。所以按[对数稿 (2)](logarithm.md#固定形状的近似)在平移前后的窄带界，
$$
      \delta^{-1/2}\|(T_{t,n}-T_t)W_\delta\psi\|_{L^2(dt)}
                                              \le C_{\psi,g,h} n^{-1/2}.
                                                                    \tag{4}
$$
这些误差在所取二幂带上的平方和趋零。只有这一步的常数需要原窗的较高阶导数，它不决定 $K$。

## 指数级类空余项

由 07 [全光线公式 (2)](../../20261211-ising-c4-07-radial-comparison/massless/angle.md#使用的光线公式)，
$$
 \begin{aligned}
    \chi(-i\partial_t/R) T_{t,n}&=T(F_{t,R}),\\
   F_{t,R}(x)&=\mathrm{const}\ R\int
     e^{i\{Rr(t-s)+(\lambda n(s)+q e(s))\cdot x\}}\,
       \chi(r)n(s)^{\otimes2}\eta_n(s)
                    h_{\sharp,n}(\lambda)g_{\sharp,n}(q)\,dr\,ds\,d\lambda\,dq .
 \end{aligned}
$$
$h_{\sharp,n},g_{\sharp,n}$ 表适配号的 Fourier 窗。此处法向选 $d$ 而非随角的标准对向轴，只需在每枚整线坐标中用 $x=u d+v n(s)+y e(s)$。也可由标准坐标作 $u,v,y$ 的线性换元，横向与法向频率的测试允许联合光滑紧支，由张量逼近可得。转移平方恒为 $-q^2<0$。

三项相位导数为
$$
        n(s)\cdot x,\qquad e(s)\cdot x,\qquad
          -Rr+\lambda e(s)\cdot x+q d\cdot x .
$$
故共同驻点为 $x=(Rr/q)n(s)$。$r,q$ 各自有固定符号且离零，导数关于 $x$ 的线性部分的逆矩阵一致有界。记这些可能驻点的集合为 $\Sigma_R$，按共同支撑的闭盒取即可。按[对数稿的类空分离](logarithm.md#一侧源及类空分离)取光滑截断 $\omega_R$，保留该集合的 $\epsilon R/2$ 邻域、支在其 $\epsilon R$ 邻域。对源的紧局域逼近只用一枚固定菱形，$\operatorname{sgn}(r/q)\,u$ 在一与二之间，$|v|,|y|<1$。在 $K_0 L_\delta/2\le R\le L_\delta^2$，可用同一 $\epsilon$ 保证保留区与所有这些局域源在目标网中的支撑均类空。$\epsilon$ 只用上述盒及固定角片。

对每个固定 Schwartz 半范数 $p$ 有
$$
          p\big((1-\omega_R)F_{t,R}\big)
                  \le C_{p,g,h}(1+|t|)^{-2} R^{C_p}\, e^{-c R} .    \tag{5}
$$
确实在删除区，相位梯度 $\Gamma$ 的模至少为 $c'(R+|x|)$。如[对数稿 (4)](logarithm.md#角频局域化)，分部系数 $\Gamma_j/(i|\Gamma|^2)$ 的 $l$ 阶导数上界为 $C^{l+1}l!/(R+|x|)$。这次只分部 $n$ 次，若其中 $m$ 次微分落在三个窗及固定解析乘子上，按 (3) 的乘积规则其上界为 $C_{p,g,h}(C n)^m$。固定次数的时空导数只增加频率变量的固定多项式。大 $|t|$ 时先对 $r$ 分部两次，所得 $(R(t-s))^{-2}$ 的 $s$ 导数同样满足解析界。余下分配在 $n$ 枚分部系数上的导数阶乘被多项式系数抵消，总界除去固定前因子为
$$
             \left(\frac{C}{R+|x|}\right)^n
                     n!\sum_{m=0}^n\frac{(C n)^m}{m!}
                \le \left(\frac{C' n}{R+|x|}\right)^n .
$$
这里次数分配和方向选择只有指数多个，已经吸收到 $C,C'$。取 $c_*$ 足够小得 (5)，固定次数时空权在该界中至多增加 $R$ 的固定幂。$c_*$ 与 $c>0$ 可只依赖共同支撑及几何余量，在固定有限组应力半范数下统一。无需对原窗要求解析性。

## 源及谱窗

固定任意 Poincaré 平滑的有界源 $C\Omega$ 局域在上述菱形。整份 $T(F_{t,R})$ 杀真空，主区与 $C_\delta=W_\delta C W_\delta^*$ 交换，故 [对数稿 (5)](logarithm.md#一侧源及类空分离)的同一估计给出
$$
      \delta^{-1/2}\|T(F_{t,R})W_\delta C\Omega\|_{L^2(dt)}
                           \le C_{C,g,h}\delta^{-1/2}R^m e^{-cR}.
$$
取 $K_0$ 充分大使 $c K_0>2$，则在 $K_0L_\delta/2\le R\le L_\delta^2$ 的二幂带上，右侧平方和趋零。用 (4) 换回原算子，得到原角频总投影趋零。局域波在 $(1+D)^2$ 图域中的稠密性及[对数稿 (2)](logarithm.md#固定形状的近似)给原 $\psi$，只对累计投影付一次逼近误差。$\widehat g$ 的两种符号可分开，两种角频方向亦可独立选源。$K_0$ 的选取不依赖 $C$。

于是 $\eta(t)e^{itN}\mathbf1_{a\le A}w_\delta$ 在 $| \ell|\ge K_0 L_\delta$ 的 Fourier 尾趋零。用谱定理写其平方范数，输出为 $\mathbf1_{a\le A}w_\delta$ 的 $N$ 谱测度与 $|\widehat\eta|^2$ 的卷积。原谱在 $|N|\ge 2K_0 L_\delta$ 的部分对该尾的贡献至少为其质量乘 $\int_{|\ell|\le K_0 L_\delta}|\widehat\eta(\ell)|^2 d\ell$，后者趋于正数。故得 (1)。$\widehat g$ 用离零紧支的光滑频带在二次范数中逼近，$a$ 先限到固定有界带，再用[窄角读数的半阶法向界](../../20261211-ising-c4-07-radial-comparison/massless/ray.md#一次密度与法向能量)去掉上限，即得 (2)。
