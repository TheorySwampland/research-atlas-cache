# 二次时钟下的磁点和 Poisson 解

Lacia，ising-07。采用[条件格核 (1)](thermal.md)、[原格径向时钟](../review-heat/clock.md)、[谱下盖 (1)、(3)](../review-heat/gap.md)、[整面热流 (1)](ultracontract.md)、t16v [二次位置图 (1)](../../20261211-tangent-uniqueness/harnack/rotation/radial.md)、t16y [射线稿的磁点二次通量](../../20261211-scale-rigidity/lacunary/ray.md#一列低半径的条件)及其候选输入。固定任一实际切线，$g=\sqrt{K}$。在中心化真面空间取 $A=D^*D$、$Q=D^*|y|^2D$、$B=A+Q$，$\xi(x)$ 是磁迹的点记号。$u_t^0=P_t\xi(0)$ 为正高度磁点预测。$B$ 的热时间与物理高度只在下列逼近中比较。

## 结论

对每个 $t>0$，$V_t=e^{-tB}\xi(0)$ 可按正概率面窗缩点在上确界范数中定义，是有界递增的真面读数。有
$$
 \boxed{\begin{aligned}
   \|V_t\|_\infty&\le C g(t) &&(0<t\le1),\\
   \|V_t-u_t^0\|_2&\le C t^2 g(t) &&(0<t\le1),\\
   \|V_t\|_\infty&\le C e^{-ct} &&(t\ge1).
 \end{aligned}}                                                     \tag{1}
$$
特别是在小时间第二行有两阶相对误差。取
$$
            U=B^{-1}\xi(0)=\int_0^\infty V_t\,dt.
$$
这是上确界范数中的绝对收敛积分，亦是 $B^{-1}\xi(f)$ 在概率面窗缩点时的上确界范数极限。$U$ 奇、递增，$\|U\|_\infty\le C$。谱段的磁点权具有一致估计
$$
       \boxed{\quad
         \|\mathbf1_{(0,E]}(B)\xi(0)\|_2\asymp g(1/E)
                                      \qquad(E\ge E_0) .
                  \quad}                                            \tag{2}
$$
这里向量由谱段上的缩点极限定义；未声称 $\xi(0)$ 本身属于二次空间。

## 先在条件格盒内作热平滑

取一条实现切线的原格列，每单位 $n$ 格距，原格 $B$ 的速度为 $(\gamma_* n/2)(1+|i/n|^2)$。对单站输入 $\sigma_i$，$|i|\le C_0 n$，$0<t\le1$，
$$
                      \|e^{-t B_n}\sigma_i\|_\infty
                              \lesssim_{C_0} g_{\max(1,\lfloor tn\rfloor)}
                                                                    \tag{3}
$$
右边为原格轴距单位。$tn$ 有界时平凡。
其余取一枚固定大数 $L$，以 $m$ 为不超过 $tn/L$ 的最大二幂。在以 $i$ 为中心半宽 $m$ 的方片外固定全正，片内从全正启动，保持相同的站速率，以 $M(m,t)$ 为时刻 $t$ 的中心磁化。共同单站时钟和单调耦合使这个值上盖整面链，先取整面链的有限更新区包含该方片，再用最大型强极限。下盖用全负。方片内速度与 $n$ 固定倍可比，故由[条件格核 (1)](thermal.md)及 $m\le tn/L$，
$$
          M(m,t)\le C g_m+C e^{-c L}
                                     \big(M(m/2,t/2)+C g_m\big)
                                               \qquad(m\ge2).       \tag{4}
$$
具体地，先扣掉全正外底面的平衡均值，它至多 $C g_m$，因为在中心留有完整三维清洁盒。对半份时间的去平衡热流使用该稿的上确界算子收缩。另半份时间的输入已是磁点的平滑，绝对值被**更小一枚**半宽 $m/2$ 的全正启动链中心磁化上盖。这仍由共同单调耦合及翻号得到，时钟保持原站速率。只用一次核密度上盖不能直接把单站绝对值缩到磁尺度。由 $g_{m/2}\le C_* g_m$，选 $C e^{-c L}C_*<1/2$，沿二幂迭代至一得 (3)。

## 缩点和短时间

固定紧支面窗 $\varphi$，按 $1/(n^2 g_n)$ 归一求和，原格 (3) 给
$$
           \|e^{-tB}\xi(\varphi)\|_\infty
                            \le C_{C_0} g(t)\|\varphi\|_1
                          \quad(0<t\le1,\ \operatorname{supp}\varphi
                                                \subset Q_{C_0}) .
                                                                    \tag{5}
$$
用[原格时钟](../review-heat/clock.md#其它速度及域)强传递，固定倍率磁单位沿选定切线收敛；只需 (3) 中的 $g_{\lfloor tn\rfloor}$ 与相应 $g_X(t)$ 倍数可比。$t\ge1$ 时先留固定正时间作 (5)，再用谱隙和[整面热流 (1)](ultracontract.md)得指数下降。

现在取 $\varphi$ 为趋到任意固定点 $x$ 的光滑紧支正概率窗。$(1+A)^{-1}\xi(\varphi)$ 在二次空间强趋于 $\int_0^\infty e^{-s} u_s^x ds$，因为 $\|u_s^x\|=g(2s)$ 在零端可积且正高度下位置平移连续。由[二次位置图 (1)](../../20261211-tangent-uniqueness/harnack/rotation/radial.md)，$e^{-tB}(1+A)$ 由取伴随及谱演算在 $t>0$ 时是二次有界算子。再留一半时间用上确界热流得缩点时的上确界范数强收敛。对每个 $t>0$ 其极限连续依赖 $x$ 于上确界范数。正向性和奇性由原格及同界或二次逼近传递。故 (1) 首末两行成立，也得上述 $U$ 的积分和上确界范数结论。

在 $0<s<t$ 时有
$$
                  \frac{d}{ds}e^{-(t-s)B}u_s^0
                                   =e^{-(t-s)B}Q u_s^0 .
$$
这是正高度磁点的二次位置图及物理半群式。由[射线稿磁点通量](../../20261211-scale-rigidity/lacunary/ray.md#一列低半径的条件)，$\|Q u_s^0\|_2\le C s g(s)$。送 $s\downarrow0$ 时左侧被微分的向量趋于 $V_t$，用上段 $(1+A)^{-1}$ 的同一论证。故
$$
        V_t=u_t^0-\int_0^t e^{-(t-s)B}Q u_s^0\,ds .
$$
由滑动幂求积分得 (1) 次行。

## 磁点谱质量

令 $\mathcal P_E=\mathbf1_{(0,E]}(B)$。$\mathcal P_E\xi(0)$ 定义为 $e^{tB}\mathcal P_E V_t$，与 $t>0$ 无关。它的二次范数至多 $e\|V_{1/E}\|_2\lesssim g(1/E)$，$E\ge1$。反向令 $t=L/E$，$L$ 固定充分大。则
$$
          \|\mathcal P_E\xi(0)\|_2\ge\|V_t\|_2-e^{-L/2}\|V_{t/2}\|_2 .
$$
$t$ 充分小时首项至少 $c g(t)$，由 (1) 次行和 $\|u_t^0\|=g(2t)$。末项至多 $C e^{-L/2}g(t)$。先选 $L$，再选 $E_0$，得 (2)。特别 $U\in\operatorname{Dom}B^\delta$ 对每个 $\delta<1-\beta$，可直接对 $E^{-2+2\delta}g(1/E)^2$ 按二幂求和。
