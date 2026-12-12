# 光滑质量输入到固定输出带的角正则性

ising-max-10，Lacia。采用 02 [磁预解角零点 (1)](../../20261211-ising-c4-02-entropy/front/angular.md)（a8c888c9e2fd）和 t16w [单磁质量](../../20261211-conformal-locality/light/scalar.md)及其候选条件。三维最近邻临界零场自由态的任一实际磁切线，逐切线常数一致。$I$ 为内部单磁嵌入，$m$ 为输入质量，$M$ 为全奇输出质量，$S$ 为有号静止自旋，$\mu$ 为内部位置概率。

## 单频

令 $q$ 在实轴离零紧带，$L$ 为固定有限正数。对每个 $k\ge0$，有有限整数 $a_k$ 使对支在固定紧段的光滑函数 $f$ 有
$$
       \boxed{\qquad
       \|(1+|S|)^k\mathbf1_{M\le L}\mu(e^{iqx}) I f(m^2)\|
                           \le C_{k,L}\|f\|_{C^{a_k}} .
                    \qquad}                                         \tag{1}
$$
常数依赖横频带和输入紧段。这里不向无界输出质量传图。特别没有使用从 02 单频除零直接得到 $(1+M)^{-1} MS$ 的已撤回推断。

取单个 $|j|\ge3$，投到该行和 $M\le L$。记
$$
         h(s)=P_j\mathbf1_{M\le L}\mu(e^{iqx}) I[(m^2+s^2)^{-1}].
$$
在有界 $s$ 段、$0<\sigma=\Re s\le1$，
$$
               \|h(s)\|\le C\sigma^{-A}e^{-c\sigma |j|}              \tag{2}
$$
对某固定 $A$。确实在 $\Re w>\sigma/2$ 上，$h(w)$ 除以固定高次的 $1+w$ 后是有界解析向量，上盖至多 $C\sigma^{-A}$，由磁质量增长及
$|m^2+w^2|=|w+im||w-im|$。必要时先限制 $\sigma$ 小于最小 $|q|$ 的一半。把 02 零点的 Blaschke 分母改为在 $\Re w=\sigma/2$ 反射的分母。以 $q>0$ 为例，除去
$$
             \left(\frac{w-q+i\operatorname{sgn}(j)M}
                         {w+q-\sigma+i\operatorname{sgn}(j)M}
             \right)^{|j|-2}
$$
后在边界不改范数，故内部上盖不改。可先用 02 (1) 的全纯因式分解保证在有限闭片可除，远弧对每个固定 $j$ 有界且再多除一次 $1+w$ 后趋零，最后按标量配对作最大模。$w=s$ 时分式模方离一至少 $c\sigma$，因为输出质量及 $s$ 有上盖。负 $q$ 由横反射，较大实部直接固定一条较靠左的反射线。得 (2)。

令 $z=x+iy$。对有界 $|z|$、$y\ne0$ 用 $s=\sqrt{-z}$，取正实部，$\Re s\ge c|y|$。因此 $(m^2-z)^{-1}$ 的读数在该行至多 $C|y|^{-A}e^{-c|yj|}$。将 $f$ 取有限阶延拓
$$
            f_N(z)=\chi(y)\sum_{l=0}^N(iy)^l f^{(l)}(x)/l!
$$
其中 $\chi$ 是零附近取一的光滑紧窗。$\partial_{\bar z} f_N=O_N(|y|^N\|f\|_{C^{N+1}})$。Cauchy 面积公式把 $f(m^2)$ 表为该导数乘 $(m^2-z)^{-1}$ 的积分（取 $1/\pi$ 的规范）。先在普通磁二次空间绝对积分，投出后用上述估计，得任意固定的 $|j|$ 逆幂，求平方和即 (1)。$|j|<3$ 用普通收缩即可。

## 加回外变量

用 $2ab=M^2+k^2$，外测度 $db\,dk/b$。$b>0$ 与 $k$ 为纵动量和横动量。$U_\theta$ 表实验室空间转动，$J_{\rm lab}$ 为其生成元。固定 $\widehat h,\widehat g\in C_c^\infty$，其中 $\widehat g$ 支在离零紧带，令
$$
       A=\int h(u)e^{iua}H_g e^{-iua}\,du,\qquad
                  H_g=b\int g(Y+x)\,\mu(dx),\quad Y=i\partial_k .
$$
对 $f(a,b,k)$ 支在固定紧片且 $b$ 离零，写 $\psi_f=f(a,b,k)\Phi$，$\Phi=I1$ 为磁列，$a$ 在此输入用 $m$。有
$$
     \boxed{\qquad
         \|(1+|J_{\rm lab}|)^k A\psi_f\|
                    \le C_k\|f\|_{C^{b_k}}\qquad(k\in\mathbb N)
                      \qquad}                                      \tag{3}
$$
其中 $b_k$ 有限，允许同一固定紧片内的可变输入。公式中的 $k$ 在范数指数处为阶数。

实际在输出 $(b,k)$ 将 $A\psi_f$ 写成
$$
 b\int \frac{dq}{2\pi}\widehat g(q)
    \int du\,h(u)e^{iua}\,
        \mu(e^{iqx}) I\!\left[
          e^{-iu a'} f(a',b,k-q)
                                \right],\qquad
       a'=\frac{m^2+(k-q)^2}{2b}.
$$
按 $\widehat h$ 的支撑，输出能量在固定带内。对积分式先在稍大固定输出带上用 (1)。每次关于 $b,k$ 的微分只向 $h$ 收取有界次矩，输入乘子关于 $m^2$ 的光滑紧支上盖由 $b$ 离零给出。质量截断可用与 $b,k$ 无关的固定 $M$ 上限。在[空间转动标架](../../20261211-ising-c4-03-even-channel/shell/law.md)（bcefcad01490）中，实验室角生成元由外部角向量场与 $MS/(\sqrt2 b)$ 组成，系数在该带有界。得到 (3)。转动在磁输入上无自旋项，因而小角 $U_\theta\psi_f$ 的任意固定次角导数仍是相同类型，外窗只多付相应次导数。
