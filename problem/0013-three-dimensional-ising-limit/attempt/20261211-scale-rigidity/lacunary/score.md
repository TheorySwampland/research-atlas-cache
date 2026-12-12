# 同一个平方可积读数表示全部时间片的变分

采用[实源式 (1)–(4)](real.md)的候选输入。以下先取光滑紧支实**体窗** $f$，选定 $t$ 轴，把完整面记录记为 $\xi_t$。以 $e^{X(f)}$ 除以期望倾斜后的概率为 $\mathbb P_f$，期望及协方差记为 $E_f,\operatorname{Cov}_f$。定义实函数
$$
      A(s)=e^{-s}\log E\exp X\big(f(e^{-s}t,x)\big),
                 \qquad
      h_\tau(t,x)=-(t-\tau)\partial_t f(t,x).
$$
$s$ 是对数伸长。$A$ 在实轴光滑，因每个导数只改光滑窗，Wick 控制指数矩。取
$$
      \mathcal H_1(f)=
          \overline{\operatorname{span}}\{
         W(\xi_\tau)-E_f W(\xi_\tau):\tau\in\mathbb R,\ W\text{ 有界可测}\}
                                       \subset L^2(\mathbb P_f).
$$
闭包取在同一份倾斜场的平方可积空间。

## 结论

存在唯一 $R\in\mathcal H_1(f)$，对所有真实时间 $\tau$ 有
$$
 \boxed{\qquad E_f[R\mid \xi_\tau]
     =E_f[X(h_\tau)\mid \xi_\tau]-E_f X(h_\tau),\qquad
            \|R\|_2^2\le A''(0)+2 A'(0).\qquad}                     \tag{1}
$$
对有限区间 $[a,b]$ 内的全部 $\tau$，若该区间包含 $f$ 沿 $t$ 的投影，可取一份仅在相应子空间的 $R_{ab}$。其范数上盖可改为
$$
        \|R_{ab}\|_2^2\le A''(0)+2 A'(0)
          -\tfrac12\left(\operatorname{Ent}(\pi_a^1\mid\pi)
                            +\operatorname{Ent}(\pi_b^1\mid\pi)\right).
                                                                    \tag{2}
$$
这里 $R_{ab}$ 正是 $R$ 在该闭子空间上的正交投影。将 (1) 的右侧拆出 $h_\tau=h_0+\tau\partial_t f$，故另一种表述是同一份平方可积量在所有面上的条件投影恰为 $\tau$ 乘时间平移的投影。必须保留“所有面”而不要求该式对任意多个时刻的联合函数成立。

## 混合方向的二阶变分

先取
$$
        Y=\int_a^b W_t(\xi_t)\,dt ,\qquad
        Y_s=\int_a^b W_t(\xi_{e^s t})\,dt
$$
其中 $W_t$ 为有界分片常量的面势。考虑 $q=e^{-2s}$，
$$
       D(s,\epsilon)=
           e^{-s}\log E\exp\left(X(f(e^{-s}t,x))
                                           +\epsilon e^s Y_s\right).
$$
[实源稿 (1)、(3)](real.md)的证明逐字允许把 $W_t$ 加在光滑磁势上。因此 $D$ 作为 $(q,\epsilon)$ 的函数联合凸，且有端点熵修正。其 $\epsilon$ 变量在零处的导数为倾斜下 $Y_s$ 的均值。由平移不变性，可对每个 $t=\tau$ 将时间 $e^s \tau$ 平移回 $\tau$，把倾斜的窗改为
$$
                 (r,x)\longmapsto f(\tau+e^{-s}(r-\tau),x).
$$
分母不变，故
$$
   \left.\partial_s\partial_\epsilon D\right|_{0,0}
          =B_Y:=\int_a^b
               \operatorname{Cov}_f(W_\tau(\xi_\tau),X(h_\tau))\,d\tau.
                                                                    \tag{3}
$$
只在有界时间区间求导，故所需指数矩上盖统一。还有 $\partial_\epsilon^2D(0,0)=\operatorname{Var}_f Y$。

无需对高阶 $s$ 导数断言面势本身光滑。$Y_s\to Y$ 于任意固定有限阶范数，因为平稳转移强连续，$W$ 有界。$D$ 在 $\epsilon$ 的三阶导数局部一致有界，二阶导数在原点连续。因此沿 $(q,\epsilon)=(1\pm h,\pm h v)$ 的对称差可在 $\epsilon=0$ 展开至二阶，零次用 $A$ 的二阶导数，一次用 (3)。中点熵用未扰动的原点值
$$
              E_*=\operatorname{Ent}(\pi_a^1\mid\pi)
                         +\operatorname{Ent}(\pi_b^1\mid\pi).
$$
由 $s=-\frac12\log q$ 及 $-\partial_q^2\sqrt q|_1=1/4$，得
$$
   0\le \tfrac14(A''(0)+2A'(0))-\tfrac18 E_*
                         -v B_Y+v^2\operatorname{Var}_f Y .
$$
对所有 $v$ 恒成立，故
$$
             |B_Y|^2\le
       (A''(0)+2A'(0)-E_*/2)\operatorname{Var}_f Y .                 \tag{4}
$$

## 用任意片记录

对固定时间 $\tau$，可将面势在邻接的一个短时间区间上保持为固定的 $W$ 除以区间长度，在其它处为零。每个区间先固定，所用常数允许依赖它。取有限和后送区间长度至零，由强连续性、有界性及 $h_t$ 的光滑变化，(4) 保持到任意有限和 $Y=\sum_i W_i(\xi_{\tau_i})$，此时 $B_Y$ 也是 (3) 的对应有限和。区间端点用单侧平均。

因此 $B_Y$ 由 $Y$ 在二次空间的值唯一决定，杀掉常数，且在区间内的闭线性张成上有 Riesz 代表 $R_{ab}$，满足 (2)。对全时间的任意有限和，先取足够大的区间，扔掉熵修正，得 (1) 同一上盖。再取闭包及 Riesz 代表即得 $R$，一片一片地测试给出条件期望等式。这里每份 $\tau$ 的等式按各自二次范数理解。

(4) 的右侧使用真实的**有号和方差**，而非各份绝对值的和。特别在平移时间选择中有抵消时不能丢掉交叉项。它只比较同一切线中同一份实源的变分，尚未控制在面自身内部同时变动任意两个空间坐标的概率律。
