# 截锥内部算子的法向半阶域

ising-c4-02，Lacia。这里复核 [热核](../heat.md) 和 [二重对易子](../metric.md) 的条件论证，再用它们给抛物线差一个法向半阶界。与 [08 的半阶估计](../../20261211-ising-c4-08-even-spectrum/ward/domain.md) 相比，下式只用于局域群光滑向量。这个向量可以跨过楔边界，特别允许读两个对楔的紧局部算子乘积。

## 记号与结论

使用同一套 [内菱形增广网](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md) 及 [有界剖面测度](../../20261211-ising-c4-08-even-spectrum/ward/measure.md) 的结论。光向坐标度规 $2\,du\,dv-dy^2$，$\mathsf L=k^2+M^2=2ab$。以 $B$ 记右楔的归一化模生成元。以下各算子在共同的交换谱中有意义，

$$
 Q=b(Y^2+h),\qquad Q_*=b(Y^2+\kappa),\qquad T=Q-Q_*=b(h-\kappa)\ge0 .
$$

在 $\ker b$ 上三者取零。对有界、紧局域、经 Poincaré 群磨光的算子 $A$，或有限个这样的算子之积，记 $v=A\Omega$。有

$$
 v\in\operatorname{Dom}Q^2\cap\operatorname{Dom}a,\qquad
 \|\sqrt a\,Qv\|^2+\|\sqrt a\,Q_*v\|^2
    \le C\big(\|av\|\|Q^2v\|+\langle v,Qv\rangle\big).
                                                                    \tag{1}
$$
特别 $Tv\in\operatorname{Dom}\sqrt a$。这里及 [远盖](cap.md) 用的 $T$ 都是抛物线差，与作为分布的应力张量分开。本页无需时间或空间伸缩律。

## 热核及有界剖面的复核

复核底稿为本机提交 `863445b`，有界测试取 $C_b^\infty$。以下为逐项检查，未独立审读该网及有界剖面线性的全部上游输入。

