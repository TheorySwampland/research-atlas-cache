# 位置概率的光滑密度障碍

采用[升频法向尾](normal.md)的增广网和伸缩不变概率条件，另需[全剖面速度饱和](../../ward/saturation.md)。均为候选输入。本页无需高自旋换轴式。取 $b$ 的固定正紧带，在该带上写
$$
    H=2ab=k^2+M^2,\qquad
    G_h=\int h(Y+x)\mu(dx),\qquad
    \tfrac12[G_h,[H,G_h]]=G_{h'^2}.
$$
末式对实光滑紧窗按型。$G_h$ 有外部横坐标 $Y$。令 $v\ge2$ 是横频，$f$ 为任一固定实光滑紧窗。

## 结论

对带内任一固定向量 $z$ 和任意 $\delta>0$，
$$
 \boxed{\quad
  \langle z,G_{f^2}z\rangle>0
      \quad\Longrightarrow\quad
  \lim_{v\to\infty}v^{1+\delta}\|G_{f e^{iv\cdot}}z\|=+\infty .
 \quad}                                                            \tag{1}
$$
可将极限取 $|v|\to\infty$。$z$ 不要求在任何正阶的能量域内。结论的一个直接后果是在 $\mu$ 的共同交换谱上，几乎每个标量位置概率 $\rho$ 满足
$$
 \boxed{\quad
    \rho(J)>0\quad\Longrightarrow\quad
    \rho|_J\ \text{不能由 }H^{1/2+\eta}_{\rm loc}(J)
             \text{ 函数给出}\qquad(\eta>0).
 \quad}                                                            \tag{2}
$$
$J$ 为任意实开区间。故在正质量区间上不能单用光滑连续密度实现这些光线读数。这仍允许混有原子的连续成分，或局部粗糙的无原子测度。

## 有界二阶读数

令 $F=G_h$，$h=f\cos(v\cdot)$ 或 $h=f\sin(v\cdot)$。对 $L\ge1$ 设
$$
   H_L=L^2(1-e^{-H/L^2}),\qquad
   D_L(h)=\tfrac12[F,[H_L,F]].
$$
有不依赖 $v,L$ 的常数 $C_f$ 使
$$
        \|[H_L,F]\|\le C_f Lv,\qquad
                  \|D_L(h)\|\le C_f v^2 .                            \tag{3}
$$
确实 $F$ 保持 $\operatorname{Dom}\sqrt H$，且 $G_{h'^2}$ 与 $F$ 对易。由二次交换子沿 $e^{sF}$ 积分，取实 $s$，在该域内有
$$
      \Re H(e^{sF}u,e^{-sF}u)= H(u,u)-s^2\langle u,G_{h'^2}u\rangle .
$$
这里 $H(\cdot,\cdot)$ 是闭型，图域内指数级数收敛由闭图定理给出。设 $w(t)=e^{sF}e^{-tH}e^{-sF}u$。在 $t>0$ 微分 $\|w(t)\|^2$，用上式和 $H\ge0$，得到
$$
         \|e^{sF}e^{-tH}e^{-sF}\|\le e^{t s^2\|h'\|_\infty^2} .
$$
复参数时虚部只给酉共轭。取 $t=L^{-2}$，在半径 $L/v$ 的圆周用 Cauchy 一、二阶估计，因 $\|h'\|_\infty\le C_f v$，得到 (3)。

## 除以频率平方后传到任意向量

设 $L=v^{2+\alpha}$，$\alpha>0$ 固定。对 [法向尾 (1)](normal.md) 的稠密族中任一 $u$，
$$
     v^{-2}\big(\langle u,D_L(h)u\rangle
                          -\langle u,G_{h'^2}u\rangle\big)\to0 .      \tag{4}
$$
在二重对易式展开后，端项含 $\Re\langle(H-H_L)u,F^2u\rangle$，由 $\|Hu\|<\infty$ 和 $\|h\|_\infty\le\|f\|_\infty$ 即够。中项是 $\langle Fu,(H-H_L)Fu\rangle$ 的型。由饱和式有 $\|\sqrt H Fu\|\le C_{u,f}v$。令 $R=v^{2+\alpha/2}$，在 $\sqrt H\le R$ 以 $0\le H-H_L\le C(R/L)^2 H$ 控制中项。其余部分取 $\epsilon>0$ 充分小，满足 $(2+\alpha/2)(1/2-\epsilon)>1$。由法向尾得
$$
        \|\mathbf1_{\sqrt H>R}\sqrt H Fu\|
                  \le C_{u,f,\epsilon} v^2 R^{-1/2+\epsilon}
                  =o(v) .
$$
证 (4)。由 (3) 和 $\|G_{h'^2}\|\le C_f v^2$，两项归一化后均为一致有界的型。因此 (4) 对每个**固定**的 $z$ 都成立。

相加两份实窗，$h_1'^2+h_2'^2=v^2 f^2+f'^2$。直接在有界对易式中用 (3) 的首式，
$$
      |\langle z,D_L(h_i)z\rangle|
                \le C_f Lv\,\|z\|\,\|G_{h_i}z\|.
$$
两份 $G_{h_i}$ 强对易且自伴，其作用范数平方和为 $\|G_{fe^{iv\cdot}}z\|^2$。故 (4) 给
$$
     0<\langle z,G_{f^2}z\rangle
        \le\liminf_{v\to\infty} C_f v^{1+\alpha}
                                     \|z\|\|G_{fe^{iv\cdot}}z\| .
$$
任取 $0<\alpha<\delta$ 即证 (1)。

## 限制到任一开区间

反设存在正控制测度的一组谱点，其 $\rho$ 在某个开区间上有非零质量且有 $H^{1/2+\eta}_{\rm loc}$ 密度。可先令 $\eta$ 为固定有理正数，用可数嵌套有理区间及光滑窗，取同一实 $f$ 和 $d>0$ 使下列两项同时成立。

* $f(Y+\cdot)$ 的支撑在该开区间的一个固定紧子集内，对 $|Y|<d$ 均如此，且 $\rho(f(Y+\cdot)^2)>0$。
* 这些位置概率乘一枚覆盖上述所有支撑的固定光滑紧窗后，其密度的 $H^{1/2+\eta}$ 范数有共同有限上界。

第二条可按截断后的 Fourier 加权平方积分分层，故可测。取内部谱支在此集合的非零向量，张量上 $b$ 带内的单位波及 $|Y|<d$ 内的单位波得 $z$。由第一项 $\langle z,G_{f^2}z\rangle>0$。由第二项，平移的 $f$ 在该 Sobolev 空间上的乘子范数一致有界，故由 Plancherel 与 Tonelli，
$$
          \int_2^\infty v^{1+2\eta}
                     \|G_{fe^{iv\cdot}}z\|^2\,dv<\infty .
$$
这与 (1) 中的 $\delta=\eta$ 矛盾。由此得到同时对全部开区间的 (2)。

**核验范围。** 此处没有将弱算子收敛对随频率变化的向量作一致化。升频的法向上盖仍依赖 02 的双代表和几何余量证明，因而 (2) 是条件排除。它不排除所有奇异连续概率或低阶 Sobolev 密度。
