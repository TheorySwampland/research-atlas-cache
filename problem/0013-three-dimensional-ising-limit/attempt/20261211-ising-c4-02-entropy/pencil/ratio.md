# 异号位置比值的统一非退化

ising-02，Lacia。采用[异号密度 (6)](window.md#位置与自旋异号)、[统一解析上盖 (9)](upper.md#与角压力合用)和[质量联合 (1)–(2)](../review/joint.md)的候选输入。这里把 06 [比值 (1)–(3)](../../20261211-c4-06-exterior-response/light/ratio.md)的证明用于总量可无穷的回归测度，且在改变模型时保留统一常数。只使用伸缩不变概率时同样成立。保持 $\|d\|=1$，$\sigma^2=\pi/2$。若撤销归一，以下 $B,J,\theta$ 均同乘 $\|d\|^2$。

## 比值的质量

给定一份条件位置概率 $\nu$，记正半轴和反射后的负半轴限制为 $\nu_+,\nu_-$。以 $\mathbb E$ 表 $d$ 的角谱平均。置
$$
    \theta(F)=\sigma^2\mathbb E\int_{u,v>0}
                \sqrt{uv}\,F(\log(v/u))\,d\nu_+(u)d\nu_-(v).
$$
$\theta$ 是正偶测度。对每个非空开区间 $I\subset\mathbb R$，存在只依赖 $I$ 的常数 $c_I>0$，使
$$
         \boxed{\quad\theta(I)\ge c_I B .\quad}                    \tag{1}
$$
特别这里的 $c_I$ 不依赖剪切谱总量、角重数或 $\|d\|$。此外对任意固定 $0<\delta<1$，有
$$
       \boxed{\qquad \beta([0,\delta])+(J/B-1)\ge c_\delta>0 .
               \qquad}                                              \tag{2}
$$
$\beta$ 是按位置绝对值加权后记录原子质量的标记，弥散部分记零。$J=\|\mathsf M N_1\|^2$。这里没有使用 $Cd=0$ 或原子数上盖。

## 统一条带

按 06 比值稿的径向换元，$a=\nu_+(u)=\nu_-(v)$ 表两侧各自的一次矩，$b=B/\pi=\sigma^2\mathbb E a$。无零位置原子和反射给
$$
                 \theta(e^{s/2})=\theta(e^{-s/2})=b/2 .
$$
另一方面由 Hölder，
$$
       \nu_+(\sqrt u)\ge a^{3/2}/\nu_+(u^2)^{1/2},\qquad
       \nu_-(\sqrt v)\ge a^{3/2}/\nu_-(v^2)^{1/2} .
$$
两个二阶矩之和为一，故 $\theta(\mathbb R)\ge2\sigma^2\mathbb E a^3$。由[统一下界 (9)](upper.md#与角压力合用)，$b$ 绝对离零，因此 $\theta(\mathbb R)\gtrsim b$。

复用 06 [比值稿 (3)](../../20261211-c4-06-exterior-response/light/ratio.md#只用一边的光滑性)的 $V_+,V_-$，
$$
    V_\pm f=\int_{x>0}x^{1/2} f(\log x)\mu(\pm dx) Z,
       \qquad \|V_\pm\|\le\sqrt b,
       \qquad
       \langle V_+ f,V_- k\rangle
        =\int\theta(ds)\int \overline{f(t)}k(t+s)dt .
$$
三式只用[位置边际](../review/joint.md#膨胀和质量窗)与条件 Cauchy。取 $P=\mathbf1_{S\le0}$，则 $PV_+$ 与 $(1-P)V_-$ 都有向量密度，全纯到 $|\Im t|<\pi/2$，在闭子带范数至多 $C_\alpha\|d\|$，由[异号密度 (6)](window.md#位置与自旋异号)将 $h(x)$ 换为 $e^{3t/2}h(e^t)$。按 06 比值稿，在第一项用 $V_-^*$ 作用第一份密度，第二项用 $V_+^*$ 作用第二份密度。实平移与伸缩交织，因而每一项的卷积核均有平方范数意义的全纯平移，取反射或共轭不改估计。由 [06 同节](../../20261211-c4-06-exterior-response/light/ratio.md#只用一边的光滑性)的 Fourier 截断论证，$\theta$ 有密度 $r$，对 $0<\alpha<\pi/2$，
$$
                  \|e^{\alpha|\xi|}\widehat r(\xi)\|_2
                      \lesssim_\alpha\sqrt b\|d\|\lesssim_\alpha b .
$$
最后一步正是 $B\asymp\|d\|^2$。因此 $r/b$ 在较窄条带上全纯且一致有界。

若 (1) 对某一固定区间不成立，取相应序列。条带内紧性给出 $r/b$ 的局部一致收敛子列。两端的 $e^{\pm s/2}$ 矩给实轴积分一致紧，故极限在实轴上非负且总模仍严格正。它同时在固定区间积分为零，因连续非负而逐点为零，再由全纯唯一性得矛盾。

## 原子标记与同号间距

令 $R=2/\delta$，考察 $v/u>R$。写 $w_v=\nu(\{-v\})$，在该区域有 $\sqrt{uv}\le v/\sqrt R$。当 $w_v\le\delta$ 时，两个样本对 $\theta$ 的贡献至多
$$
           2 b\,\beta([0,\delta])/\sqrt R ,
$$
由[标记式 (4)](../loss/uniform.md#均匀律的刚性)及正侧样本的质量至多一。若 $w_v>\delta$，则 $a>\delta v$，从而
$$
          \int |u-z|\,d\nu_+(z)\ge a-u>\delta v/2 .
$$
在 $v$ 变量去掉事件并用 $\nu_-$ 总质量至多一，所以这部分至多
$$
   \frac{2\sigma^2}{\delta\sqrt R}
        \mathbb E\int |u-z|\,d\nu_+(z)d\nu_+(u)
        \le \frac{4 b}{\delta\sqrt R}(J/B-1),
$$
末步用[同号间距式](gap.md#由同号间距控制角梯度)，该恒等式不需 $Cd=0$，在总量无穷时见[中心窗 (1)](../infinite/cutoff.md#输入和结论)。左端两部分之和至少为 $\theta((\log R,\log(2R)))$，由 (1) 即得 (2)。

**范围。** 即使标记在零附近有正质量，该质量也可能完全来自弥散部分。(2) 不区分无穷多个小原子和条件连续分布。