* 记 $L_d g(y)=\sup_z(g(z)-(y-z)^2/(2d))$。$W_g$ 是 $u<0$ 上的严格上图，阈值为 $L_{-u}g$，遇无界剖面时在内点解释。对 $c(y-z_0)^2$，阈值为 $c(y-z_0)^2/(1+2cu)$，只在 $-1/(2c)<u<0$ 有内点。$c'=c/(1-2\delta c)$ 时，把较窄的截锥沿 $u$ 移 $-\delta$，两顶点重合。一般有界情形用 $L_{d+\delta}=L_d L_\delta$，所以法移包含方向同 [热核稿](../heat.md#有界剖面)。
* 条带中取 $\zeta=e^s$ 时 $\Re(-i\delta/\zeta)\le0$。在 $Q_z$ 两个有界谱带上识别解析函数，再取 $\zeta=i$ 并用闭性解除截断。固定 $b>0$ 后 $t=\delta/(2b)$、$\lambda=bc$，即 $4t\lambda=2\delta c$。横向配方给以 $z$ 为中心的倍率 $d_0=1-4t\lambda$ 的酉伸缩乘以热时间 $td_0$ 的压缩，其中核的因子 $\sqrt{d_0}$ 已包含在 $(4\pi t)^{-1/2}$ 中。横向范数恰为一，故可无损分离内部算子。
* 对有界 $G=G_g$，在半径 $t^{-1/2}$ 上对热核共轭作 Cauchy 估计。用 $F_t\ge0$ 及二阶导界控制一次项，三阶导为 $O(\sqrt t)$。这给 $e^{i\tau G}$ 在 $\operatorname{Dom}\sqrt{\mathsf L}$ 图范数的线性增长，再用紧支函数 Fourier 反演得到 $G$ 本身保型域。混合三阶估计和分开谱带的热核上界给 $D_g$ 与其它剖面及 $Y,h$ 对易。这里 $D_g$ 先是有界算子弱极限，无从断言 $D_g$ 自己保型域。
* [二重对易子 (4)](../metric.md#高强度极限保留楔包含) 中，$v_n/n$ 在型域有界且在 Hilbert 空间趋零，因此在型域弱趋零，可用固定型域向量测试。预解方程给所有实 $\alpha>0$ 的 $(A_n+\alpha)^{-1}$ 弱收敛，且范数至多 $1/\alpha$。用相差 $\epsilon$ 的两个参数作差商，与 $(A_n+\alpha)^{-2}$ 的范数误差不超过 $\epsilon/\alpha^3$，故预解向量的范数收敛。这给强预解收敛。所加的扰动在每个 $b$ 纤维有界，酉极限在直积分中有一致范数一。$\ker b$ 处由正能量及空间旋转强连续性排除单条非零零射线上的谱，故 $a=0$。两次酉极限均连同伴随强收敛，保留楔包含。正差的符号与 $e^{isB}R_g e^{-isB}=e^s R_g$ 一致。

## 跨楔的二次域

取足够小 $c>0$，使 $W_{c y^2}$ 及其类空补各容纳一枚标准朝向菱形，半径为 $A$ 全部支撑所在的一个有界菱形半径的两倍以上。记 $K_c$ 为 $W_{c y^2}$ 的归一化模生成元。无需 $A$ 在该截锥内。按 [模尾 (1)](../domain.md#共同域) 及其后的实时间逼近，$v$ 在 $B,K_c$ 的任意正整数幂域中。确实，$v$ 有任意时间能量矩，故直接用 $(1-(1-e^{-\tau H})^j)v$ 逼近，误差至多 $\tau^j\|H^jv\|$。正虚时的每项均可用模尾估计。$Bv$ 是紧局域光滑算子的真空向量乘常数，因推进的微分可作用于各群卷积核。它也在 $\operatorname{Dom}B\cap\operatorname{Dom}K_c$。

由 [半边模包含](../cap.md#截锥一侧的无条件计算)，在上述公共域上 $B-K_c=cQ$，故 $v,Bv\in\operatorname{Dom}Q$。用 $U_s=e^{isB}$ 得
$$
 U_s Qv=e^s Q U_s v .
$$
右端在 $s=0$ 可强微分，因为 $U_s v-v=\int_0^s i U_t Bv\,dt$ 且 $U_t Bv$ 在 $Q$ 的图范数下连续。因此 $Qv\in\operatorname{Dom}B$，从而 $K_c v=Bv-cQv\in\operatorname{Dom}B$。又 $v\in\operatorname{Dom}K_c^2$，故 $K_c v\in\operatorname{Dom}Q$，得到 $Qv\in\operatorname{Dom}Q$。

## 对抛物线使用热核

记 $S_t=e^{-ta}$，$a_t=(1-S_t)/t$。在 $b>0$ 纤维中对 $\sqrt Q=\sqrt b\,\sqrt{Y^2+h}$ 用 [热核 (1)](../heat.md#内部传播)，热时间为 $t/(2b)$。于是对 $r>s\ge0$ 有
$$
   \big\|\mathbf1_{\sqrt Q\ge r} S_t\mathbf1_{\sqrt Q\le s}\big\|
                      \le \exp[-(r-s)^2/(2t)] .
$$

取 $E_j=\mathbf1_{[j\sqrt t,(j+1)\sqrt t)}(\sqrt Q)$。在第 $i,j$ 块上，对易子中的 $Q$ 同减 $t j^2$。由上式和谱带直径，
$$
 \|E_i[Q,[S_t,Q]] E_j\|
   \le C t^2 (1+i+j)^2(1+|i-j|)^2
                           e^{-((|i-j|-1)_+)^2/2}.
$$
先在有限谱段展开，按 $(1+i+j)^2\le C((1+i)^2+(1+j)^2)$ 及 $2xy\le x^2+y^2$ 求和，再放开谱段。由 $\sum_j t(1+j)^2\|E_j v\|^2\le C\langle v,(Q+t)v\rangle$，
$$
 |\langle v,[Q,[a_t,Q]]v\rangle|
                     \le C\langle v,(Q+t)v\rangle.                  \tag{2}
$$
这里仅按型使用对易子，两个 $Q$ 可以移到同一端，因为 $v\in\operatorname{Dom}Q^2$。展开即有
$$
 \langle Qv,a_t Qv\rangle=
    \Re\langle a_t v,Q^2v\rangle+\tfrac12\langle v,[Q,[a_t,Q]]v\rangle .
$$
用 $\|a_t v\|\le\|av\|$ 后令 $t\downarrow0$，由单调收敛得 (1) 的第一项。

## 对截断抛物线使用二重对易子

令 $g_j(y)=y^2/(1+y^2/j)$，$H_j=H_{g_j}=bG_{g_j}$。在共同谱表示中 $H_j\uparrow Q_*$，且 $(g_j')^2\le4 y^2$。在 $b$ 的正紧谱带上，[二重对易子 (1)、(3)](../metric.md) 给 $H_j$ 保持 $a$ 的半阶域，且
$$
 \tfrac12[H_j,[a,H_j]]
       =\tfrac b2 D_{g_j}\le \tfrac b2 G_{(g_j')^2}\le 2Q_*
                                                                  \tag{3}
$$
为型不等式。把 $v$ 先投到该 $b$ 带，展开 (3) 的型，得到
$$
 \|\sqrt a\,H_jv\|^2\le\|av\|\|Q^2v\|+2\langle v,Qv\rangle .
$$
这里使用的是 $H_j^2v$ 的 Hilbert 范数及 $v\in\operatorname{Dom}a$。再分别放开 $b$ 带和 $j$，$H_jv\to Q_*v$，下半连续性给 (1) 的第二项。整个论证没有把 $Q$ 与 $a$ 当成强对易的一对。

## 依赖顺序

(1) 用的有界剖面公式只到 $\kappa\le h$。若从原格接入，则先按 [轨道有限段](orbit.md) 中的有界剖面输入得到 (3)，本页连同 [远盖](cap.md) 再把不等式升为等号。没有先用增广截锥的对偶性或等号后的二次增长剖面公式。
