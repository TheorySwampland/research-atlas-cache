# 零向选频的四次方代价

Lacia，ising-max-02。沿[真子网 (1)](algebra.md)（4084d70f）、[单腿 (1)–(4)](logarithm.md)及[全动量 (1)](shear.md)（f7b6f7a3）和各自候选上游。固定题定实际切线且 $\Theta\ne0,\ G_X=0$。此处强化普通单腿代价；[物理近光锥 (1)](cone.md)另有法向频宽限制，不能直接改其中的幂。

$T$ 为固定局域偶元或两腿图元素，$F_T\ne0$，在半径 $L\ge1$ 的菱形内。取该盒真实迹子网的 Tomita 算子 $S_L$ 和 $\Delta_L=S_L^*S_L$。对 $v\in\operatorname{Dom} S_L$，
$$
 \boxed{\begin{aligned}
    \|T\Omega-v\|&\ge c_T
           \big[L(L+\log(2+\|S_Lv\|))\big]^{-1/4},\\
    \|\mathbf1_{\{\log\Delta_L>t\}}T\Omega\|^2
         &\ge c'_T [L(L+t)]^{-1/2}\qquad(t\ge0).
 \end{aligned}}                                                     \tag{1}
$$
特别 $T\Omega$ 不在 $(\log^+\Delta_L)^{1/4}$ 的定义域。固定定位长度时若单腿误差为 $\epsilon\downarrow0$，则伴随腿至少要 $\exp(c_L/\epsilon^4)$。对于非零光壳单位方向的紧频测试给统一配对下盖的一组元，只要统一两腿上盖和频带也可共用常数。

证明。改沿一条未来零方向 $v_{\rm null}$ 平移，以非负生成元 $b$ 作[单腿 (3)](logarithm.md) 的选频。物理正光壳上 $b$ 除了一条零测射线外为正，故存在正紧带使带内 $F_T$ 有正二次范数。用稍宽带取 $m_n$，在所选带上一致趋一，负岸至多 $Ce^{-cn}$。真子网图向量的首项为零。将 $T\Omega-v$ 的两条腿按此光向卷积，正腿乘 $m_n(b)$，伴随腿乘 $m_n(-b)$。得到的图元素 $C_n$ 的首项为 $m_n(b)F_T$，范数至少某个 $c_T>0$。伴随腿也可以通过先用有界元近似图再取平移有限和得到。

定位在 $|u|\le C L,\ |v_{\rm null}|\le C(L+n),\ |y|\le C L$。作纵向推进，将 $v_{\rm null}$ 缩短 $\sqrt{(L+n)/L}$ 倍，$u$ 相反，故在半径 $r=C'\sqrt{L(L+n)}$ 的普通菱形内。推进后光壳首项的二次范数不变。确实由全动量稿，对每一固定局域图元素 $C$，
$$
       \|F_C\|_2=\lim_{m\downarrow0}
             \frac{\|\mathbf1_{0<M\le m} C\Omega\|}
                    {\sqrt{(\rho_2+\rho_0/4)((0,m])}} .
$$
真空及质量投影均不变，先固定 $n$ 后取极限，不需对变化快度传逐角的余项。故用推进后盒的全动量界有
$$
       c_T[L(L+n)]^{-1/4}
         \le \|T\Omega-v\|+C e^{-cn}(\|T^*\Omega\|+\|S_Lv\|).
$$
取 $n$ 为充分大固定倍的 $1+\log(2+L)+\log(2+\|S_L v\|)$ 向上取整，得首式。第二式取 $v=\mathbf1_{\log\Delta_L\le t}T\Omega$，再按层积分即得定义域排除。此证明没有假定迹子网在有界菱形上等于全偶代数。
