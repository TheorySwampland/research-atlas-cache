# 保留中心标签的形状误差和全变差

Lacia，ising-c4-07。采用[整空间收缩 (1)–(2)](bridge.md)、[带权耦合 (1)–(6)](coupling.md)、[两槽相位 (4)–(5)](phase.md#内点上的两波)、[复频率分解 (3)](factor.md)、[中心与角能量 (3)、(7)–(10)](../conecenter/transport.md)、[乘子图 (2)–(3)](../conecenter/stream.md#乘子图)及各自的候选前提。取伸缩不变平均、$0<\int B\,d\pi<\infty$，允许总量无穷。整锥只在标准部分使用模伸缩，$K_*$ 可以无穷。

## 结论

中心空间为实际切线紧集 $K$，流为 $\sigma_s$。对 $G$ 于 $K\times\mathcal S$，记 $G_s(X,p)=G(\sigma_s X,p)$。$\mathcal S$ 为质心零、方差一的实轴概率空间，用 $W_2$ 距离。用 $\alpha,\beta$ 分别表质量标架和真长度标架上的中心，用 $\tau,\nu$ 分别表天球和真长度处的归一形状。记
$$
   \begin{aligned}
      R_N(G)&=G_{-\log N}(\beta,\nu),\qquad R_\infty(G)=G(\alpha,\tau),\\
      m_z&=m(Nz),\qquad h_z=z^{iL}Ev,\\
      U_N^G(z,w)&=
        \langle m_z,R_N(G)m_w\rangle-
                          \langle h_z,R_\infty(G)h_w\rangle .
   \end{aligned}
$$
$v$ 是单位单迹标签，$m$ 为其正长度乘子。对开上半平面的紧集 $D$，可取另一内紧集 $D'\supset D$。设
$$
   q_N=N^{-1}+\sup_{z\in D'}(U_N^1(z,z))_+ .
$$
这个量趋零，由[长度极限 (1)](../metric/front.md#记号及结论)和局部一致有界性。令 $b_G=\|G\|_\infty$，
$l_G=\sup_{X\in K}\operatorname{Lip}_{W_2}(G(X,\cdot))$。任一有界 Borel 函数 $G$ 且 $l_G<\infty$，对 $z,w\in D,\ N\ge2$ 有
$$
  \boxed{\qquad
        |U_N^G(z,w)|\le C_D
                      \left(b_G q_N+l_G\sqrt{q_N/N}\right).
       \qquad}                                                      \tag{1}
$$
常数不需要中心方向的连续性或导数，允许依赖 $N$ 的整份测试。任意固定阶的复参数导数也有同阶上盖。若另有[实轴二阶式 (1)](../nulljump/rate.md#结论)，则 $q_N=O(\log N/N)$。对数项系数为零时 $q_N=O(1/N)$。特别只取中心变量时，(1) 是全变差范数上盖。

还有中心方向的平移模。对 $|s|\le1$，
$$
  \boxed{\qquad
       |U_N^{G_s-G}(z,w)|
         \le C_D\left[ |s|\left(b_G q_N+l_G\sqrt{q_N/N}\right)
                                      + b_G\sqrt{q_N/N}\right] .
       \qquad}                                                      \tag{2}
$$
这里比较的是两份读数之差的平移模。对数分支下，除以 $\log N/N$ 后其中心方向仍渐近一致连续于全变差范数。

## 物理中心可以原样保留

物理中心 $B_f$ 约化 $H,\kappa,E$，在 $E$ 上与 $Q=P+L$ 强交换，因为真实整锥的模群逐纤维作用。也可在[中心协变 (3)](../conecenter/transport.md#中心与标准部分)中看到 $P$ 和 $L$ 的两项恰抵消。在[实边界 (1)](bridge.md#结论)正轴上，
$$
              F(x)B_f=B_f F(x),
$$
全纯唯一性给全部上半平面同式。故[带权耦合 (1)](coupling.md)可保留物理中心，要求耦合中两个中心严格相等。

说明这一加强。让 $d_K$ 为 $K$ 的任一相容度量。在 $K\times\mathcal P_2$ 上先用
$$
            d_J^2=J^2 d_K^2+W_2^2,\qquad J>0 .
$$
若源目标两窗相距 $r$，先把 $K$ 划为直径至多 $\epsilon$ 的有限 Borel 片。每片中忽略中心后，两窗仍相距至少 $\sqrt{(r^2-J^2\epsilon^2)_+}$。对紧窗可取直径同样小的闭片作外盖，投影到 $\mathcal P_2$ 仍为紧集，再限制回原来的互不相交中心片。因 $F$ 保持各中心片，算子范数取最大值即可。令 $\epsilon\to0$，再在各向量的联合谱上用紧内逼近，即得[解析分离上盖 (2)](bridge.md#结论)对 $d_J$ 的同式。用带权耦合稿的构造，得到每个 $J$ 的耦合。两边际紧，沿 $J\to\infty$ 的子列取极限，[二次费用 (2)](coupling.md#结论)使两个中心相等，普通 $W_2$ 距离的指数权由截断和下半连续传递。

若实有界连续测试 $g(X,p)$ 的 Lipschitz 上盖只在每份固定 $X$ 内要求，仍有[两槽相位 (4)](phase.md#内点上的两波)。对角直接用刚得的物理中心不动耦合。相位变形先在中心空间的有限分片上作，每片以其中任一 $X_j$ 将 $g(X,p)$ 换成 $g(X_j,p)$，由 $F$ 保持各片，有限直和仍是收缩。分片直径趋零，测试逐点收敛，按谱演算传递。再照相位稿用两点 Cauchy 即得。下面先作中心连续测试，最后才去掉这一要求。

## 沿流光滑的测试

以 $\dot G$ 表沿中心流的导数。对连续测试先假设导数连续有界。则有
$$
     |U_N^G(z,w)|
        \le C_D\left[b_G q_N+
                   (l_G+\|\dot G\|_\infty)\sqrt{q_N/N}\right].
                                                                    \tag{3}
$$
为核对尺度，照[两槽相位的内点证明](phase.md#取回角标签)在固定长度窗 $[a,b]$ 上取截断 $\chi$，用的物理测试是
$$
     g(X,\sigma')=
        \chi(\lambda)G_{\log\lambda-\log N}(X,\sigma'/\lambda),
                   \qquad \lambda=\sqrt{\sigma'(y^2)} ,
$$
$\lambda=0$ 时补零。它在每个 $X$ 上的 Lipschitz 常数至多 $C(b_G+l_G+\|\dot G\|_\infty)$。真长度处物理中心原来是 $B_f(\lambda)=\beta(f_{-\log\lambda})$，所以源侧测试就是 $\chi(\lambda)R_N(G)$。目标侧 $B_f(M)=\alpha(f_{\log M})$，故测试为 $\chi(M)G_{2\log M-\log N}(\alpha,\tau)$。再将[解析分解 (3)](factor.md#解析分解)中的 $(2N)^{iL}$ 穿过此测量，中心位移加 $\log(2N)$，总位移恰好为 $\log(2M^2)$。于是参考长度为 $r$ 处，
$$
       \langle h_z,G_{\log(2r^2)}(\alpha,\tau)h_w\rangle
             =\langle h_{2r^2z},G(\alpha,\tau)h_{2r^2w}\rangle ,
$$
由 $e^{itL}$ 的中心协变和与 $\tau$ 的对易。故相位稿的轮廓积分正好给 (3)。固定内紧集稍扩大后用 Cauchy，导数也有相同估计。以下用到有限次扩大，统一将总量误差读在充分大的内紧集 $D'$。

## 角联络换回一个导数

用[中心输运 (7)](../conecenter/transport.md#角能量的小量)的角能量 $A$、联络型 $C$ 及 $t_w=1-iNw$，有
$$
       w\partial_w m_w=-iC m_w-\frac1{2t_w}A m_w+e_w,\qquad
                             \|e_w\|\le C_D/N .                    \tag{4}
$$
等式在 $\mathcal V_A^*$，误差在底空间。对角与 $m_w$ 配对取实部，由 (3) 在 $G=1$ 的导数上盖、$h_w$ 在共同正尺度下的范数不变，得到
$$
            \|\sqrt A\,m_w\|^2\le C_D N q_N.                         \tag{5}
$$
这里用 $\Re(1/t_w)\ge c_D/N$。

先对 $G$ 取沿流光滑、在有限个光滑紧支形状读数上光滑的实函数，允许再加常数。写 $R=R_N(G)$。由[乘子图 (2)](../conecenter/stream.md#乘子图)有
$$
             [C,R]=-iR_N(\dot G),\qquad
             \tfrac12[R,[A,R]]=\Gamma_R .
$$
若 $G(X,p)=\phi(X,p(g_1),\ldots,p(g_k))$，则
$$
      \Gamma_R=(\dot G)^2+
         p(H^2)-p(H)^2-p(yH)^2,\qquad
      H(y)=\sum_j\partial_j\phi\,g_j'(y)
$$
按同一联合测量代入。有限和与乘积的公式来自上述乘子图，光滑复合可先在紧值域将 $\phi$ 在读数变量截断并作 Fourier 展开，后由二重对易式的互补平方估计传递，或用[质量型指数演算](motion.md#质量型给出速度)的同一证明。设所用测试满足 $p(H^2)\le k_G^2$。由[中心输运 (8)](../conecenter/transport.md#去掉中心光滑度)的互补平方估计，
$$
    \|\sqrt A R a\|\le
                C\left[b_G\|\sqrt A a\|+
                       (\|\dot G\|_\infty+k_G)\|a\|\right].
$$

置 $\mathcal D=\bar z\partial_{\bar z}+w\partial_w$。由 (4)、$i[C,R]=R_N(\dot G)$ 和 $h$ 的中心协变，扣去极限后的恒等式为
$$
   (\mathcal D U_N^G-U_N^{\dot G})(z,w)=
       -\frac{A(Rm_z,m_w)}{2t_w}
       -\frac{A(m_z,Rm_w)}{2\bar t_z}
                         +O_D(b_G/N) .
$$
因此
$$
    |U_N^{\dot G}(z,w)|\le
           C_D\left[b_G q_N+
            (l_G+k_G+\|\dot G\|_\infty)\sqrt{q_N/N}\right].         \tag{6}
$$
此处用 (3) 的参数导数和 (5)，不需 $C$ 有自伴实现。特别不能用 (3) 直接将 $G$ 换成 $\dot G$ 来取得 (6)，那样会多用一个中心导数。

## 不要求中心光滑度

先假设 $G$ 本身是上一节的光滑实测试，$p(H^2)\le k_G^2$，但不对其沿流导数设共同上盖。在 (6) 取
$$
                      J=\int_0^s G_a\,da .
$$
则 $\dot J=G_s-G$，$b_J\le |s|b_G,\ l_J\le|s|l_G,\ k_J\le |s|k_G$，$\|\dot J\|_\infty\le2b_G$。这就给 (2)，暂在 $l_G$ 旁加上 $k_G$。再按固定紧支光滑概率核对 $s$ 取平均，$G_s$ 的平均测试的导数上盖至多常数乘 $b_G$。平均本身用 (3)，差用刚得的 (2)，即得 (1)，同样暂保留 $k_G$。

给出足以去掉额外条件的逼近。有限个内参数和位移的测试只涉及 $K\times\mathcal S$ 上有限多个有限复谱测度。它们的中心投影的总变差之和为有限测度。取 $\mathcal S$ 的可数稠密表 $p_i$。每个 $G(X,p_i)$ 在上述中心测度上用连续实函数逼近，再沿流磨光。可使这些函数 $c_{i,n}(X)$ 满足 $|c_{i,n}|\le b_G$，且在共同满测集上每个固定 $i$ 有 $c_{i,n}\to G(\cdot,p_i)$。为保证下面有限最小值也一致，取第 $n$ 步时前 $n$ 个函数的最大误差超过 $1/n$ 的测度至多 $2^{-n}$，由有限次逼近可做到。

将 $p$ 送入[分位坐标](motion.md#把分位函数做成有限列测试)的有限欧氏向量 $U_n(p)$，取截断半径趋无穷、噪声趋零、分割网格趋零。这里截断 $\theta_R$ 可取紧支、$|\theta_R'|\le1$ 且在 $[-R,R]$ 为恒等，向两侧充分慢地回到零即可。这样分位证明中的每个实轴测试都只需紧支光滑函数加常数。对每个 $p$，$U_n(p)$ 的分段常数像满足 $U_n(p)\to Q_p$ 于 $L^2(0,1)$。通过在前 $n$ 个 $p_i$ 上先选精度，可令
$$
              \max_{i\le n}\|U_n(p_i)-Q_{p_i}\|_2\le1/n .
$$
用分位稿的有限网光滑最小值再将 $U_n$ 换为真正的有限读数光滑函数，向量值误差以及其全部梯度的欧氏算子范数误差都可取至多 $1/n$。这是对每个**固定**分割先选充分细网，条件 Gaussian 密度下盖只需在该步为正。原坐标的梯度从单位系数向量到 $L^2(p)$ 的范数至多一，见该页的条件 Jensen。光滑后故至多 $1+1/n$。这也给坐标函数关于 $W_2$ 的 Lipschitz 常数至多 $1+1/n$。确实在两分位间作线性插值，沿路径用普通微分和 Cauchy。分位证明在方差不等于一的中间概率上一样有效。

现在以 $c_{i,n}$ 和 $U_n$ 组成
$$
       \min_{i\le n}
          \left(c_{i,n}(X)+l_G
               \sqrt{n^{-2}+\|U_n(p)-U_n(p_i)\|^2}\right).
$$
再以光滑最小值代替有限最小，误差至多 $1/n$。最后光滑截到 $[-b_G,b_G]$ 的 $1/n$ 邻域，不增导数上盖。所得光滑函数 $G_n$ 的 $l_{G_n},k_{G_n}$ 均至多 $(1+1/n)l_G$，因为光滑最小的梯度是各项梯度的凸平均。它在共同满测中心集上对每个 $p$ 逐点趋于 $G(X,p)$。上界先用任一固定候选 $i$，再取全表下确界。下界由对全部 $i\le n$ 的坐标和系数误差控制，再用 $G(X,\cdot)$ 的 Lipschitz 界。若 $l_G=0$，只逼近一个中心函数即可。

对实 $G$ 先用 (1)–(2) 的光滑版本，再按上述测度支配收敛。用有限复测度分别计入 $G_s$ 和 $G$，即无需假设沿流平移保持这些谱测度。复测试分实虚两份。参数导数可在稍大内紧集对 (1)–(2) 用 Cauchy。证毕。

本页未证明不同 $N$ 的联合谱测度在形状变量上的全变差收敛。即使 $G$ 仅依赖中心，(2) 也是对误差的平移控制，没有把真实有限尺度上的角能量视为中心测度的普通密度。
