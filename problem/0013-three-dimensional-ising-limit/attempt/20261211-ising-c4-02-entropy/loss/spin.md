# 三角性对最低谱带的选择

ising-c4-02，Lacia。前提为 [最低谱带的双重表示](mass.md) 的全部条件，包括 [齐次能量可比](oscillator.md#条件)。还须用相应源的一侧长度支撑。下面给 [接触项 (7)](../contact.md#大动量剩下的极限) 的一条有条件证明。

## 任意幂的选择式

设 $J:L^2(dM)\to\mathcal K$ 有界，交织质量乘法并满足 $V_s Jf=J[\sqrt s f(s\,\cdot)]$。写 $j>-1/2$，$k_j=j+1/2$。只要求一次 Gaussian 源
$$
       \zeta=J[M^j e^{-M^2/2}]
           \quad\text{满足}\quad
                 \|e^{\epsilon Q}\zeta\|<\infty
                               \quad\text{对某个 }\epsilon>0.       \tag{1}
$$
若源经对应阶数的 Gaussian 变换为常数倍 $R^j e^{-R^2/2}$，且有 [单向长度支撑](../scalar.md#支撑)，则由比较尾概率再积分即得 (1)。

设 $P_<$ 为 [最低谱带生成空间](ground.md#结论) 的投影，$0<\kappa<1$。在 [质量坐标](mass.md) 上存在 $\omega\in\mathcal P$，满足
$$
        \boxed{\displaystyle
        (\mathfrak F_M P_< J f)(M)=\omega f(M),\qquad
             B\omega=0,\qquad
        \omega=\sum_{\substack{n\ge0\\0<k_j-2n\le\kappa}}
                      \mathbf1_{\{k_j-2n\}}(K)\omega .}             \tag{2}
$$
因此只允许一个离散的最低权，角向生成元在该方向上必须为零。

**证明。** $J$ 没有 $\ker T$ 分量，因为它交织 $M$ 而源在 $M=0$ 无原子。由 $P_<$ 约化 $M$，$P_<J$ 在质量坐标中为有界可测列 $M\mapsto w(M)$ 的乘法。按 [几何伸缩 (5)](mass.md#几何酉的角向部分)，
$$
                 w(e^t M)=e^{-itB}w(M).
$$
于是 $M^{iB}w(M)$ 对每个对数平移几乎处处不变，故几乎处处为同一向量 $\omega$。记 $G=\mathfrak F_R P_<\zeta$，有 $e^{\epsilon R^2}G\in L^2$。先把 $K,B$ 的联合谱限于 $K\ge \eta>0$、$|B|\le A<\infty$，$G,\omega$ 同时取此投影，暂略去投影记号。按 [Gaussian 式 (4)](mass.md#Gaussian-变换) 与参数 $z>0$ 的参考波配对，得
$$
 \begin{aligned}
       \int_0^\infty R^{K-1/2} e^{-R^2/(4z)}G(R)\,dR
          &=(2z)^K\int_0^\infty
                M^{K+j-1/2-iB}e^{-(z+1/2)M^2}\,dM\,\omega\\
          &=2^{K-1}\Gamma(W)\,u^{W-K}(1+u/2)^{-W}\omega ,
 \end{aligned}                                                       \tag{3}
$$
其中 $u=1/z,\ W=(K+k_j-iB)/2$。左侧在 $u=0$ 的复邻域全纯，因 (1) 和 $K\ge\eta$。右侧除 $u^{W-K}$ 之外的算子因子也在该邻域全纯且可逆，因 $\Re W>0$、谱限于紧集且 Gamma 无零点。故 $u^{W-K}\omega$ 在原点全纯延拓。

沿 $u>0$ 对该向量作 $u\,d/du$，恰等于 $W-K$ 乘原向量。全纯延拓的每个 $n$ 次 Taylor 系数便属于 $W-K$ 的特征值 $n$ 空间。将这些空间的正交补投到 $u^{W-K}\omega$ 上，得到恒零。取任一足够小的 $u>0$ 及该紧带上的有界逆即知 $\omega$ 也只在这些空间内。$W-K=(k_j-K-iB)/2$，联合谱于是要求 $B=0,\ K=k_j-2n$。穷尽联合谱带即可。

## 应力的短长度

对 ising-c4-08 [截锥稿 (4)–(7)](../../20261211-ising-c4-08-even-spectrum/parabola.md#三类独立的质量波)，若 [振子条件](oscillator.md#条件) 在所用内部空间对 $H=M^2/2,\ Q=\Lambda^2$ 成立，则
$$
    \boxed{\displaystyle
       \|\mathbf1_{\{0<\Lambda\le\lambda\}}(J_t\pm i J_w) f\|
               \le C_f\sqrt\lambda
     \qquad(f\in C_c^\infty((0,\infty)),\ 0<\lambda\le1).}             \tag{4}
$$
这里 $\Lambda$ 须与 [接触项稿](../contact.md) 一致。若上游支撑用 $\sqrt h$ 而 (4) 要用 $\sqrt{\kappa_{\rm flux}}$，识别二者需另用 [08 的抛物线识别](../../20261211-ising-c4-08-even-spectrum/ward/equality.md)，或直接在 $\sqrt{\kappa_{\rm flux}}$ 上取得本页振子条件。文内最低带端点 $\kappa$ 和光面二阶矩 $\kappa_{\rm flux}$ 是两种不同的量。

取 $\kappa=1/2$。由上引参考变换，$J_t$ 的 $j=2$，$iJ_w$ 的 $j=1$，故 (1) 成立。对 $j=1$，$k_j=3/2$，(2) 无允许值。对 $j=2$，$k_j=5/2$，只容许 $K=1/2$，相应的 $\mathcal B_K$ 是余弦变换，因为 [Gaussian 式 (4)](mass.md#Gaussian-变换) 对 $K=1/2$ 恰给归一化余弦变换在 Gaussian 上的作用，而这些波稠密。于是最低带贡献至多 $\sqrt{2\lambda/\pi}\|\omega\|\|f\|_1$。余项由 [短长度式 (7)](ground.md#只需半阶域) 对 $\kappa=1/2$ 直接给出，$J_t,J_w$ 都交织 $M$，所以型范数由 $\|f\|+\|M f\|$ 控制。这证明 (4)。

若用于磁场，$j=d-1$，则 $k_j=d-1/2=\delta\in(0,1/4)$。取 $\delta<\kappa<1$，由 [磁场 (1)](application.md#条件结论) 知全部磁波已在最低带生成空间。因此 (2) 给 $B\omega=0,\ K\omega=\delta\omega$，再由 (4) 的 Gaussian 变换立即得到双向长度交织。此结论不以整锥标准性为输入。
