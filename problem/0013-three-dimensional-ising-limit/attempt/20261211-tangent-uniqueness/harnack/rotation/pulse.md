# 正时间的首态点向量及推进误差

使用[首态平均 (1)–(6)](window.md)、[首态转动误差 (1)–(3)](transport.md)、[刚体作用 (2)](../../shell/ground/boost.md)、[正锥 (3)](../../../20261211-ising-c4-07-radial-comparison/review-heat/gap.md)及其候选输入。记 $m_r(t)=\|P_t v_r\|_2$，$a_r(t)=\langle v_r,h_t\rangle$。本页首式与同端 [正磁窗 (1)](../../shell/stationary/probe.md)同向；这里用归一平均紧性恢复它，有别于该稿的有序乘积探针。对[短时间损失 (1)](../../shell/stationary/short.md)与本组[平均估计](window.md)，两条路径的输入次序可分开使用。

## 范数与一阶作用

对 $t\ge r>0$，有
$$
        \boxed{\qquad
        m_r(t)\asymp a_r(t)\asymp t^{-1}\sqrt{M_r(t)} .
         \qquad}                                                      \tag{1}
$$
对 $0<t<r$，$m_r(t)\asymp1$。并且所有 $t,r>0$ 满足
$$
    \boxed{\qquad
       \sum_{i=1}^2 \|(J_i-t\partial_i)P_t v_r\|_2^2
                     \le C\frac{r}{t} m_r(t)^2 .
        \qquad}                                                       \tag{2}
$$
$J_i$ 和 $\partial_i$ 的符号采用[推进公式 (2)](../../shell/ground/boost.md)。可把 (2) 中的误差再作用 $(tA)^j(t\nabla)^\alpha$，右侧增大一个只取决于阶数的倍数。

证明 (1)。由[首态平均末节](window.md)，$r\le1$ 时取固定非负非零光滑窗 $\phi$，支在单位片内，则
$$
     \frac{\int\phi(x)\langle v_{r,x},h_1\rangle\,d^2x}{\sqrt{M_r(1)}}
                                      \asymp1 .
$$
上盖用二次范数；分子与 $a_r(1)$ 可比，因在固定正高度沿水平作有限步清洁 Harnack，$v_r$ 为底面递增类的二次极限。按尺度换元即得后一个比较。$h_t$ 的窗可以在高度 $t$ 以上固定比例处，故 $a_r(t)\le C m_r(t)$；改变固定窗形仍用清洁比较。反向用 $A\ge|\mathbf P|$ 及谱强对易，$\mathbf P$ 为水平动量，
$$
 \begin{split}
    m_r(t)^2&\le\langle v_r,e^{-2t|\mathbf P|}v_r\rangle
       =\int_{\mathbb R^2}
            \frac{2t}{2\pi(4t^2+|x|^2)^{3/2}}F_r(0,|x|)\,d^2x
                \le C t^{-2} M_r(t).
 \end{split}
$$
末步用非负性和[倍增 (3)](transport.md)，每个 $2^j t$ 远环至多付 $C 2^{-j} t^{-2}M_r(t)$。$t<r$ 时用 $m_r(r)\ge c>0$。特别 $m_r(t/2)\le C m_r(t)$ 在全部参数统一成立。

由 $D v_r=b\ge0$、$J_i v_r=\delta(y_i b)$、$\delta=D^*$，以及 $P_s\delta=\delta S_s$，$S_s=e^{-sK}$，
$$
    \sum_i\|P_t J_i v_r\|_2^2
          \le C t^{-1}\sum_i\|S_{t/2}(y_i b)\|^2
          = C t^{-1}\sum_i\langle y_i b,S_t(y_i b)\rangle .
$$
第一式的常数可在两行统一取，因 $\|P_{t/2}\delta\|\le C t^{-1/2}$。保正性和 $2a b\le a^2+b^2$ 给末个和不超过
$$
            \int |y|^2 b\, S_t b\,d\mu
                 \le r\lambda_r\,\langle v_r,P_t v_r\rangle .
$$
首步可先用有界简单位置函数，分别对有限格的正配对应用标量不等式，最后用 $|y| b\in L^2(\mu)$ 和[转动误差 (2)](transport.md)传递。末项等于 $r\lambda_r m_r(t/2)^2$ 的上盖。由推进公式 $P_t J_i v_r=(J_i-t\partial_i)P_t v_r$，证 (2)。导数版先留一半时间，再用物理谱锥的导数上盖。

## 归一平均的点值

设 $X_n\to X$，$r_n\downarrow0$。记 $b_n=\sqrt{M_{r_n}(1)}$，$u_n(t,x)=b_n^{-1}P_t v_{r_n,x}$，以及
$$
             U_n(\phi)= b_n^{-1}\int\phi(x)v_{r_n,x}\,d^2x .
$$
则沿同一子列，$U_n(\phi)$ 对每枚光滑紧支窗强收敛至 $U(\phi)$，$u_n(t,x)$ 及其任意固定阶正时间、水平位置导数也在 $t>0$ 的紧集上强收敛至 $u(t,x)$ 及所列导数。它们满足
$$
    \begin{split}
            P_t U(\phi)&=\int\phi(x)u(t,x)\,d^2x,\\
            J_i u(t,x)&=(x_i A+t\partial_i)u(t,x),\qquad
                                  \|u(t,0)\|_2>0 .
    \end{split}                                                        \tag{3}
$$
这是关于每个正高度点的无误差标量推进等式。

确实由 (1)、[首态平移核质量 (1)](window.md)和[倍增 (3)](transport.md)，固定 $t>0$ 时 $m_{r_n}(t)/b_n$ 有正上下界，且在正紧段一致。由谱锥，在 $[t/2,2t]$ 及全水平面上 $u_n$ 全部固定阶导数二次有界。由[窗口紧性](window.md)，可对可数稠密窗取共同子列，再由固定紧支的一致上确界范数估计扩展。固定正时间的物理半群在此收敛下强连续，由[锐面传递](../../fk/sharp.md)及原格对角选择。对 $u_n(t,x)$ 用近似单位作水平卷积，误差由一阶导数上盖一致控制，而卷积即为 $P_t U_n(\phi)$。因此先对稠密的正高度和水平点取极限，再用高阶导数差商可得所述局部一致强收敛。若需明确共同空间，可在任一实现所需共同柱收敛的概率耦合下计算二次距离，紧集内按有限网格延拓。

(3) 的第二式先对严格分层、光滑正高度磁窗给出的共同推进核测试，按[推进稿 (2)](../../shell/ground/boost.md)，将 $J_i$ 作用转到测试端。刚体角导数只给固定正高度磁窗的微分，预测仍随切线强收敛。由 (2) 及平移后的推进式，归一误差趋零。测试是 $J_i$ 的算子核，故可认出相应的闭算子作用。这个论证不要求先传递推进的整个图范数。

(3) 给出的点值族是在 $r_n/t\to0$ 的极限下获得的。用它识别有限半径的 $v_r$ 还缺一步，不能把该极限直接用于 $t$ 与 $r$ 可比的区域。
